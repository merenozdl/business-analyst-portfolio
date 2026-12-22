"""
PayKolay - İade Sürecinin İyileştirilmesi
To-be simülasyonu: aynı 23.864 talep yeni sürece girseydi ne kadar sürerdi?

Yöntem: İyileştirmeler as-is sürecin üstüne sırayla eklenir ve her adımda
süre yeniden hesaplanır. İlk satır (as-is) gerçek veriyle karşılaştırılarak
modelin güvenilirliği kontrol edilir. Sonuçlar tahmindir; varsayımlar
07-gap-analizi-ve-iyilestirmeler.md dosyasında listelenmiştir.

Çalıştırmak için (önce veri_uret.py):  python simulasyon.py
"""
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

VERI = Path(__file__).resolve().parent
SEED = 7
TATILLER = {date(2026, 1, 1), date(2026, 3, 20), date(2026, 3, 21), date(2026, 3, 22),
            date(2026, 4, 23), date(2026, 5, 1), date(2026, 5, 19),
            date(2026, 5, 27), date(2026, 5, 28), date(2026, 5, 29), date(2026, 5, 30)}
KENDI_KAYDI = {"Çift ödeme", "Başarısız ödeme, bakiyeden düşüldü"}
MEVCUT_HAKSIZ = 0.0063          # bugünkü haksız iade oranı

talepler = pd.read_csv(VERI / "talepler.csv", parse_dates=["talep_zamani", "kapanis_zamani"])
talepler = talepler.merge(pd.read_csv(VERI / "isyerleri.csv"), on="isyeri_id")


def is_gunu(t):
    return t.weekday() < 5 and t.date() not in TATILLER


def sonraki_mesai(t):
    while not (is_gunu(t) and t.hour < 18):
        t = (t + timedelta(days=1)).replace(hour=0, minute=0, second=0)
    return t if t.hour >= 9 else t.replace(hour=9, minute=0, second=0)


def sonraki_yukleme(t, saatler):
    d = t
    while True:
        if is_gunu(d):
            for s in saatler:
                y = d.replace(hour=s, minute=0, second=0)
                if y > t:
                    return y
        d = (d + timedelta(days=1)).replace(hour=0, minute=0, second=0)


