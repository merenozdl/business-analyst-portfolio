"""Karar tablosunun ve ekip kapasitesinin test edilmesi.

alarm_adaylari.csv, veri analizi portföyündeki dolandırıcılık modelinin 15-31. günlere ait puanlarından türetildi.
Dosya yalnızca alarm sınırlarına yakın işlemleri, eski kuralların alarmlarını ve dolandırıcılık işlemlerini içerir.
"""
import heapq
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

KLASOR = Path(__file__).parent
ILK_SAAT = 361          # 16. günün ilk saati; 15. gün yalnızca ilk sınırların hesabında kullanılır
SON_SAAT = 743
GUN = (SON_SAAT - ILK_SAAT + 1) / 24

KIRMIZI_KAPASITE = 100  # kırmızı sınırı: son 24 saatin en yüksek 100. puanı
TOPLAM_KAPASITE = 300   # alarm sınırı: son 24 saatin en yüksek 300. puanı
TUTAR_SINIRI = 200_000  # iki sınır arasındaki işlemi turuncu ve sarı olarak ayırır

# Varsayımlar: pilotta ölçülecek
MUSTERI_ONAY_ORANI = 0.80       # turuncu alarmda işlemi kendisi yapan müşterinin 10 dakika içinde onaylama oranı
ITIRAZ_ORANI = 0.50             # sarı bildirimde mağdurun "Ben yapmadım" deme oranı
VERIMLILIK = 6.5 / 8            # 8 saatlik vardiyada incelemeye ayrılan süre

df = pd.read_csv(KLASOR / "alarm_adaylari.csv").sort_values("step", kind="stable").reset_index(drop=True)
saatler, puanlar = df["step"].to_numpy(), df["risk_puani"].to_numpy()


def kayan_sinir(saat, adet):
    """Önceki 24 saatin en yüksek `adet`. puanını döndürür. Yalnızca geçmişe baktığı için canlıda da uygulanabilir."""
    bas, son = np.searchsorted(saatler, saat - 24), np.searchsorted(saatler, saat)
    pencere = puanlar[bas:son]
    return np.partition(pencere, -adet)[-adet] if len(pencere) >= adet else 0.0


test = df[df["step"] >= ILK_SAAT].copy()
ust = test["step"].map({s: kayan_sinir(s, KIRMIZI_KAPASITE) for s in range(ILK_SAAT, SON_SAAT + 1)})
alt = test["step"].map({s: kayan_sinir(s, TOPLAM_KAPASITE) for s in range(ILK_SAAT, SON_SAAT + 1)})
buyuk = test["tutar"] >= TUTAR_SINIRI
test["seviye"] = np.select(
    [test["risk_puani"] >= ust, (test["risk_puani"] >= alt) & buyuk, test["risk_puani"] >= alt],
    ["Kırmızı", "Turuncu", "Sarı"], default="Yeşil",
)

olaylar = test[test["dolandiricilik"] == 1].drop_duplicates("olay_no")


def ozet(secim):
    alarm = test[secim]
    yakalanan = alarm[alarm["dolandiricilik"] == 1].drop_duplicates("olay_no")
    return {
        "gunluk_alarm": len(alarm) / GUN,
        "dogru_alarm_%": 100 * alarm["dolandiricilik"].mean(),
        "yakalanan_olay_%": 100 * len(yakalanan) / len(olaylar),
        "yakalanan_tutar_%": 100 * yakalanan["tutar"].sum() / olaylar["tutar"].sum(),
        "gunluk_yanlis_alarm": (alarm["dolandiricilik"] == 0).sum() / GUN,
    }


s = test["seviye"]
print("1) Karar tablosu\n", pd.DataFrame({
    "Eski kurallar": ozet(test["eski_kural"] == 1),
    "Kırmızı": ozet(s == "Kırmızı"),
    "Turuncu": ozet(s == "Turuncu"),
    "Sarı": ozet(s == "Sarı"),
    "Bekletilen (kırmızı + turuncu)": ozet(s.isin(["Kırmızı", "Turuncu"])),
    "Bütün seviyeler": ozet(s != "Yeşil"),
}).T.round(1).to_string(), "\n")

# Mevcut durum: 10 kişi, hafta içi, inceleme başına 15 dakika
kapasite = 10 * 6.5 * 5 * 60 / 15
gelen = (test["eski_kural"] == 1).sum() / GUN * 7
print(f"2) Mevcut durum: haftada {gelen:.0f} alarm, {kapasite:.0f} inceleme kapasitesi (%{100 * kapasite / gelen:.0f})\n")


def is_listesi(tohum):
    """Analiste düşen işler: kırmızılar doğrudan, turuncular müşteri doğrulamazsa, sarılar itiraz gelirse."""
    rng = np.random.default_rng(tohum)
    a = test[s != "Yeşil"].copy()
    a["olusma"] = (a["step"] - ILK_SAAT) * 60 + rng.uniform(0, 60, len(a))
    sans, fraud = rng.random(len(a)), a["dolandiricilik"] == 1
    turuncu, sari = a["seviye"] == "Turuncu", a["seviye"] == "Sarı"
    a["analist"] = (a["seviye"] == "Kırmızı") | (turuncu & (fraud | (sans > MUSTERI_ONAY_ORANI))) | (sari & fraud & (sans < ITIRAZ_ORANI))
    a["varis"] = a["olusma"] + np.where(turuncu, 10, np.where(sari, rng.uniform(5, 60, len(a)), 0))
    a["oncelik"] = a["seviye"].map({"Kırmızı": 0, "Turuncu": 1, "Sarı": 2})
    return a, a[a["analist"]].sort_values("varis").copy()


