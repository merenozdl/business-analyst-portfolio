# Kullanıcı Kabul Testi (UAT) Senaryoları: Karekod ile Ödeme

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0
**İlgili dokümanlar:** BRD v1.1 (05), User Story'ler (06), Wireframe (07), RTM (08)

UAT, geliştirilen çözümün **iş ihtiyacını karşılayıp karşılamadığını** iş birimi kullanıcılarının gözünden doğrular. Teknik testlerden (birim, entegrasyon, performans) sonra yapılır ve canlıya geçiş kararının dayanağıdır. Senaryo numaraları RTM'deki (08) UAT sütunuyla aynıdır.

## 1. Kapsam ve yaklaşım

- **Kapsamda:** BRD'deki bütün Must ve Should fonksiyonel gereksinimler (FR-01–FR-28).
- **Kapsam dışında:** Won't gereksinimler (FR-W1–W4). NFR-03 ve NFR-04 canlıda izlenir; NFR-05 Bilgi Güvenliği'nin sızma testiyle, NFR-06 Risk ve Uyum onayıyla doğrulanır (bkz. RTM 3. bölüm).
- **Ortam:** UAT ortamı, test POS cihazı, iOS ve Android test telefonları (biyometrik özelliği açık).
- **Katılımcılar:** Ürün yöneticisi (senaryo onayı), çağrı merkezi temsilcisi ve pilot işyeri kasiyeri (kullanıcı rolü), Risk ve Uyum temsilcisi (UAT-16, UAT-18), iş analisti (koordinasyon ve kusur takibi).

## 2. Giriş ve çıkış kriterleri

**UAT'ye başlamak için:**
- QR-6–QR-22 story'leri geliştirme ve sistem testini tamamlamış olmalı
- Açık **Kritik** ya da **Yüksek** öncelikli kusur bulunmamalı
- Test verisi (3. bölüm) UAT ortamına yüklenmiş olmalı

**UAT'yi bitirmek için:**
- Must gereksinimlere bağlı bütün senaryolar **Geçti** olmalı
- Should senaryolarında kalan kusurlar için ürün yöneticisinin yazılı kabulü olmalı
- Açık Kritik ya da Yüksek kusur kalmamalı
- Ürün yöneticisi, Risk ve Uyum ile Bilgi Güvenliği UAT kapanış raporunu onaylamalı (TR-03)

**Kusur öncelikleri:** **Kritik:** para kaybı, çift ödeme ya da güvenlik açığı · **Yüksek:** ödeme akışı tamamlanamıyor · **Orta:** akış tamamlanıyor ama yanlış ya da eksik bilgi gösteriliyor · **Düşük:** metin ve görünüm sorunları.

## 3. Test verisi

Üst sınır ve varsayılan limitin kesin değerleri Proje Künyesi'ndeki açık soruya bağlıdır. UAT ortamında **üst sınır 20.000 TL**, **varsayılan limit 2.000 TL** olarak yapılandırılır.

| Kullanıcı | Bakiye | Günlük limit | Bugünkü karekod harcaması | Kullanıldığı senaryolar |
| --- | --- | --- | --- | --- |
| Kullanıcı A | 1.250,00 TL | 1.000,00 TL | 85,40 TL | UAT-01–07, UAT-11, UAT-12 |
| Kullanıcı B | 100,00 TL | 1.000,00 TL | 0,00 TL | UAT-08 |
| Kullanıcı C | 5.000,00 TL | 1.000,00 TL | 800,00 TL | UAT-09, UAT-10 |
| Kullanıcı D | 25.000,00 TL | 20.000,00 TL | 0,00 TL | UAT-18 |
| Kullanıcı E | 500,00 TL | Belirlemedi | 0,00 TL | UAT-13–UAT-15 (yeni kullanıcı) |

**Test işyeri:** Kafe Ada (test POS cihazı) · **Risk kullanıcısı:** Risk ve Uyum test hesabı

## 4. Senaryolar

