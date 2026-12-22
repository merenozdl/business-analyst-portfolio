"""
PayKolay - İade Sürecinin İyileştirilmesi
Sentetik veri üretimi: isyerleri.csv, talepler.csv, olay_gunlugu.csv

Veri tamamen kurgusaldır. Bugünkü (as-is) sürecin davranışı aşağıdaki
varsayımlarla koda gömülmüştür; analizde bu varsayımları bilmiyormuş gibi
davranıp SQL ile bulmaya çalışıyoruz.

Çalıştırmak için:  python veri_uret.py
Aynı SEED ile her çalıştırmada aynı veri üretilir.
"""
from datetime import datetime, timedelta, date
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
rng = np.random.default_rng(SEED)
OUT = Path(__file__).resolve().parent

BASLANGIC = datetime(2026, 1, 1)
BITIS = datetime(2026, 6, 30, 23, 59)
AYLIK_TALEP = 4000

# Resmî tatiller (operasyon ve finans çalışmaz)
TATILLER = {date(2026, 1, 1), date(2026, 3, 20), date(2026, 3, 21), date(2026, 3, 22),
            date(2026, 4, 23), date(2026, 5, 1), date(2026, 5, 19),
            date(2026, 5, 27), date(2026, 5, 28), date(2026, 5, 29), date(2026, 5, 30)}


# ---------- Zaman yardımcıları ----------
def is_gunu(d):
    return d.weekday() < 5 and d.date() not in TATILLER


def sonraki_mesai(t, bas=9, son=18):
    """t anından sonraki ilk mesai anı (hafta içi, tatil değil, 09:00–18:00)."""
    if is_gunu(t) and bas <= t.hour < son:
        return t
    if is_gunu(t) and t.hour < bas:
        return t.replace(hour=bas, minute=0, second=0)
    d = (t + timedelta(days=1)).replace(hour=bas, minute=0, second=0)
    while not is_gunu(d):
        d += timedelta(days=1)
    return d


def kuyruk_bekle(t, ort_gun):
    """Kuyrukta bekleme: üstel dağılımlı takvim süresi, sonra mesaiye yuvarlanır."""
    return sonraki_mesai(t + timedelta(days=rng.exponential(ort_gun)))


def dk(a, b):
    return timedelta(minutes=float(rng.uniform(a, b)))


def sonraki_toplu_yukleme(t):
    """Finans iadeleri iş günlerinde saat 17:00'de toplu yükler."""
    d = t.replace(hour=17, minute=0, second=0)
    if not (is_gunu(t) and t < d):
        d = (t + timedelta(days=1)).replace(hour=17, minute=0, second=0)
        while not is_gunu(d):
            d += timedelta(days=1)
    return d


# ---------- İşyerleri ----------
N_ISYERI = 1800
sektorler = ["Market", "Kafe ve restoran", "Giyim", "Elektronik", "Eczane", "Diğer"]
sektor_p = [0.28, 0.27, 0.15, 0.08, 0.10, 0.12]
sehirler = ["İstanbul", "Ankara", "İzmir", "Bursa", "Antalya", "Diğer"]
sehir_p = [0.42, 0.14, 0.11, 0.07, 0.06, 0.20]
isyerleri = pd.DataFrame({
    "isyeri_id": [f"I{i:04d}" for i in range(1, N_ISYERI + 1)],
    "isyeri_tipi": rng.choice(["Zincir", "Küçük işletme"], N_ISYERI, p=[0.12, 0.88]),
    "sektor": rng.choice(sektorler, N_ISYERI, p=sektor_p),
    "sehir": rng.choice(sehirler, N_ISYERI, p=sehir_p),
})
# Zincirler çok daha fazla işlem alır, bu yüzden daha çok talep üretir
agirlik = np.where(isyerleri.isyeri_tipi == "Zincir", 6.0, 1.0) * rng.lognormal(0, 0.5, N_ISYERI)
agirlik = agirlik / agirlik.sum()