def kuyruk(isler, vardiya, ortalama_dk, tohum):
    """Vakaları önce seviyeye, sonra geliş sırasına göre dağıtır. vardiya: 00-08, 08-16 ve 16-24 saatlerindeki kişi sayısı."""
    rng = np.random.default_rng(tohum + 1000)
    sure = rng.triangular(0.5 * ortalama_dk, 0.9 * ortalama_dk, 1.6 * ortalama_dk, len(isler)) / VERIMLILIK
    varis, oncelik = isler["varis"].to_numpy(), isler["oncelik"].to_numpy()
    baslama, bekleyen, mesgul, i, t = np.full(len(isler), np.nan), [], [], 0, 0
    while i < len(isler) or bekleyen:
        while i < len(isler) and varis[i] <= t:
            heapq.heappush(bekleyen, (oncelik[i], varis[i], i))
            i += 1
        while mesgul and mesgul[0] <= t:
            heapq.heappop(mesgul)
        saat = int(ILK_SAAT + t // 60) % 24
        while bekleyen and len(mesgul) < vardiya[saat // 8]:
            _, _, k = heapq.heappop(bekleyen)
            baslama[k] = t
            heapq.heappush(mesgul, t + sure[k])
        t += 1
    return isler.assign(bekleme=baslama - varis, bitis=baslama + sure), sure.sum()


def senaryo(vardiya, ortalama_dk, tekrar=20):
    satirlar = []
    for tohum in range(tekrar):
        _, isler = is_listesi(tohum)
        sonuc, yuk = kuyruk(isler, vardiya, ortalama_dk, tohum)
        k, o = sonuc[sonuc["seviye"] == "Kırmızı"], sonuc[sonuc["seviye"] == "Turuncu"]
        haksiz = sonuc[(sonuc["seviye"] != "Sarı") & (sonuc["dolandiricilik"] == 0)]
        satirlar.append({
            "kisi": sum(vardiya) * 7 / 5,
            "gunluk_inceleme": len(isler) / GUN,
            "doluluk_%": 100 * yuk / (sum(vardiya) * 8 * 60 * GUN),
            "kirmizi_15dk_%": 100 * (k["bekleme"] <= 15).mean(),
            "turuncu_30dk_%": 100 * (o["bekleme"] <= 30).mean(),
            "haksiz_bekletme_ortanca_dk": (haksiz["bitis"] - haksiz["olusma"]).median(),
            "kirmizi_p95_dk": k["bekleme"].quantile(0.95),
            "2_saati_asan_%": 100 * ((sonuc["bitis"] - sonuc["olusma"])[sonuc["seviye"] != "Sarı"] > 120).mean(),
        })
    return pd.DataFrame(satirlar).mean()


planlar = {
    "3-2-2 vardiya, 10 dk": ((3, 2, 2), 10), "2-3-2 vardiya, 10 dk": ((2, 3, 2), 10),
    "3-2-2 vardiya, 12 dk": ((3, 2, 2), 12), "3-2-2 vardiya, 15 dk": ((3, 2, 2), 15),
    "4-3-3 vardiya, 10 dk": ((4, 3, 3), 10), "4-3-3 vardiya, 15 dk": ((4, 3, 3), 15),
    "5-3-3 vardiya, 10 dk": ((5, 3, 3), 10),
}
print("3) Ekip senaryoları (20 tekrarın ortalaması)\n", pd.DataFrame({a: senaryo(*p) for a, p in planlar.items()}).T.round(1).to_string())

# Sabit sınır yoğun günde kapasiteyi aşıyor; iki yöntem bu yüzden gün gün karşılaştırılıyor
gun = (test["step"] - 1) // 24 + 1
sabit = (test["risk_puani"] >= 0.93).groupby(gun).sum()
kayan = (s != "Yeşil").groupby(gun).sum()

fig, ax = plt.subplots(figsize=(8, 4.2))
ax.plot(sabit.index, sabit, color="#9aa5b1", linewidth=2)
ax.plot(kayan.index, kayan, color="#2a78d6", linewidth=2.5)
ax.text(17.3, sabit.max(), "Sabit puan sınırı (0,93)", color="#5b6b7a", va="center")
ax.text(18.2, kayan.loc[18:21].min() - 95, "Son 24 saate göre ayarlanan sınır", color="#2a78d6", fontweight="bold", va="center")
ax.set_title("Sabit sınır yoğun günlerde olağan günün dört katından fazla alarm üretiyor", loc="left", fontweight="bold", fontsize=11)
ax.set_xlabel("Gün")
ax.set_ylabel("Günlük alarm")
ax.set_ylim(0, 1450)
ax.set_xticks(range(16, 32))
ax.grid(axis="y", alpha=0.3)
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
fig.savefig(KLASOR / "alarm_siniri.png", dpi=150)
print("\n4) Günlük alarm\n", pd.DataFrame({"sabit": sabit, "kayan": kayan}).T.to_string())
