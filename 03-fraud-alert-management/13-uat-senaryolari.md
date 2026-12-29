# Kullanıcı Kabul Testi (UAT) Senaryoları: Şüpheli İşlem Alarmlarının Yönetimi

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0  
**İlgili dokümanlar:** Karar tabloları (04), BRD (09), User Story'ler (10), Wireframe'ler (11), RTM (12)

UAT, çözümün iş ihtiyacını karşılayıp karşılamadığını onu kullanacak kişilerin gözünden doğrular. Senaryo numaraları RTM'deki UAT sütunuyla aynıdır.

## 1. Kapsam ve yaklaşım

- **Kapsamda:** BRD'deki bütün Must ve Should fonksiyonel gereksinimler (FR-01 – FR-31).
- **Kapsam dışında:** Won't gereksinimler (FR-W1 – W4) ve performans, güvenlik testleri (RTM, 3. bölüm).
- **Ortam:** UAT ortamı; risk puanı test için elle atanabilir, saat ileri alınabilir.
- **Katılımcılar:** İki fraud analisti, bir kıdemli analist, bir vardiya sorumlusu, Uyum temsilcisi, Çağrı Merkezi temsilcisi; koordinasyon iş analistinde.

## 2. Giriş ve çıkış kriterleri

**Başlamak için:** sistem testi tamamlanmış, açık kritik ya da yüksek öncelikli kusur yok, test verisi yüklenmiş, müşteri mesajları Uyum tarafından onaylanmış olmalıdır.

**Bitirmek için:** Must gereksinimlere bağlı bütün senaryolar geçmiş, kalan Should kusurları Risk Müdürü tarafından yazılı kabul edilmiş, kapanış raporunu Risk Müdürü ve Uyum onaylamış olmalıdır.

**Kusur öncelikleri:** **Kritik:** şüpheli işlem bekletilmeden geçiyor ya da bildirim bilgisi yetkisiz kişiye görünüyor · **Yüksek:** vaka sonuçlandırılamıyor · **Orta:** akış tamamlanıyor, bilgi yanlış ya da eksik · **Düşük:** metin ve görünüm.

## 3. Test verisi

Kırmızı sınırı **0,95**, alarm sınırı **0,80** olarak sabitlenir (UAT-09 dışında).

| İşlem | Müşteri | Tür | Puan | Tutar | Cihaz | Beklenen seviye |
| --- | --- | --- | ---: | ---: | --- | --- |
| T-1 | Ayşe K. | Transfer | 0,97 | 850.000,00 | Eski | Kırmızı |
| T-2 | Burak D. | Transfer | 0,88 | 320.000,00 | Eski | Turuncu |
| T-3 | Burak D. | Nakit çıkış | 0,85 | 200.000,00 | Eski | Turuncu (sınır değer) |
| T-4 | Ceren A. | Transfer | 0,85 | 199.999,99 | Eski | Sarı (sınır değer) |
| T-5 | Deniz Y. | Transfer | 0,90 | 410.000,00 | 23 saat önce eklendi | Turuncu, doğrulama istenmez |
| T-6 | Deniz Y. | Transfer | 0,90 | 410.000,00 | 25 saat önce eklendi | Turuncu |
| T-7 | Emre S. | Nakit çıkış | 0,40 | 900.000,00 | Eski | Yeşil |
| T-8 | Ayşe K. | Nakit çıkış | 0,95 | 15.000,00 | Eski | Kırmızı (sınır değer) |

## 4. Senaryolar

### UAT-01 Kırmızı işlem: alarmdan Uyum'a uçtan uca
**Gereksinimler:** FR-01, FR-03, FR-06, FR-14, FR-15, FR-21 · **Story:** AY-6, AY-7, AY-9, AY-14, AY-15, AY-19 · **Ekranlar:** 01, 02, 03, M2

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Ayşe K. T-1 işlemini başlatır | İşlem tamamlanmaz; tutar bloke edilir, "İşleminiz güvenlik kontrolünde" mesajı görünür |
| 2 | Analist "Sıradaki vakayı al" düğmesine basar | Vaka açılır; işlem, müşteri, cihaz, alıcı ve son 30 gün tek ekrandadır |
| 3 | Analist müşteriyi arar, müşteri işlemi yapmadığını söyler | Görüşme sonucu kaydedilir |
| 4 | Analist D1 kodunu seçer, kanıtı ekler, vakayı sonuçlandırır | İşlem iptal edilir, bloke kalkar, hesap kısıtlanır |
| 5 | Uyum vaka listesini açar | Vaka kanıtıyla ve "10 iş günü" sayacıyla listededir |

### UAT-02 Turuncu işlemi müşterinin onaylaması
**Gereksinimler:** FR-06, FR-07 · **Story:** AY-9, AY-10 · **Ekranlar:** M1

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Burak D. T-2 işlemini başlatır | İşlem bekletilir, uygulamaya doğrulama isteği gelir |
| 2 | "Evet, ben yaptım" der ve biyometrik doğrulamayı geçer | İşlem tamamlanır, vaka "Kapandı: temiz" olur, analist kuyruğuna düşmez |

