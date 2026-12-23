-- PayKolay iade süreci: mevcut durum analizi (Measure)
-- Bulgular: 03-mevcut-durum-analizi.md

-- ------------------------------------------------------------
-- Soru 1: Rapordaki "ortalama 9 gün" değerinin doğrulanması
-- ------------------------------------------------------------
WITH sureler AS (
    SELECT talep_id,
           EXTRACT(EPOCH FROM (kapanis_zamani - talep_zamani)) / 86400 AS gun
    FROM iade.talepler
)
SELECT COUNT(*)                                                              AS talep_sayisi,
       ROUND(AVG(gun)::numeric, 2)                                           AS ortalama,
       ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY gun))::numeric, 2) AS medyan,
       ROUND((PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY gun))::numeric, 2) AS p90,
       ROUND(100.0 * COUNT(*) FILTER (WHERE gun <= 3) / COUNT(*), 1)         AS uc_gun_ici_yuzde
FROM sureler;

-- ------------------------------------------------------------
-- Soru 2: Sürenin kaybolduğu adımlar
-- Her satır, o adım başlamadan önceki beklemeyi gösterir.
-- Müşterinin tekrar araması süreç adımı olmadığı için hesaba katılmaz.
-- ------------------------------------------------------------
WITH adimlar AS (
    SELECT talep_id, aktivite, baslangic,
           LAG(bitis) OVER (PARTITION BY talep_id ORDER BY baslangic, olay_id) AS onceki_bitis
    FROM iade.olay_gunlugu
    WHERE aktivite <> 'Müşteri tekrar aradı'
),
beklemeler AS (
    SELECT aktivite,
           EXTRACT(EPOCH FROM (baslangic - onceki_bitis)) / 86400 AS bekleme_gun
    FROM adimlar
    WHERE onceki_bitis IS NOT NULL
)
SELECT aktivite,
       COUNT(*)                                AS adet,
       ROUND(AVG(bekleme_gun)::numeric, 2)     AS ort_bekleme_gun,
       ROUND(SUM(bekleme_gun)::numeric, 0)     AS toplam_bekleme_gun,
       ROUND((100.0 * SUM(bekleme_gun) / SUM(SUM(bekleme_gun)) OVER ())::numeric, 1) AS pay_yuzde
FROM beklemeler
GROUP BY aktivite
ORDER BY toplam_bekleme_gun DESC;

-- Talep başına gerçekten çalışılan süre (dakika)
SELECT ROUND((SUM(EXTRACT(EPOCH FROM (bitis - baslangic))) / 60
              / COUNT(DISTINCT talep_id))::numeric, 0) AS talep_basina_islem_dk
FROM iade.olay_gunlugu
WHERE aktivite <> 'Müşteri tekrar aradı';

-- ------------------------------------------------------------
-- Soru 3: İşyeri tipine göre yanıt süresi
-- ------------------------------------------------------------
WITH isyeri_suresi AS (
    SELECT talep_id,
           EXTRACT(EPOCH FROM (MAX(baslangic) FILTER (WHERE aktivite = 'İşyeri yanıtladı')
                             - MAX(bitis)     FILTER (WHERE aktivite = 'İşyerine soruldu'))) / 86400 AS isyeri_gun
    FROM iade.olay_gunlugu
    GROUP BY talep_id
)
SELECT i.isyeri_tipi,
       COUNT(*)                             AS talep_sayisi,
       ROUND(AVG(s.isyeri_gun)::numeric, 2) AS isyeri_bekleme_gun
FROM iade.talepler t
JOIN iade.isyerleri i ON i.isyeri_id = t.isyeri_id
JOIN isyeri_suresi  s ON s.talep_id  = t.talep_id
GROUP BY i.isyeri_tipi
ORDER BY isyeri_bekleme_gun DESC;

-- ------------------------------------------------------------
-- Soru 4: Talep nedenine göre işyerinin red oranı
-- Red oranı çok düşükse işyerine sormak gereksiz bir bekleme yaratıyor olabilir
-- ------------------------------------------------------------
SELECT talep_nedeni,
       COUNT(*)                                                                  AS talep_sayisi,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1)                        AS pay_yuzde,
       ROUND(100.0 * COUNT(*) FILTER (WHERE sonuc = 'Reddedildi') / COUNT(*), 1) AS red_yuzde
FROM iade.talepler
GROUP BY talep_nedeni
ORDER BY red_yuzde;

-- ------------------------------------------------------------
-- Soru 5: Çözüm süresi ile tekrar arama ilişkisi
-- LEFT JOIN, hiç aramayan müşterileri de hesaba katar
-- ------------------------------------------------------------
WITH aramalar AS (
    SELECT talep_id, COUNT(*) AS arama_sayisi
    FROM iade.olay_gunlugu
    WHERE aktivite = 'Müşteri tekrar aradı'
    GROUP BY talep_id
),
birlesik AS (
    SELECT EXTRACT(EPOCH FROM (t.kapanis_zamani - t.talep_zamani)) / 86400 AS gun,
           COALESCE(a.arama_sayisi, 0) AS arama_sayisi
    FROM iade.talepler t
    LEFT JOIN aramalar a ON a.talep_id = t.talep_id
)
SELECT CASE WHEN gun <= 3  THEN '1) 0-3 gün'
            WHEN gun <= 7  THEN '2) 3-7 gün'
            WHEN gun <= 14 THEN '3) 7-14 gün'
            ELSE '4) 14 günden uzun' END AS sure_grubu,
       COUNT(*)          AS talep_sayisi,
       ROUND(100.0 * COUNT(*) FILTER (WHERE arama_sayisi > 0) / COUNT(*), 1) AS tekrar_arayan_yuzde,
       SUM(arama_sayisi) AS toplam_arama
FROM birlesik
GROUP BY 1
ORDER BY 1;

-- ------------------------------------------------------------
-- Soru 6: Denge ölçütü olarak sonradan haksız çıkan iade oranı
-- ------------------------------------------------------------
SELECT COUNT(*)                                     AS iade_sayisi,
       COUNT(*) FILTER (WHERE sonradan_geri_alindi) AS haksiz_iade,
       ROUND(100.0 * COUNT(*) FILTER (WHERE sonradan_geri_alindi) / COUNT(*), 2) AS haksiz_iade_yuzde
FROM iade.talepler
WHERE sonuc = 'İade edildi';
