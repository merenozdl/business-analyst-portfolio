# İş Gereksinimleri Dokümanı (BRD): Karekod ile Ödeme

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0
**İlgili dokümanlar:** Proje Künyesi (01), BPMN as-is (02), BPMN to-be (03), Gap Analizi (04)

Öncelik: **M** Must · **S** Should · **C** Could · **W** Won't (bu sürümde değil)
Kaynak: **G** = Gap Analizi satırı · **K** = Proje Künyesi kararı

## 1. İş gereksinimleri

| ID | Gereksinim | Kaynak |
| --- | --- | --- |
| BR-01 | Mobil uygulama üzerinden yapılan işyeri ödemelerinin hacmi 12 ay içinde %20 artmalı | Künye: iş hedefi |
| BR-02 | Karekodla ödeme yapan aktif kullanıcı oranı lansmandan 6 ay sonra en az %15 olmalı | Künye: KPI |

## 2. Paydaş gereksinimleri

| ID | Gereksinim | Kaynak |
| --- | --- | --- |
| SR-01 | Müşteri, kart kullanmadan PayKolay bakiyesiyle mağazada ödeme yapabilmeli | G1 |
| SR-02 | Müşteri, günlük karekod harcamasını kendi belirlediği limitle sınırlayabilmeli | G9 |
| SR-03 | İşyeri, karekodla aldığı ödemeleri anlık ve gün sonunda görebilmeli | G10, G12 |
| SR-04 | Risk ve Uyum ekibi, 10.000 TL üzeri karekod ödemelerini inceleyebilmeli | G11 |
| SR-05 | Çağrı merkezi, karekod ödeme sorunlarını çözebilmeli | G13 |

## 3. Fonksiyonel gereksinimler

### 3.1 Ödemenin başlatılması

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | --- | --- |
| FR-01 | Uygulama, ana ekranda tek dokunuşla kamerayı açan "Karekodla öde" kısayolu sunmalı | M | G3 |
| FR-02 | Uygulama, TR Karekod standardındaki dinamik karekodu okuyup işyeri, tutar ve işlem kodunu çözümlemeli | M | G4 |
| FR-03 | Karekod okunamazsa uygulama, POS ekranında gösterilen işlem kodunun elle girilmesine izin vermeli | S | G5 |
| FR-04 | Statik karekod okutulduğunda uygulama ödemeyi başlatmamalı ve "Bu karekod türü desteklenmiyor" mesajı göstermeli | M | K: dinamik karekod |
| FR-05 | Daha önce ödemesi yapılmış bir dinamik karekodla ikinci ödeme yapılamamalı; uygulama "Bu karekodla ödeme zaten yapıldı" mesajı göstermeli | M | G4 |
| FR-27 | Sistem, başarısız karekod okuma denemelerini kaydetmeli ve okuma hatası oranı raporlanabilmeli | S | G5 |
**Öncelik notu (FR-03):** Must değil Should, çünkü karekod okunamasa da kullanıcı tekrar deneyebilir ya da başka bir yöntemle ödeyebilir; ürün bu özellik olmadan da canlıya çıkabilir. Ancak her başarısız okuma, kaybedilen bir işlem demek. Lansmandan sonra okuma hatası oranı izlenecek (FR-27); oran %5'in üzerine çıkarsa FR-03 Must'a yükseltilecek.

### 3.2 Onay

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | --- | --- |
| FR-06 | Onay ekranında işyeri adı ve ödeme tutarı gösterilmeli | M | G6 |
| FR-07 | Ödeme, biyometrik doğrulama ya da uygulama şifresiyle onaylanmadan gerçekleşmemeli | M | G6 |
| FR-08 | Onay 60 saniye içinde verilmezse sistem işlemi iptal etmeli ve "İşlem zaman aşımına uğradı" mesajı göstermeli | M | G7 |

### 3.3 Kontroller

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | --- | --- |
| FR-09 | Bakiye ödeme tutarından azsa sistem ödemeyi reddetmeli ve yetersiz bakiye uyarısı göstermeli | M | G8 |
| FR-10 | Ödeme, kullanıcının o günkü karekod ödemeleri toplamını günlük limitin üzerine çıkarıyorsa sistem ödemeyi reddetmeli ve kalan günlük limiti göstermeli | M | G9 |
| FR-11 | Günlük limit, Türkiye saatiyle her gün 00:00'da sıfırlanmalı | M | G9 |