### UAT-03 Turuncu işlemi müşterinin reddetmesi
**Gereksinimler:** FR-08, FR-21 · **Story:** AY-10, AY-19 · **Ekranlar:** M1, M4

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | T-2 için gelen istekte "Hayır, ben yapmadım" seçilir | İşlem beklemede kalır, vaka 30 dk SLA ile sıraya girer |
| 2 | Analist müşteriyi arayıp D1 koduyla sonuçlandırır | İşlem iptal edilir, müşteriye onaylı "tamamlanmadı" mesajı gider |

### UAT-04 Turuncu işleme yanıt verilmemesi
**Gereksinimler:** FR-08 · **Story:** AY-10 · **Ekranlar:** M1

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | T-2 başlatılır, istek yanıtlanmaz, saat 9 dk 59 sn ileri alınır | Vaka hâlâ "Müşteri yanıtı bekleniyor" durumundadır |
| 2 | Saat 10. dakikaya alınır | Vaka "Sırada" durumuna geçer, müşterinin ekranındaki istek kalkar |

### UAT-05 Yeni cihazda doğrulama istenmemesi
**Gereksinimler:** FR-09 · **Story:** AY-11 · **Ekranlar:** 02

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | T-5 başlatılır (cihaz 23 saat önce eklendi) | Müşteriye istek gitmez, vaka doğrudan sıraya girer, "Yeni cihaz" işareti görünür |
| 2 | T-6 başlatılır (cihaz 25 saat önce eklendi) | Müşteriye doğrulama isteği gider |

### UAT-06 Sarı bildirim ve itiraz
**Gereksinimler:** FR-10 · **Story:** AY-12 · **Ekranlar:** M3

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Ceren A. T-4 işlemini başlatır | İşlem tamamlanır, "Ben yapmadım" düğmeli bildirim gelir |
| 2 | "Ben yapmadım" düğmesine basar | Hesap geçici olarak kısıtlanır, sarı itirazı olarak vaka açılır |
| 3 | Analist vakayı D1 koduyla sonuçlandırır | "İşlem tamamlandığı için iptal edilemedi" bilgisi görünür, hesap kısıtlı kalır |

### UAT-07 Yeşil işlem
**Gereksinimler:** FR-03 · **Story:** AY-7

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Emre S. T-7 işlemini başlatır (tutar yüksek, puan düşük) | İşlem beklemeden tamamlanır; bildirim gitmez, vaka açılmaz |

### UAT-08 Seviye sınır değerleri
**Gereksinimler:** FR-03 · **Story:** AY-7

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | T-3 başlatılır (tutar tam 200.000,00) | Seviye turuncu |
| 2 | T-4 başlatılır (tutar 199.999,99) | Seviye sarı |
| 3 | T-8 başlatılır (puan tam 0,95) | Seviye kırmızı |

### UAT-09 Sınırların saat başı güncellenmesi
**Gereksinimler:** FR-02 · **Story:** AY-7 · **Ekranlar:** 06

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Son 24 saate puanı bilinen 400 işlem yüklenir, saat başı beklenir | Kırmızı sınırı 100., alarm sınırı 300. en yüksek puana eşittir |
| 2 | Puanı yüksek 200 işlem daha yüklenir, sonraki saat başı beklenir | İki sınır da yükselir |

### UAT-10 Modelin yanıt vermemesi
**Gereksinimler:** FR-05, NFR-01 · **Story:** AY-6

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Model servisi durdurulur, eski kurala takılan bir işlem başlatılır | İşlem 500 ms sonunda turuncu sayılır ve bekletilir |
| 2 | Kurala takılmayan bir işlem başlatılır | İşlem tamamlanır, "modelsiz geçti" işareti alır |

### UAT-11 Birleştirme ve sıralama
**Gereksinimler:** FR-12, FR-13, FR-14 · **Story:** AY-13, AY-14 · **Ekranlar:** 01, 02

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | T-1 ve 40 dakika sonra T-8 başlatılır (aynı müşteri) | Tek vaka açılır, iki işlem de vakada görünür |
| 2 | Önce turuncu, sonra kırmızı bir vaka oluşturulur | Kırmızı vaka listenin başındadır |
| 3 | Analist listedeki ikinci vakaya tıklar | Vaka açılmaz |
| 4 | İki analist aynı anda "Sıradaki vakayı al" düğmesine basar | Farklı iki vaka alırlar |

### UAT-12 SLA uyarısı ve aşımı
**Gereksinimler:** FR-16, FR-17 · **Story:** AY-16 · **Ekranlar:** 01, 04

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Kırmızı vaka açılır, saat 12 dakika ileri alınır | Vaka uyarı rengiyle gösterilir |
| 2 | Saat 15. dakikaya alınır | Vardiya sorumlusuna bildirim gelir |
| 3 | Vardiya sorumlusu vakayı bir analiste atar | Vaka analistin ekranında açılır, atama kayda geçer |

