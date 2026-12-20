# Gereksinim İzlenebilirlik Matrisi (RTM): Karekod ile Ödeme

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.1
**İlgili dokümanlar:** Proje Künyesi (01), BPMN to-be (03), Gap Analizi (04), BRD v1.1 (05), User Story'ler (06), Wireframe (07), UAT Senaryoları (09)

Bu matris her gereksinimi kaynağına (geriye) ve onu karşılayan süreç adımına, Jira kaydına, ekrana ve teste (ileriye) bağlar. Amaç, hiçbir gereksinimin story'siz ya da testsiz kalmadığını göstermek ve boşlukları erken bulmaktır.

**Kısaltmalar:** "—" bu sütunun o gereksinim için geçerli olmadığını, **Boşluk** ise karşılanması gerekirken karşılanmadığını gösterir. Boşluklar 5. bölümde takip edilir.
**Wireframe ekranları:** Figma dosyasındaki ekran numaraları ([Figma](https://www.figma.com/design/bZGnUikUwFe8GW9V7votIw), `images/07-wireframe-genel.png`).

## 1. İş ve paydaş gereksinimleri

| ID | Gereksinim (kısa) | Kaynak | Karşılayan FR / NFR | Nasıl ölçülecek |
| --- | --- | --- | --- | --- |
| BR-01 | Mobil işyeri ödeme hacmi 12 ayda +%20 | Künye: iş hedefi | SR-01, FR-01–FR-14 | Lansman sonrası aylık hacim raporu |
| BR-02 | Lansmandan 6 ay sonra aktif kullanıcı ≥%15 | Künye: KPI | SR-01, NFR-02 | Aylık aktif karekod kullanıcısı raporu |
| SR-01 | Bakiyeyle kartsız mağaza ödemesi | G1 | FR-01–FR-14, FR-22–FR-24, FR-27, FR-28 | UAT-01 |
| SR-02 | Kullanıcının kendi günlük limiti | G9 | FR-10, FR-11, FR-15–FR-18, FR-25, FR-26 | UAT-09, UAT-13–UAT-15 |
| SR-03 | İşyerinin ödemeleri anlık ve gün sonunda görmesi | G10, G12 | FR-14, FR-20 | UAT-01, UAT-17 |
| SR-04 | Risk ekibinin 10.000 TL üzeri ödemeleri incelemesi | G11 | FR-19, FR-21 | UAT-16, UAT-18 |
| SR-05 | Çağrı merkezinin sorunları çözmesi | G13 | FR-22, TR-01 | UAT-12, QR-23 |

## 2. Fonksiyonel gereksinimler

| ID | Gereksinim (kısa) | Öncelik | Kaynak | BPMN to-be adımı | Jira | Wireframe | UAT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FR-01 | Ana ekranda "Karekodla öde" kısayolu | M | G3 | Kısayolu aç, karekodu okut | QR-6 | 01 | UAT-01 |
| FR-02 | Dinamik karekodu okuma ve çözümleme | M | G4 | Kısayolu aç, karekodu okut · İşyeri ve tutarı getir | QR-7 | 02 | UAT-01 |
| FR-03 | Okunamazsa işlem kodunu elle girme | S | G5 | Okundu mu? → İşlem kodunu elle gir | QR-8 | 02, 03 | UAT-02 |
| FR-04 | Statik karekodu reddetme | M | K: dinamik karekod | İşyeri ve tutarı getir (kontrol ayrı gösterilmedi) | QR-7 | 06c | UAT-03 |
| FR-05 | Ödenmiş karekodla ikinci ödemeyi engelleme | M | G4 | İşyeri ve tutarı getir (kontrol ayrı gösterilmedi) | QR-7, QR-16 | 06d | UAT-04 |
| FR-27 | Başarısız okuma denemelerini kaydetme | S | G5 | — (arka plan kaydı) | QR-9 | — | UAT-05 |
| FR-06 | Onay ekranında işyeri adı ve tutar | M | G6 | Bilgileri kontrol et, biyometrik onayla | QR-10 | 04 | UAT-01 |
| FR-07 | Biyometrik ya da şifreyle onay | M | G6 | Bilgileri kontrol et, biyometrik onayla | QR-10 | 04 | UAT-01 |
| FR-08 | 60 sn'de onay yoksa iptal | M | G7 | Zamanlayıcı: 60 sn → iptal | QR-11 | 04, 06b | UAT-07 |
| FR-28 | Onay ekranında vazgeçme | M | G6 | Onayladı mı? → Hayır → Vazgeçildi | QR-10 | 04 | UAT-06 |
| FR-09 | Yetersiz bakiyede reddetme | M | G8 | Bakiye yeterli mi? → Yetersiz bakiye | QR-12 | 06a | UAT-08 |
| FR-10 | Günlük limit aşımında reddetme, kalan limiti gösterme | M | G9 | Günlük limit aşılıyor mu? → Limit aşıldı | QR-13 | 06 | UAT-09 |
| FR-11 | Limitin her gün 00:00'da sıfırlanması | M | G9 | — (zamanlanmış iş) | QR-13 | — | UAT-10 |
| FR-12 | Bakiyeden düşme ve ödemeyi kaydetme | M | G1, G2 | Bakiyeden düş, ödemeyi kaydet | QR-14 | 05 | UAT-01 |
| FR-13 | Müşteriye anlık bildirim | M | G10 | Müşteriye ve işyerine bildir | QR-14 | — (push bildirimi) | UAT-01 |
| FR-14 | Onayın POS ekranında görünmesi | M | G10, G14 | Müşteriye ve işyerine bildir → Onayı gör, fiş ver | QR-15 | — (POS ekranı) | UAT-01 |
| FR-22 | İşlem geçmişinde karekod ödemeleri | M | G1, G13 | — | QR-17 | 01, 08 | UAT-12 |
| FR-23 | Başarı ekranı | M | G6, G14 | — | QR-14 | 05 | UAT-01 |
| FR-24 | Ödemenin bütünlüğü, bağlantı kopması | M | G1, G2 | — | QR-16 | 04a | UAT-11 |
| FR-15 | Kullanıcının günlük limiti belirlemesi | M | G9 | — (ayrı süreç, bkz. B5) | QR-18 | 07 | UAT-13 |
| FR-16 | Üst sınırın üzerinde limit girilememesi | M | G9 | — (ayrı süreç) | QR-18 | 07 | UAT-13 |
| FR-17 | Limit değişikliğinin doğrulamayla anında geçerli olması | M | G9, K: limit | — (ayrı süreç) | QR-18 | 07 | UAT-13 |
| FR-18 | Varsayılan limit | M | G9 | — | QR-18 | — | UAT-14 |
| FR-19 | Risk ekibinin üst sınırı ve varsayılanı güncellemesi | S | G9 | — | QR-20 | — (yönetim paneli, kapsamda çizilmedi) | UAT-16 |
| FR-25 | Limit değişikliğinin kayıt altına alınması | M | G9, G16 | — | QR-19 | — | UAT-15 |
| FR-26 | Limit değişikliğinde anlık bildirim | S | K: kabul edilen risk | — | QR-19 | 07 (bilgi notu) | UAT-15 |
| FR-20 | İşyeri gün sonu listesi | S | G12 | — | QR-21 | — (işyeri paneli, kapsamda çizilmedi) | UAT-17 |
| FR-21 | 10.000 TL üzeri ödemelerin risk listesine eklenmesi | M | G11 | Not: Bakiyeden düş, ödemeyi kaydet | QR-22 | — | UAT-18 |
| FR-W1–W4 | Bu sürümde olmayacaklar | W | Künye, kararlar | — | — | 06c (statik karekod uyarısı) | — |

## 3. Fonksiyonel olmayan gereksinimler

Bu gereksinimler tek bir story'de değil, bütün ödeme story'lerinin **Bitti tanımında (DoD)** takip edilir.

| ID | Gereksinim (kısa) | Kaynak | Jira | Doğrulama yöntemi | UAT |
| --- | --- | --- | --- | --- | --- |
| NFR-01 | Sonuç işlemlerin %95'inde ≤3 sn | G15 | DoD (QR-6–QR-22) | Yük ve performans testi | UAT-01 (süre ölçümü) |
| NFR-02 | Açılıştan onaya en fazla 2 dokunuş | G15 | DoD, QR-6 | Wireframe akışı (01 → 04) ve kullanılabilirlik testi | UAT-01 |
| NFR-03 | Yıllık en az %99,9 erişilebilirlik | G15 | — | Canlıda izleme (aylık rapor) | — |
| NFR-04 | İşlemlerin en az %98'i başarılı | Künye: KPI | — | Canlıda izleme (aylık rapor) | — |
| NFR-05 | Verilerin iletimde ve depolamada şifrelenmesi | G16 | DoD | Bilgi Güvenliği sızma testi | — |
| NFR-06 | 6493, TCMB ve KVKK'ya uyum | G16 | DoD, QR-25 | Risk ve Uyum onayı | — |

## 4. Geçiş gereksinimleri

| ID | Gereksinim (kısa) | Kaynak | Jira | Nasıl doğrulanacak |
| --- | --- | --- | --- | --- |
| TR-01 | Çağrı merkezi eğitimi ve çözüm prosedürü | G13 | QR-23 | Eğitim katılım listesi, prosedür dokümanı |
| TR-02 | İşyeri kullanım rehberi | G14 | QR-24 | Rehberin işyerlerine gönderim kaydı |
| TR-03 | Risk ve Uyum ile Bilgi Güvenliği'nin canlıya geçiş onayı | G16 | QR-25 | Yazılı onay |

## 5. Kapsama özeti ve bulunan boşluklar

**Kapsama:** 28 fonksiyonel gereksinimin tamamı en az bir Jira story'sine ve bir UAT senaryosuna bağlı. Story'si olmayan gereksinim yok; hiçbir gereksinime bağlanmayan story de yok.

| No | Boşluk | Etkilenen | Yapılacak | Durum |
| --- | --- | --- | --- | --- |
| B1 | BPMN to-be notunda "10.000 TL **ve üzeri**" yazıyor; FR-21 "10.000 TL'nin **üzerinde**" diyor. Tam 10.000 TL'lik ödeme iki dokümanda farklı davranıyor | FR-21, BPMN to-be | BPMN notunu "10.000 TL üzeri" olarak düzelt, PNG'yi yeniden dışa aktar | Kapandı (BPMN to-be güncellendi) |
| B2 | Onay ekranındaki "Vazgeç" yolu BPMN to-be'de modellenmemiş | FR-28, BPMN to-be | Onay görevinden "Vazgeçildi" bitiş olayına giden bir yol ekle | Kapandı ("Onayladı mı?" kapısı eklendi) |
| B3 | Bağlantı koptuktan sonra işlemin son durumunu gösteren ekran wireframe'de yok | FR-24 | "İşlem durumu kontrol ediliyor / sonucu" ekranını wireframe'e ekle | Kapandı (ekran 04a) |
| B4 | Tam işlem geçmişi ekranı çizilmedi; ana ekranda yalnızca son işlemler var. Durum (başarılı, reddedildi, zaman aşımı) gösterimi görülemiyor | FR-22 | İşlem geçmişi ekranını wireframe'e ekle | Kapandı (ekran 08) |
| B5 | Limit yönetimi ödeme sürecinin parçası değil, ayrı bir süreç; BPMN'de modellenmedi | FR-15–FR-17 | Bilinçli kapsam kararı: ödeme akışı modellendi, limit ayarı için wireframe (07) ve story (QR-18) yeterli kabul edildi | Kabul edildi |
| B6 | Wireframe 07'deki "En fazla 20.000,00 TL" örnek bir değer; üst sınır henüz belirlenmedi | FR-16, FR-18 | Künyedeki açık soru cevaplanınca wireframe ve BRD güncellenecek | Açık soruya bağlı |

## Sürüm geçmişi

| Sürüm | Değişiklik |
| --- | --- |
| 1.0 | İlk matris; 6 boşluk bulundu |
| 1.1 | B1–B4 kapatıldı: BPMN to-be düzeltildi, wireframe'e 04a ve 08 ekranları eklendi |