### UAT-01 Karekodla başarılı ödeme (mutlu yol)
**Gereksinimler:** FR-01, FR-02, FR-06, FR-07, FR-12, FR-13, FR-14, FR-23, NFR-01, NFR-02 · **Jira:** QR-6, QR-7, QR-10, QR-14, QR-15 · **Ekranlar:** 01, 02, 04, 05
**Ön koşul:** Kullanıcı A uygulamaya giriş yapmış. Kasiyer test POS'ta 250,00 TL tutar girip dinamik karekodu göstermiş.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Ana ekranda "Karekodla öde"ye dokun | Kamera tek dokunuşla açılır |
| 2 | Karekodu kameraya göster | Karekod otomatik okunur, onay ekranı açılır |
| 3 | Onay ekranını incele | İşyeri "Kafe Ada", tutar 250,00 TL, bakiye 1.250,00 TL, kalan limit 914,60 TL gösterilir; geri sayım 60 sn'den başlar |
| 4 | Parmak iziyle onayla | Sonuç en fazla 3 sn içinde gelir; başarı ekranında işyeri, tutar ve işlem kodu görünür; yeni bakiye 1.000,00 TL |
| 5 | Bildirimleri kontrol et | Müşteriye anlık ödeme bildirimi gelir |
| 6 | Test POS ekranını kontrol et | Ödeme onayı POS'ta görünür, kasiyer fiş verebilir |

**Ek kontrol:** Uygulamayı açmaktan onaya kadar en fazla 2 dokunuş sayılır (adım 1 ve 4).

### UAT-02 İşlem kodunu elle girme
**Gereksinimler:** FR-03 · **Jira:** QR-8 · **Ekranlar:** 02, 03
**Ön koşul:** Kullanıcı A. Karekod okunamıyor (ekran yansıması ya da bozuk baskı).

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Kamera ekranında "Kodu elle gir"e dokun | Elle kod giriş ekranı açılır |
| 2 | Hatalı bir kod gir ve "Devam"a dokun | "İşlem kodu bulunamadı" uyarısı görünür, ödeme başlamaz |
| 3 | POS ekranındaki doğru 8 haneli kodu gir | Onay ekranı doğru işyeri ve tutarla açılır |

### UAT-03 Statik karekodun reddedilmesi
**Gereksinimler:** FR-04, FR-W1 · **Jira:** QR-7 · **Ekran:** 06c
**Ön koşul:** Kullanıcı A. Tutarsız (statik) bir karekod hazır.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Statik karekodu okut | "Bu karekod türü desteklenmiyor" ekranı açılır |
| 2 | Bakiyeyi kontrol et | Bakiye değişmemiştir, ödeme başlamamıştır |

### UAT-04 Ödenmiş karekodla ikinci ödeme
**Gereksinimler:** FR-05 · **Jira:** QR-7, QR-16 · **Ekran:** 06d
**Ön koşul:** UAT-01'de ödenen karekod hâlâ POS ekranında.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Aynı karekodu tekrar okut | "Bu karekodla ödeme zaten yapıldı" ekranı açılır |
| 2 | Bakiyeyi kontrol et | İkinci kez para düşülmemiştir |

### UAT-05 Başarısız okuma denemelerinin kaydı
**Gereksinimler:** FR-27 · **Jira:** QR-9 · **Ekran:** 02
**Ön koşul:** Kullanıcı A. Analitik raporuna erişim var.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Kamerayı aç, karekod okutmadan "Kapat"a dokun | Deneme başarısız okuma olarak kaydedilir |
| 2 | Kamerayı aç, "Kodu elle gir"e geç | Deneme başarısız okuma olarak kaydedilir |
| 3 | Okuma hatası raporunu aç | İki deneme raporda görünür, okuma hatası oranı hesaplanır |

### UAT-06 Onay ekranında vazgeçme
**Gereksinimler:** FR-28 · **Jira:** QR-10 · **Ekran:** 04
**Ön koşul:** Kullanıcı A onay ekranında.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | "Vazgeç"e dokun | Onay ekranı kapanır, ödeme yapılmaz |
| 2 | Bakiyeyi ve POS'u kontrol et | Bakiye değişmemiştir; POS'ta ödeme onayı görünmez |

### UAT-07 Onay zaman aşımı
**Gereksinimler:** FR-08 · **Jira:** QR-11 · **Ekranlar:** 04, 06b
**Ön koşul:** Kullanıcı A onay ekranında.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | 60 sn boyunca hiçbir şeye dokunma | Geri sayım sıfırlanınca "İşlem zaman aşımına uğradı" ekranı açılır |
| 2 | Bakiyeyi ve işlem geçmişini kontrol et | Bakiye değişmemiştir; işlem geçmişinde "Zaman aşımı" durumuyla görünür |
| 3 | 59. saniyede onay ver (ayrı deneme) | Ödeme başarıyla tamamlanır (sınır değer) |