### UAT-13 Ulaşılamayan müşteri ve 2 saat üst sınırı
**Gereksinimler:** FR-18, FR-31 · **Story:** AY-17, AY-31 · **Ekranlar:** 03, 04

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Analist T-1 vakasında "Müşteriye ulaşılamadı, yeniden ara" seçer | Vaka "Müşteri yeniden aranacak" durumuna geçer, analist yeni vaka alabilir |
| 2 | Saat 30 dakika ileri alınır | Vaka aynı analistin önüne gelir |
| 3 | Karar verilmeden bekletme süresi 2 saate getirilir | Vaka vardiya sorumlusuna geçer; işlem tamamlanmaz, iptal edilmez |

### UAT-14 Vakayı temiz kapatma
**Gereksinimler:** FR-19, FR-20 · **Story:** AY-18 · **Ekranlar:** 03

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Analist karar kodu seçmeden vakayı kapatmayı dener | Vaka kapanmaz, eksik alan gösterilir |
| 2 | T1 kodunu seçip not yazar ve kapatır | Bekleme kalkar, işlem tamamlanır |
| 3 | Sarı itirazıyla açılmış bir vaka T1 ile kapatılır | Hesaptaki geçici kısıtlama kalkar |

### UAT-15 Kandırılmış müşteri ve kıdemli görüşü
**Gereksinimler:** FR-22 · **Story:** AY-20 · **Ekranlar:** 03

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Müşteri işlemi doğrular ama "Bankadan aradılar, güvenli hesaba aktarıyorum" der; analist yönlendirme işaretini seçer | "Temiz" kapatma kilitlenir, kıdemli görüşü istenir |
| 2 | Kıdemli analist görüşünü yazar | Vaka analiste döner, görüş geçmişte görünür |
| 3 | Analist D2 koduyla sonuçlandırır | İşlem iptal edilir, vaka Uyum'a iletilir |

### UAT-16 Bildirim gizliliği
**Gereksinimler:** FR-11, FR-23, FR-24, NFR-04 · **Story:** AY-19, AY-21 · **Ekranlar:** 05, M2, M4

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Uyum görevlisi vakada bildirim kararını kaydeder | Karar yalnızca Uyum ekranında görünür |
| 2 | Fraud analisti ve Çağrı Merkezi temsilcisi aynı vakayı açar | Bildirim kararı ve kaydı görünmez |
| 3 | Müşteriye giden bütün mesajlar okunur | Hiçbirinde bildirimden, MASAK'tan ya da inceleme gerekçesinden söz edilmez |
| 4 | Karar verilmeden 7 iş günü doldurulur | Uyum yöneticisine uyarı gider |

### UAT-17 Kapanan vakanın yeniden açılması
**Gereksinimler:** FR-25 · **Story:** AY-22

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Temiz kapanmış vaka için müşteri itirazı kaydedilir | Vaka "Yeniden açıldı" durumuna geçer, kırmızı önceliğiyle sıraya girer |
| 2 | Analist vakayı alır | Önceki karar, kod ve not görünür |

### UAT-18 Ayar değişikliği ve denetim kaydı
**Gereksinimler:** FR-04, FR-30, NFR-06 · **Story:** AY-8, AY-26 · **Ekranlar:** 06

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Veri ekibi kırmızı işlem sayısını 100'den 80'e düşürmeyi önerir | Eski değer geçerli kalır, öneri onay bekler |
| 2 | Risk Müdürü onaylar | Yeni değer sonraki saat başında geçerli olur |
| 3 | Denetim kaydı açılır | Eski değer, yeni değer, öneren, onaylayan ve zaman görünür |
| 4 | Kaydı silmek denenir | İşlem reddedilir |

### UAT-19 Vardiya panosu ve haftalık rapor
**Gereksinimler:** FR-26, FR-27 · **Story:** AY-23, AY-24 · **Ekranlar:** 04

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Kuyrukta 3 kırmızı, 2 turuncu vaka varken pano açılır | Sayılar, en uzun bekleyen vaka ve analistlerin yükü doğrudur |
| 2 | Tamamlanan haftanın raporu açılır | KPI-1 – KPI-8 hedefleriyle görünür, hedefin altındakiler işaretlidir |

### UAT-20 Geri bildirim aktarımı ve yeşil örneklem
**Gereksinimler:** FR-28, FR-29 · **Story:** AY-25

| Adım | İşlem | Beklenen sonuç |
| --- | --- | --- |
| 1 | Gün sonu aktarımı çalıştırılır | O gün kapanan bütün vakalar numara, seviye, puan ve karar koduyla aktarılır |
| 2 | Hafta sonu örneklemi çalıştırılır | Yeşil seviyeden 50 işlem inceleme listesine eklenir |

## 5. Sonuç takip tablosu

| Senaryo | Tarih | Testi yapan | Sonuç (Geçti / Kaldı) | Kusur No | Not |
| --- | --- | --- | --- | --- | --- |
| UAT-01 – UAT-20 | | | | | UAT başladığında her senaryo için ayrı satır açılır |