# ---------- Talep nedenleri ----------
NEDENLER = ["Ürün iadesi", "Yanlış tutar", "Çift ödeme", "Başarısız ödeme, bakiyeden düşüldü"]
NEDEN_P = {"Giyim": [0.68, 0.14, 0.08, 0.10], "Elektronik": [0.66, 0.14, 0.08, 0.12],
           "Market": [0.30, 0.26, 0.20, 0.24], "Kafe ve restoran": [0.22, 0.30, 0.22, 0.26],
           "Eczane": [0.40, 0.22, 0.16, 0.22], "Diğer": [0.45, 0.20, 0.15, 0.20]}
RED_OLASILIGI = {"Ürün iadesi": 0.16, "Yanlış tutar": 0.10, "Çift ödeme": 0.03,
                 "Başarısız ödeme, bakiyeden düşüldü": 0.01}

# ---------- Talepler ve olay günlüğü ----------
talepler, olaylar = [], []
gun = BASLANGIC
sayac = 0
gunluk_ort = AYLIK_TALEP * 12 / 365
while gun <= BITIS:
    carpan = 1.15 if gun.weekday() in (5, 6) else 0.94   # hafta sonu karekod ödemesi daha çok
    for _ in range(rng.poisson(gunluk_ort * carpan)):
        sayac += 1
        tid = f"T{sayac:06d}"
        isy = isyerleri.iloc[rng.choice(N_ISYERI, p=agirlik)]
        neden = rng.choice(NEDENLER, p=NEDEN_P[isy.sektor])
        kanal = rng.choice(["Çağrı merkezi", "E-posta", "Uygulama içi mesaj"], p=[0.80, 0.15, 0.05])
        tutar = round(float(min(rng.lognormal(np.log(180), 1.0), 25000)), 2)
        t0 = gun + timedelta(hours=float(rng.uniform(8, 22)))
        ev = []

        def ekle(aktivite, bas, bit, ekip):
            ev.append((tid, aktivite, bas, bit, ekip))

        # 1. Talebin alınması
        t = t0
        e = t + dk(6, 15)
        ekle("Talep alındı", t, e, "Çağrı merkezi" if kanal == "Çağrı merkezi" else "Müşteri hizmetleri")
        ekle("Operasyona iletildi", e, e + dk(1, 3), "Çağrı merkezi" if kanal == "Çağrı merkezi" else "Müşteri hizmetleri")
        t = e + dk(1, 3)

        # 2. Operasyon kuyruğu ve inceleme
        t = kuyruk_bekle(t, 1.8)
        e = t + dk(10, 20)
        ekle("Talep incelendi", t, e, "Operasyon")
        t = e

        # 3. Eksik bilgi: e-postayla gelen taleplerde çok daha sık (yapılandırılmış form yok)
        p_eksik = {"Çağrı merkezi": 0.09, "E-posta": 0.34, "Uygulama içi mesaj": 0.22}[kanal]
        if rng.random() < p_eksik:
            ekle("Müşteriden eksik bilgi istendi", t, t + dk(3, 8), "Operasyon")
            cevap = t + timedelta(days=float(rng.lognormal(np.log(1.4), 0.7)))
            ekle("Müşteri eksik bilgiyi iletti", cevap, cevap, "Müşteri")
            t = kuyruk_bekle(cevap, 0.8)
            e = t + dk(8, 15)
            ekle("Talep yeniden incelendi", t, e, "Operasyon")
            t = e

        # 4. İşyerine soruluyor (bugünkü süreçte her neden için)
        e = t + dk(5, 10)
        ekle("İşyerine soruldu", t, e, "Operasyon")
        t = e
        zincir = isy.isyeri_tipi == "Zincir"
        yanit = timedelta(days=float(rng.lognormal(np.log(1.3 if zincir else 4.4), 0.65)))
        if not zincir and isy.sektor in ("Kafe ve restoran", "Market"):
            yanit *= 1.25
        esik = timedelta(days=5)
        if yanit > esik:
            hat = sonraki_mesai(t + esik)
            ekle("İşyerine hatırlatma yapıldı", hat, hat + dk(3, 6), "Operasyon")
            yanit_t = hat + timedelta(days=float(rng.lognormal(np.log(1.8), 0.6)))
        else:
            yanit_t = t + yanit
        if zincir:
            yanit_t = sonraki_mesai(yanit_t)
        onay = rng.random() >= RED_OLASILIGI[neden]
        ekle("İşyeri yanıtladı", yanit_t, yanit_t, "İşyeri")
        t = yanit_t

        if onay:
            # 5. Risk kontrolü (1.000 TL üzeri)
            if tutar > 1000:
                t = kuyruk_bekle(t, 0.9)
                e = t + dk(15, 30)
                ekle("Risk kontrolü yapıldı", t, e, "Risk ve Uyum")
                t = e
            # 6. Operasyon iadeyi onaylıyor
            t = kuyruk_bekle(t, 0.4)
            e = t + dk(5, 10)
            ekle("İade onaylandı", t, e, "Operasyon")
            # 7. Finans toplu yükleme
            y = sonraki_toplu_yukleme(e)
            ekle("Bakiyeye yüklendi", y, y + dk(1, 2), "Finans")
            kapanis = y + dk(2, 5)
            sonuc = "İade edildi"
        else:
            t = kuyruk_bekle(t, 0.4)
            e = t + dk(5, 10)
            ekle("Müşteriye red bildirildi", t, e, "Operasyon")
            kapanis = e + dk(1, 3)
            sonuc = "Reddedildi"
        ekle("Talep kapatıldı", kapanis, kapanis, "Operasyon")

        # 8. Müşterinin tekrar araması: açık kalınan her gün için küçük bir olasılık
        acik_gun = (kapanis - t0).total_seconds() / 86400
        n_ara = rng.poisson(0.056 * acik_gun * (1.6 if acik_gun > 7 else 1.0))
        for _ in range(int(n_ara)):
            a = t0 + timedelta(days=float(rng.uniform(1, max(acik_gun, 1.01))))
            if a < kapanis:
                ekle("Müşteri tekrar aradı", a, a + dk(4, 10), "Çağrı merkezi")

        geri_alindi = bool(onay and rng.random() < (0.012 if neden == "Ürün iadesi" else 0.002))
        talepler.append((tid, f"M{rng.integers(1, 60000):05d}", isy.isyeri_id, f"Q{rng.integers(10**8, 10**9)}",
                         t0, kanal, neden, tutar, sonuc, kapanis, geri_alindi))
        olaylar.extend(ev)
    gun += timedelta(days=1)

talepler = pd.DataFrame(talepler, columns=[
    "talep_id", "musteri_id", "isyeri_id", "islem_id", "talep_zamani", "kanal",
    "talep_nedeni", "tutar", "sonuc", "kapanis_zamani", "sonradan_geri_alindi"])
olaylar = pd.DataFrame(olaylar, columns=["talep_id", "aktivite", "baslangic", "bitis", "ekip"])
olaylar = olaylar.sort_values(["talep_id", "baslangic"]).reset_index(drop=True)
olaylar.insert(0, "olay_id", range(1, len(olaylar) + 1))

for df, cols in ((talepler, ["talep_zamani", "kapanis_zamani"]), (olaylar, ["baslangic", "bitis"])):
    for c in cols:
        df[c] = pd.to_datetime(df[c]).dt.floor("s")

isyerleri.to_csv(OUT / "isyerleri.csv", index=False, encoding="utf-8")
talepler.to_csv(OUT / "talepler.csv", index=False, encoding="utf-8")
olaylar.to_csv(OUT / "olay_gunlugu.csv", index=False, encoding="utf-8")
print(f"isyerleri: {len(isyerleri)}, talepler: {len(talepler)}, olay_gunlugu: {len(olaylar)}")