def simule_et(kendi_kaydi=False, form_yonlendirme=False, erken_hatirlatma=False,
              sik_yukleme=False, kuyruk=1.0, otomatik_onay_limiti=0,
              otomatik_kontrol=False):
    r = np.random.default_rng(SEED)
    kuyrukta = lambda t, ort: sonraki_mesai(t + timedelta(days=float(r.exponential(ort * kuyruk))))
    lognorm = lambda med, s: float(r.lognormal(np.log(med), s))
    saatler = (11, 14, 17) if sik_yukleme else (17,)
    kayit = []
    for x in talepler.itertuples():
        t0 = x.talep_zamani.to_pydatetime()
        t = t0 + timedelta(minutes=12)
        red, otomatik, op_dk = x.sonuc == "Reddedildi", False, 0.0
        kendi = kendi_kaydi and x.talep_nedeni in KENDI_KAYDI

        p_eksik = {"Çağrı merkezi": 0.09, "E-posta": 0.34, "Uygulama içi mesaj": 0.22}[x.kanal]
        eksik = r.random() < (0.04 if form_yonlendirme else p_eksik)

        # İlk inceleme: form ve yönlendirme varsa işyerine soru otomatik gider
        if kendi and otomatik_kontrol:
            pass                                               # 2. aşama: kontrolü sistem yapar
        elif kendi or not form_yonlendirme:
            t = kuyrukta(t, 1.8) + timedelta(minutes=15)
            op_dk += 15
        if eksik:
            t += timedelta(days=lognorm(1.4, 0.7))
            t = kuyrukta(t, 0.8)
            op_dk += 17

        if not kendi:
            op_dk += 0 if form_yonlendirme else 7.5
            zincir = x.isyeri_tipi == "Zincir"
            yanit = lognorm(1.3 if zincir else 4.4, 0.65)
            if not zincir and x.sektor in ("Kafe ve restoran", "Market"):
                yanit *= 1.25
            yanit_t = t + timedelta(days=yanit)
            if erken_hatirlatma and yanit > 1:
                # Otomatik hatırlatma yanıtı yalnızca öne çekebilir, geciktiremez
                yanit_t = min(yanit_t, t + timedelta(days=1 + lognorm(1.8, 0.6)))
            elif not erken_hatirlatma and yanit > 5:
                yanit_t = sonraki_mesai(t + timedelta(days=5)) + timedelta(days=lognorm(1.8, 0.6))
                op_dk += 4.5
            if zincir:
                yanit_t = sonraki_mesai(yanit_t)
            sure_sonu = t + timedelta(days=2)
            if erken_hatirlatma and yanit_t > sure_sonu:       # süre doldu
                if x.tutar <= otomatik_onay_limiti:
                    otomatik, t = True, sure_sonu
                else:                                          # operasyon işyerini arayıp karar verir
                    t = kuyrukta(sure_sonu, 0.95) + timedelta(days=float(r.exponential(1.0)))
                    t = sonraki_mesai(t)
                    op_dk += 20
            else:
                t = kuyrukta(yanit_t, 0.4)
                op_dk += 7.5
        if x.tutar > 1000 and not red and not otomatik:
            t = kuyrukta(t, 0.9)                               # Risk kontrolü değişmiyor

        iade = otomatik or not red
        son = sonraki_yukleme(t, saatler) if iade else t
        kayit.append(((son - t0).total_seconds() / 86400, otomatik, iade, otomatik and red, op_dk))

    s = pd.DataFrame(kayit, columns=["gun", "otomatik", "iade", "haksiz", "op_dk"])
    arama = 1 - np.exp(-0.056 * s.gun * np.where(s.gun > 7, 1.6, 1.0))
    return {"ortalama": s.gun.mean(), "medyan": s.gun.median(), "p90": s.gun.quantile(0.9),
            "3 gün içi %": 100 * (s.gun <= 3).mean(), "tekrar arama %": 100 * arama.mean(),
            "haksız iade %": 100 * (MEVCUT_HAKSIZ + s.haksiz.sum() / s.iade.sum()),
            "operasyon dk/talep": s.op_dk.mean()}


if __name__ == "__main__":
    pd.set_option("display.width", 200)
    gercek = (talepler.kapanis_zamani - talepler.talep_zamani).dt.total_seconds() / 86400
    print(f"Gerçek veri: ortalama {gercek.mean():.2f}, medyan {gercek.median():.2f}, P90 {gercek.quantile(.9):.2f}\n")

    adimlar = [("As-is (model)", {}),
               ("+ Kendi kaydından kontrol", dict(kendi_kaydi=True)),
               ("+ Form ve otomatik yönlendirme", dict(form_yonlendirme=True)),
               ("+ 1. gün hatırlatma, 2. gün karar", dict(erken_hatirlatma=True)),
               ("+ Günde 3 yükleme", dict(sik_yukleme=True)),
               ("+ Kuyruğun yarıya inmesi", dict(kuyruk=0.5))]
    ayar, satirlar = {}, {}
    for ad, ek in adimlar:
        ayar.update(ek)
        satirlar[ad] = simule_et(**ayar)
    print(pd.DataFrame(satirlar).T.round(2).to_string(), "\n")

    tam = dict(kendi_kaydi=True, form_yonlendirme=True, erken_hatirlatma=True, sik_yukleme=True)
    print("Kuyruk duyarlılığı")
    print(pd.DataFrame({f"kuyruk x{q}": simule_et(**tam, kuyruk=q) for q in (1, .75, .5, .25)}).T.round(2).to_string(), "\n")
    print("2. aşama: ödeme kaydını sistemin otomatik kontrol etmesi (kuyruk x0.5)")
    print(pd.DataFrame({"otomatik kontrol": simule_et(**tam, kuyruk=.5, otomatik_kontrol=True)}).T.round(2).to_string(), "\n")
    print("Otomatik onay (kuyruk x0.5)")
    print(pd.DataFrame({f"limit {l} TL": simule_et(**tam, kuyruk=.5, otomatik_onay_limiti=l) for l in (0, 100, 250, 500)}).T.round(2).to_string())