### UAT-08 Yetersiz bakiye
**Gereksinimler:** FR-09 · **Jira:** QR-12 · **Ekran:** 06a
**Ön koşul:** Kullanıcı B (bakiye 100,00 TL). Kasiyer 150,00 TL tutar girmiş.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Karekodu okut ve onayla | "Bakiyeniz yetersiz" ekranı bakiyeyi ve tutarı gösterir |
| 2 | Bakiyeyi kontrol et | Bakiye 100,00 TL olarak kalmıştır |
| 3 | 100,00 TL'lik ödeme yap (ayrı deneme) | Ödeme başarılı olur, bakiye 0,00 TL olur (sınır değer) |

### UAT-09 Günlük limit aşımı
**Gereksinimler:** FR-10 · **Jira:** QR-13 · **Ekran:** 06
**Ön koşul:** Kullanıcı C (limit 1.000 TL, bugün 800 TL harcamış, kalan 200 TL).

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | 300,00 TL'lik ödemeyi onayla | "Günlük limitiniz aşılıyor" ekranı kalan limiti 200,00 TL olarak gösterir; ödeme yapılmaz |
| 2 | "Limit ayarlarına git"e dokun | Limit ayarları ekranı açılır |
| 3 | 200,00 TL'lik ödeme yap (ayrı deneme) | Ödeme başarılı olur, kalan limit 0,00 TL olur (sınır değer) |

### UAT-10 Günlük limitin sıfırlanması
**Gereksinimler:** FR-11 · **Jira:** QR-13 · **Ekran:** —
**Ön koşul:** Kullanıcı C'nin kalan limiti 0,00 TL. UAT ortamının saati 23:58'e ayarlanmış (Türkiye saati).

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | 23:59'da 50,00 TL'lik ödeme dene | Limit aşıldı uyarısı alınır |
| 2 | 00:01'de aynı ödemeyi dene | Ödeme başarılı olur; kalan limit 950,00 TL gösterilir |

### UAT-11 Bağlantı kopmasında ödemenin bütünlüğü
**Gereksinimler:** FR-24 · **Jira:** QR-16 · **Ekran:** 04a
**Ön koşul:** Kullanıcı A onay ekranında. Test ekibi telefonun ağ bağlantısını kesebiliyor.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Onay verdikten hemen sonra bağlantıyı kes | "Ödemenin sonucu kontrol ediliyor" ekranı açılır |
| 2 | Bağlantıyı geri aç | İşlemin son durumu (başarılı ya da başarısız) gösterilir |
| 3 | Bakiyeyi, işlem geçmişini ve POS'u karşılaştır | Para ya hem bakiyeden düşülüp işyerine iletilmiştir ya da hiç düşülmemiştir; çift düşüm yoktur |
| 4 | İşyerine iletim hatası simüle et (test ekibi) | Düşülen tutar otomatik olarak bakiyeye geri yüklenir |

### UAT-12 İşlem geçmişi
**Gereksinimler:** FR-22, SR-05 · **Jira:** QR-17 · **Ekranlar:** 01, 08
**Ön koşul:** Kullanıcı A, UAT-01, UAT-06 ve UAT-07'yi tamamlamış.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | İşlem geçmişini aç | Karekod ödemeleri "Karekod" etiketiyle görünür |
| 2 | "Karekod" filtresini seç | Yalnızca karekod ödemeleri listelenir |
| 3 | Kayıtları incele | Her kayıtta işyeri, tutar, tarih-saat ve durum (başarılı, reddedildi, zaman aşımı) vardır |
| 4 | Çağrı merkezi ekranından aynı kullanıcıyı sorgula | Temsilci aynı kayıtları görür |

### UAT-13 Günlük limiti belirleme
**Gereksinimler:** FR-15, FR-16, FR-17 · **Jira:** QR-18 · **Ekran:** 07
**Ön koşul:** Kullanıcı E. Üst sınır 20.000 TL.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Limit ayarlarında 20.000,01 TL gir | Kaydetmeye izin verilmez, üst sınır uyarısı görünür (sınır değer) |
| 2 | 20.000,00 TL gir ve "Kaydet"e dokun | Biyometrik doğrulama ya da şifre istenir |
| 3 | Doğrulamayı tamamla | Yeni limit anında geçerli olur |
| 4 | Doğrulamayı iptal et (ayrı deneme) | Limit değişmez |

