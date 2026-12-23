# KPI'lar ve Maliyet-Fayda: İade Süreci (Control)

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0
**Hesap tablosu:** [08-maliyet-fayda.xlsx](08-maliyet-fayda.xlsx) · **Beklenen etkiler:** [07](07-gap-analizi-ve-iyilestirmeler.md)

## Özet

1. aşama yaklaşık **815 bin TL** yatırımla ayda **1.400 saat** çalışma süresi kazandırabilir. Bu sürenin yarısı başka işlerde değerlendirilirse yatırım **yaklaşık 3 ayda** geri döner. Kötümser senaryoda ise ilk yıl **409 bin TL zarar** var. Sonucu belirleyen, sürenin ne kadar kazanıldığından çok **kazanılan sürenin gerçekten kullanılıp kullanılmadığı**. Tutarlar varsayımlara dayanıyor.

## 1. KPI'lar

| # | KPI | Bugün | 1. aşama hedefi | Uyarı eşiği | Sıklık | Sahibi |
| --- | --- | --- | --- | --- | --- | --- |
| K1 | Ortalama çözüm süresi | 8,5 gün | ≤ 3 gün | > 4 gün | Haftalık | Operasyon Müdürü |
| K2 | P90 çözüm süresi | 14,0 gün | ≤ 6 gün | > 8 gün | Haftalık | Operasyon Müdürü |
| K3 | Tekrar arayan müşteri oranı | %45,7 | ≤ %20 | > %25 | Aylık | Çağrı merkezi ekip lideri |
| K4 | İşyerinin 2 gün içinde yanıtladığı taleplerin oranı | %30 | İlk 3 ayın verisiyle belirlenecek | %30'un altı | Haftalık | İşyeri İlişkileri |
| K5 | Eksik bilgiyle açılan talep oranı | %13 | ≤ %5 | > %8 | Haftalık | Çağrı merkezi ekip lideri |
| **D1** | **Denge:** Haksız çıkan iade oranı | %0,63 | ≤ %0,63 | > %0,9 | Aylık | Risk ve Uyum |

- **K1 hakkında:** Künyedeki hedef 3 gün. Simülasyon 1. aşama için yaklaşık 3,1 gün gösteriyor; hedefe 2. aşamayla (yaklaşık 2,8 gün) ulaşılması bekleniyor.
- **K4 hakkında:** Bugünkü oran işyerine soru sorulan bütün talepler için. Yeni süreçte çift ve başarısız ödemeler bu orana girmeyecek.
- **D1 eşiğinin gerekçesi:** Son 6 ayda aylık oran %0,47 ile %0,85 arasında değişti. %0,9 eşiği, yanlış alarmı önlemek için bu doğal dalgalanmanın üzerinde belirlendi.

## 2. İzleme panosu

| Bölüm | Görsel | Cevapladığı soru |
| --- | --- | --- |
| Üst sıra | K1, K2, K3 ve D1 kartları; hedef ve geçen aya göre değişim | Hedeflere göre durum nedir? |
| Orta | Ortalama ve P90 süresinin haftalık çizgi grafiği, hedef çizgisiyle | İyileşme kalıcı mı? |
| Alt sol | Bekleme nedenlerine göre çubuk grafik (Pareto) | Bekleme hangi adımlarda oluşuyor? |
| Alt sağ | İşyeri tipine göre yanıt süresi | Hangi işyeri grubu gecikiyor? |

**Filtreler:** dönem, talep nedeni, işyeri tipi, kanal.

### Aylık KPI sorgusu

