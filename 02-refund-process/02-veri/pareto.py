"""
PayKolay - İade Sürecinin İyileştirilmesi
Pareto grafiği: beklemenin ne kadarı hangi nedenden geliyor?

Hesap, 03-mevcut-durum-analizi.sql dosyasındaki 2. sorguyla aynıdır:
bir adımın önündeki bekleme = adımın başlangıcı - önceki adımın bitişi.

Çalıştırmak için (önce veri_uret.py):  python pareto.py
Çıktı: ../05-pareto.png
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

VERI = Path(__file__).resolve().parent
CIKTI = VERI.parent / "05-pareto.png"

# Hangi adımın önündeki bekleme hangi nedene yazılıyor?
NEDEN = {
    "İşyeri yanıtladı": "İşyeri yanıtını\nbekleme",
    "İşyerine hatırlatma yapıldı": "İşyeri yanıtını\nbekleme",
    "Talep incelendi": "İlk inceleme\nkuyruğu",
    "İade onaylandı": "Onay / red\nkuyruğu",
    "Müşteriye red bildirildi": "Onay / red\nkuyruğu",
    "Bakiyeye yüklendi": "Toplu yükleme\nsaati",
    "Müşteri eksik bilgiyi iletti": "Müşteriden\neksik bilgi",
    "Talep yeniden incelendi": "Yeniden\ninceleme",
    "Risk kontrolü yapıldı": "Risk\nkontrolü",
}

# 1. Beklemeleri hesapla (SQL'deki LAG'in karşılığı: groupby + shift)
olaylar = pd.read_csv(VERI / "olay_gunlugu.csv", parse_dates=["baslangic", "bitis"])
olaylar = olaylar[olaylar.aktivite != "Müşteri tekrar aradı"]
olaylar = olaylar.sort_values(["talep_id", "baslangic", "olay_id"])
onceki_bitis = olaylar.groupby("talep_id")["bitis"].shift()
olaylar["bekleme_gun"] = (olaylar.baslangic - onceki_bitis).dt.total_seconds() / 86400

# 2. Nedene göre topla, büyükten küçüğe sırala, birikimli payı bul
toplam = olaylar.groupby(olaylar.aktivite.map(NEDEN))["bekleme_gun"].sum()
pay = (100 * toplam / olaylar.bekleme_gun.sum()).sort_values(ascending=False)
birikimli = pay.cumsum()
print(pd.DataFrame({"pay": pay, "birikimli": birikimli}).round(1)
      .rename(index=lambda x: x.replace("\n", " ")).to_string())


# 3. Çiz: çubuk = pay, çizgi = birikimli pay
def yuzde(x):
    return f"%{x:.1f}".replace(".", ",")


fig, ax = plt.subplots(figsize=(9.5, 5))
renkler = ["#1F4E79"] * 2 + ["#B8C4D0"] * (len(pay) - 2)     # ilk iki neden vurgulu
ax.bar(pay.index, pay, color=renkler, width=0.7)
ax.plot(pay.index, birikimli, color="#C55A11", marker="o", linewidth=1.8)
for i, p in enumerate(pay):
    ax.text(i, p - 5 if i == 0 else p + 1.2, yuzde(p), ha="center",
            color="white" if i == 0 else "#222222")
for i in (1, 2):
    ax.text(i + 0.08, birikimli.iloc[i] - 6, "birikimli " + yuzde(birikimli.iloc[i]),
            color="#C55A11", fontsize=9.5)
ax.set_ylim(0, 110)
ax.set_ylabel("Toplam beklemedeki pay (%)")
ax.set_title("Beklemenin %80'i iki nedenden geliyor: işyeri yanıtı ve ilk inceleme kuyruğu",
             loc="left", fontsize=12, fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(axis="x", labelsize=9, length=0)
fig.tight_layout()
fig.savefig(CIKTI, dpi=160)