### UAT-14 Varsayılan limit
**Gereksinimler:** FR-18 · **Jira:** QR-18 · **Ekran:** —
**Ön koşul:** Limit belirlememiş yeni bir kullanıcı.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Limit ayarlarını aç | Mevcut limit 2.000,00 TL (varsayılan) olarak görünür |
| 2 | 2.000,01 TL'lik ödeme dene | Limit aşıldı uyarısı alınır |

### UAT-15 Limit değişikliğinin kaydı ve bildirimi
**Gereksinimler:** FR-25, FR-26 · **Jira:** QR-19 · **Ekran:** 07
**Ön koşul:** UAT-13 tamamlanmış.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Bildirimleri kontrol et | Limit değişikliği için anlık bildirim gelmiştir |
| 2 | Denetim kaydını sorgula (Risk test hesabı) | Eski limit, yeni limit, tarih-saat ve kullanıcı bilgisi kayıtlıdır |

### UAT-16 Üst sınır ve varsayılan limitin yönetimi
**Gereksinimler:** FR-19 · **Jira:** QR-20 · **Ekran:** — (yönetim paneli)
**Ön koşul:** Risk ve Uyum test hesabıyla yönetim paneline giriş yapılmış.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Üst sınırı 15.000 TL'ye düşür | Değişiklik kaydedilir |
| 2 | Kullanıcı uygulamasında 16.000 TL limit girmeyi dene | Kaydetmeye izin verilmez |
| 3 | Varsayılan limiti değiştir | Limit belirlememiş kullanıcılarda yeni değer görünür |

**Not:** Üst sınır düşürüldüğünde, mevcut limiti yeni sınırın üzerinde olan kullanıcılara ne olacağı Proje Künyesi'nde açık soru. Cevaplanınca bu senaryoya adım eklenecek.

### UAT-17 İşyeri gün sonu listesi
**Gereksinimler:** FR-20 · **Jira:** QR-21 · **Ekran:** — (işyeri paneli)
**Ön koşul:** Kafe Ada gün içinde UAT-01 dahil birden fazla karekod ödemesi almış.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | İşyeri panelinde gün sonu listesini aç | Günün bütün karekod ödemeleri listelenir |
| 2 | Toplamı POS kayıtlarıyla karşılaştır | Toplamlar eşittir |

### UAT-18 10.000 TL üzeri ödemelerin risk listesine düşmesi
**Gereksinimler:** FR-21, SR-04 · **Jira:** QR-22 · **Ekran:** —
**Ön koşul:** Kullanıcı D. Risk ve Uyum test hesabı açık.

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | 10.000,00 TL'lik ödeme yap | Ödeme beklemeden tamamlanır; risk inceleme listesine **düşmez** (sınır değer) |
| 2 | 10.000,01 TL'lik ödeme yap | Ödeme beklemeden tamamlanır; risk inceleme listesine **düşer** |
| 3 | Risk ve Uyum inceleme listesini aç | Yalnızca 2. adımdaki ödeme listededir |

## 5. Sonuç takibi

| Senaryo | Öncelik | Sonuç | Kusur | Not |
| --- | --- | --- | --- | --- |
| UAT-01 | Must | Çalıştırılmadı | | |
| UAT-02 | Should | Çalıştırılmadı | | |
| UAT-03 | Must | Çalıştırılmadı | | |
| UAT-04 | Must | Çalıştırılmadı | | |
| UAT-05 | Should | Çalıştırılmadı | | |
| UAT-06 | Must | Çalıştırılmadı | | |
| UAT-07 | Must | Çalıştırılmadı | | |
| UAT-08 | Must | Çalıştırılmadı | | |
| UAT-09 | Must | Çalıştırılmadı | | |
| UAT-10 | Must | Çalıştırılmadı | | |
| UAT-11 | Must | Çalıştırılmadı | | |
| UAT-12 | Must | Çalıştırılmadı | | |
| UAT-13 | Must | Çalıştırılmadı | | |
| UAT-14 | Must | Çalıştırılmadı | | |
| UAT-15 | Must | Çalıştırılmadı | | |
| UAT-16 | Should | Çalıştırılmadı | | |
| UAT-17 | Should | Çalıştırılmadı | | |
| UAT-18 | Must | Çalıştırılmadı | | |

Sonuç değerleri: **Geçti**, **Kaldı**, **Engellendi** (ön koşul sağlanamadı), **Çalıştırılmadı**.