```sql
WITH surec AS (
    SELECT t.talep_id, t.sonuc, t.sonradan_geri_alindi,
           DATE_TRUNC('month', t.talep_zamani) AS ay,
           EXTRACT(EPOCH FROM (t.kapanis_zamani - t.talep_zamani)) / 86400 AS gun
    FROM iade.talepler t
),
aramalar AS (
    SELECT DISTINCT talep_id FROM iade.olay_gunlugu WHERE aktivite = 'Müşteri tekrar aradı'
)
SELECT TO_CHAR(s.ay, 'YYYY-MM') AS ay,
       COUNT(*) AS talep,
       ROUND(AVG(s.gun)::numeric, 1) AS ortalama_gun,
       ROUND((PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY s.gun))::numeric, 1) AS p90_gun,
       ROUND(100.0 * COUNT(*) FILTER (WHERE s.gun <= 3) / COUNT(*), 1) AS uc_gun_ici_yuzde,
       ROUND(100.0 * COUNT(a.talep_id) / COUNT(*), 1) AS tekrar_arama_yuzde,
       ROUND(100.0 * COUNT(*) FILTER (WHERE s.sonradan_geri_alindi)
             / NULLIF(COUNT(*) FILTER (WHERE s.sonuc = 'İade edildi'), 0), 2) AS haksiz_iade_yuzde
FROM surec s
LEFT JOIN aramalar a ON a.talep_id = s.talep_id
GROUP BY s.ay
ORDER BY s.ay;
```

## 3. Kontrol planı

| Durum | İlk adım | Sorumlu |
| --- | --- | --- |
| K1 veya K2 iki hafta üst üste eşiği aşarsa | Pareto grafiğinden uzayan beklemenin belirlenmesi | Operasyon Müdürü |
| K4 düşerse | Geç yanıt veren işyerlerinin listelenmesi ve bu işyerleriyle görüşülmesi | İşyeri İlişkileri |
| K5 yükselirse | Eksik kalan form alanlarının belirlenmesi ve formun düzeltilmesi | Çağrı merkezi ekip lideri |
| **D1 eşiği aşarsa** | Kayıttan kontrol kuralının durdurulması ve haksız çıkan iadelerin incelenmesi | Risk ve Uyum |

**Pilot:** Yeni süreç bütün şirkete açılmadan önce 4 hafta boyunca taleplerin bir bölümünde denenmeli. Kuyruğun gerçekten kısalıp kısalmadığı ve D1'in artıp artmadığı burada görülür.

## 4. Maliyet-fayda (1. aşama)

| | Kötümser | Baz | İyimser |
| --- | --- | --- | --- |
| Kazanılan süre (saat/ay) | 979 | 1.413 | 1.422 |
| Bu sürenin değerlendirilen kısmı | %25 | %50 | %75 |
| Toplam yatırım | 1.365 bin TL | 815 bin TL | 665 bin TL |
| Aylık net fayda | 80 bin TL | 301 bin TL | 470 bin TL |
| **Geri ödeme süresi** | **17 ay** | **2,7 ay** | **1,4 ay** |
| **1. yıl net kazanç** | **-409 bin TL** | **2,8 milyon TL** | **5,0 milyon TL** |
| 1. yıl ROI | -%30 | %343 | %748 |

**En kritik varsayım:** Kazanılan süre kendiliğinden tasarrufa dönüşmez; boşalan süre başka işlere yönlendirilmezse mali fayda gerçekleşmez. Baz senaryoda yatırımın bir yılda geri dönmesi için kazanılan sürenin **en az %14'ü** değerlendirilmeli; kötümser senaryoda bu oran %32.

**Hesaba katılmayanlar:** müşteri memnuniyeti, karekod kullanımına etkisi, şikâyetlerdeki azalma. Bunlar olumlu etkiler; ölçülmedikleri için rakam verilmedi.

**Varsayıma dayanan değerler:** çalışan maliyeti (65.000 TL/ay), geliştirme günü maliyeti (10.000 TL) ve gün sayıları, bildirim birim maliyeti, değerlendirilen süre oranı. Talep sayısı, operasyon süresi ve arama sayısı veriden geliyor.

## 5. Öneri

1. aşama **4 haftalık pilotla** başlatılmalı. Yönetimden istenen iki karar: pilot onayı ve boşalan operasyon süresinin hangi işe yönlendirileceği.
