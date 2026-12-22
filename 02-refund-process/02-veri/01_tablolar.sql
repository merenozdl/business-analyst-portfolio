-- PayKolay İade Süreci: tabloları oluştur
-- DBeaver'da bootcamp veritabanına bağlıyken çalıştır (Alt+X ile tüm script)

CREATE SCHEMA IF NOT EXISTS iade;

CREATE TABLE iade.isyerleri (
    isyeri_id    VARCHAR(5)  PRIMARY KEY,
    isyeri_tipi  VARCHAR(20) NOT NULL,   -- Zincir / Küçük işletme
    sektor       VARCHAR(30) NOT NULL,
    sehir        VARCHAR(20) NOT NULL
);

CREATE TABLE iade.talepler (
    talep_id              VARCHAR(7)    PRIMARY KEY,
    musteri_id            VARCHAR(6)    NOT NULL,
    isyeri_id             VARCHAR(5)    NOT NULL REFERENCES iade.isyerleri (isyeri_id),
    islem_id              VARCHAR(10)   NOT NULL,
    talep_zamani          TIMESTAMP     NOT NULL,
    kanal                 VARCHAR(30)   NOT NULL,   -- Çağrı merkezi / E-posta / Uygulama içi mesaj
    talep_nedeni          VARCHAR(50)   NOT NULL,
    tutar                 NUMERIC(10,2) NOT NULL,
    sonuc                 VARCHAR(20)   NOT NULL,   -- İade edildi / Reddedildi
    kapanis_zamani        TIMESTAMP     NOT NULL,
    sonradan_geri_alindi  BOOLEAN       NOT NULL    -- iade yapıldıktan sonra haksız çıkıp geri alındı mı
);

CREATE TABLE iade.olay_gunlugu (
    olay_id    INTEGER     PRIMARY KEY,
    talep_id   VARCHAR(7)  NOT NULL REFERENCES iade.talepler (talep_id),
    aktivite   VARCHAR(50) NOT NULL,
    baslangic  TIMESTAMP   NOT NULL,
    bitis      TIMESTAMP   NOT NULL,
    ekip       VARCHAR(30) NOT NULL
);