### 3.4 Ödemenin tamamlanması

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | --- | --- |
| FR-12 | Onaylanan ödemede sistem tutarı bakiyeden düşmeli ve ödemeyi işyeri, tutar, tarih-saat ve işlem koduyla kaydetmeli | M | G1, G2 |
| FR-13 | Başarılı ödemeden sonra sistem müşteriye anlık bildirim göndermeli | M | G10 |
| FR-14 | Başarılı ödemeden sonra sistem ödeme onayını işyerine iletmeli ve onay POS ekranında görünmeli | M | G10, G14 |
| FR-22 | Uygulama, işlem geçmişinde karekod ödemelerini işyeri adı, tutar, tarih-saat ve durum (başarılı, reddedildi, zaman aşımı) bilgileriyle göstermeli; karekod ödemeleri "Karekod" etiketiyle diğer işlemlerden ayırt edilebilmeli | M | G1, G13 |
| FR-23 | Başarılı ödemeden sonra uygulama, işyeri adı, tutar ve işlem kodunu içeren bir başarı ekranı göstermeli | M | G6, G14 |
| FR-24 | Ödeme ya tamamen gerçekleşmeli ya da hiç gerçekleşmemeli: bakiyeden düşülüp işyerine iletilemeyen tutar otomatik olarak bakiyeye geri yüklenmeli; bağlantı kesilirse uygulama yeniden bağlandığında işlemin son durumunu göstermeli | M | G1, G2 |

### 3.5 Limit yönetimi

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | --- | --- |
| FR-15 | Kullanıcı, günlük karekod ödeme limitini uygulamanın ayarlar ekranından belirleyebilmeli | M | G9 |
| FR-16 | Uygulama, Risk ve Uyum'un belirlediği üst sınırın üzerinde bir limit girilmesine izin vermemeli | M | G9 |
| FR-17 | Limit değişikliği biyometrik doğrulama ya da uygulama şifresiyle onaylandıktan sonra anında geçerli olmalı | M | G9, K: limit |
| FR-18 | Limit belirlemeyen kullanıcılara varsayılan limit uygulanmalı | M | G9 |
| FR-19 | Risk ve Uyum ekibi, üst sınırı ve varsayılan limiti bir yönetim ekranından güncelleyebilmeli | S | G9 |
| FR-25 | Her limit değişikliği; eski limit, yeni limit, tarih-saat ve kullanıcı bilgisiyle kayıt altına alınmalı | M | G9, G16 |
| FR-26 | Limit değiştirildiğinde kullanıcıya anlık bildirim gönderilmeli | S | K: kabul edilen risk |

### 3.6 İşyeri ve risk

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | --- | --- |
| FR-20 | İşyeri, gün sonunda karekodla aldığı ödemelerin listesini görebilmeli | S | G12 |
| FR-21 | Sistem, tutarı 10.000 TL'nin üzerinde olan karekod ödemelerini, ödemeyi bekletmeden risk ekibinin inceleme listesine eklemeli | M | G11 |

### 3.7 Bu sürümde olmayacaklar (Won't)

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | --- | --- |
| FR-W1 | Statik karekod ile ödeme | W | K: dinamik karekod |
| FR-W2 | Online alışverişte karekodla ödeme | W | Künye: kapsam dışı |
| FR-W3 | Uygulama içinden otomatik iade | W | Künye: kapsam dışı |
| FR-W4 | Karekod ödemelerine özel kampanya ve para iadesi | W | Künye: kapsam dışı |

## 4. Fonksiyonel olmayan gereksinimler

| ID | Tür | Gereksinim | Kaynak |
| --- | --- | --- | --- |
| NFR-01 | Performans | Onaydan ödeme sonucunun gösterilmesine kadar geçen süre, işlemlerin %95'inde en fazla 3 saniye olmalı | G15 |
| NFR-02 | Kullanılabilirlik | Uygulamayı açmaktan ödeme onayına en fazla 2 dokunuş gerekmeli | G15 |
| NFR-03 | Erişilebilirlik | Karekod ödeme hizmeti yıllık en az %99,9 erişilebilir olmalı | G15 |
| NFR-04 | Güvenilirlik | Karekod işlemlerinin en az %98'i başarıyla tamamlanmalı | Künye: KPI |
| NFR-05 | Güvenlik | Müşteri ve işlem verileri iletim sırasında ve depolamada şifrelenmeli | G16 |
| NFR-06 | Uyum | Çözüm 6493 sayılı Kanun, TCMB düzenlemeleri ve KVKK'ya uygun olmalı | G16 |

## 5. Geçiş gereksinimleri

| ID | Gereksinim | Kaynak |
| --- | --- | --- |
| TR-01 | Canlıya geçişten önce çağrı merkezi ekibine eğitim verilmeli ve karekod sorunları için çözüm prosedürü hazırlanmalı | G13 |
| TR-02 | İşyerleri için kısa bir kullanım rehberi hazırlanıp lansmandan önce iletilmeli | G14 |
| TR-03 | Canlıya geçiş, Risk ve Uyum ile Bilgi Güvenliği ekiplerinin onayına bağlı olmalı | G16 |

## 6. Açık sorular

Açık sorular Proje Künyesi'nin 9. bölümünde takip ediliyor. Cevaplandığında ilgili gereksinimler (ödeme kaynağı: FR-09, FR-12; limit değerleri: FR-16, FR-18) güncellenecek.