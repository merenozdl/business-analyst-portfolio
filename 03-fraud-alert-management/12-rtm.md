# Gereksinim İzlenebilirlik Matrisi (RTM): Şüpheli İşlem Alarmlarının Yönetimi

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0  
**İlgili dokümanlar:** Künye (01), Karar tabloları (04), BPMN to-be (05), Gap Analizi (07), BRD (09), User Story'ler (10), Wireframe'ler (11), UAT (13)

Matris her gereksinimi kaynağına (geriye) ve onu karşılayan süreç adımına, story'ye, ekrana ve teste (ileriye) bağlar. "—", o sütunun gereksinim için geçerli olmadığını gösterir. Ekran numaraları 11 numaralı wireframe dosyasındaki numaralardır; M ile başlayanlar mobil ekranlardır.

## 1. İş ve paydaş gereksinimleri

| ID | Gereksinim (kısa) | Karşılayan gereksinimler | Nasıl ölçülecek |
| --- | --- | --- | --- |
| BR-01 | Dolandırıcılık tutarının ≥ %90'ı bekletilecek | FR-01 – FR-09 | KPI-1 |
| BR-02 | Mevcut 10 kişiyle 7/24 yürütülecek | FR-02, FR-07, FR-12 – FR-18, TR-03 | KPI-2, KPI-3, KPI-7 |
| BR-03 | Her karar denetlenebilir olacak | FR-19, FR-22, FR-30, NFR-06 | KPI-8 |
| SR-01 | Analist önemli vakayı tek ekranda görecek | FR-12 – FR-16 | UAT-01, UAT-11 |
| SR-02 | Vardiya sorumlusu birikmeye müdahale edecek | FR-16 – FR-18, FR-26 | UAT-12, UAT-13, UAT-19 |
| SR-03 | Risk Müdürü sınırları kendisi belirleyecek | FR-02 – FR-04, FR-27 | UAT-09, UAT-18 |
| SR-04 | Uyum süreyi izleyecek | FR-11, FR-21, FR-23, FR-24 | UAT-16 |
| SR-05 | Müşteri doğrulayabilecek ve itiraz edebilecek | FR-06 – FR-10, FR-25 | UAT-02 – UAT-06, UAT-17 |
| SR-06 | Veri ekibi sonuçları alacak | FR-28, FR-29 | UAT-20 |

## 2. Fonksiyonel gereksinimler

| ID | Gereksinim (kısa) | Öncelik | Kaynak | BPMN to-be adımı | Story | Wireframe | UAT |
| --- | --- | :-: | --- | --- | --- | --- | --- |
| FR-01 | İşlemi gerçekleşmeden puanlama | M | G1, G2 | Modelle puanla, sınırlarla karşılaştır | AY-6 | — | UAT-01 |
| FR-02 | Sınırları son 24 saate göre güncelleme | M | G3, K1 | Modelle puanla, sınırlarla karşılaştır | AY-7 | 06 | UAT-09 |
| FR-03 | Seviyeyi karar tablosuna göre belirleme | M | KT1 | Seviye? · Tutar 200.000 ve üzeri mi? | AY-7 | 01 | UAT-01, UAT-07, UAT-08 |
| FR-04 | Ayarları onayla değiştirme | M | G3, RACI | — (yönetim ekranı) | AY-8 | 06 | UAT-18 |
| FR-05 | Model yanıt vermezse eski kurallar | M | G1 | — (yedek akış, diyagramda gösterilmedi) | AY-6 | — | UAT-10 |
| FR-06 | İşlemi bekletme, tutarı bloke etme | M | G2, K2 | İşlemi beklet | AY-9 | M2 | UAT-01, UAT-02 |
| FR-07 | Uygulamadan biyometrik doğrulama | M | G5 | İşlemi biyometrik onayla ya da reddet | AY-10 | M1 | UAT-02 |
| FR-08 | Red ya da 10 dk yanıtsızlıkta vaka | M | G5, KT1 | Onayladı mı? → Hayır · 10 dk zamanlayıcısı | AY-10 | M1 | UAT-03, UAT-04 |
| FR-09 | Yeni cihazda doğrulama istememe | M | G6, K4 | Seviye? → Kırmızı ya da yeni cihazlı turuncu | AY-11 | 02 | UAT-05 |
| FR-10 | Sarı bildirimi ve itiraz | S | G5, K2 | İşlemi tamamla, bildirim gönder · Kendi işlemi mi? | AY-12 | M3 | UAT-06 |
| FR-11 | Onaylı mesaj şablonları | M | G15 | Bekleyen işlemi iptal et, hesabı kısıtla (not) | AY-9, AY-12, AY-19 | M2–M4 | UAT-16 |
| FR-12 | Aynı olayın alarmlarını birleştirme | M | G8 | Vaka aç, önceliğe göre sıraya al | AY-13 | 02 | UAT-11 |
| FR-13 | Seviye ve kalan süreye göre sıralama | M | G4 | Vaka aç, önceliğe göre sıraya al | AY-13 | 01 | UAT-11 |
| FR-14 | Sıradaki vakayı alma | M | K5 | Sıradaki vakayı al, tek ekranda incele | AY-14 | 01 | UAT-01, UAT-11 |
| FR-15 | Tek inceleme ekranı ve puan nedenleri | M | G7 | Sıradaki vakayı al, tek ekranda incele | AY-15 | 02 | UAT-01 |
| FR-16 | SLA sayacı ve %80 uyarısı | S | G10 | Sıradaki vakayı al (süre notu) | AY-16 | 01, 02 | UAT-12 |
| FR-17 | SLA aşımında bildirim ve yeniden atama | M | G10 | SLA zamanlayıcısı → Vakayı devral ya da yeniden ata | AY-16 | 04 | UAT-12 |
| FR-18 | 2 saat üst sınırı, otomatik karar yok | M | G10, K3 | SLA zamanlayıcısı → Vakayı devral ya da yeniden ata | AY-17, AY-31 | 04 | UAT-13 |
| FR-19 | Karar kodu ve not zorunluluğu | M | G12 | Müşteriyi ara, karar tablosunu uygula (not) | AY-18, AY-19 | 03 | UAT-14 |
| FR-20 | Temiz kararında işlemi tamamlama | M | KT2 | Karar? → Beklemeyi kaldır, işlemi tamamla | AY-18 | 03 | UAT-14 |
| FR-21 | İptal, kısıtlama ve Uyum'a aktarma | M | KT2, G14 | Bekleyen işlemi iptal et · Kanıtı ekle, Uyum'a ilet | AY-19 | 03, M4 | UAT-01, UAT-03 |
| FR-22 | Kıdemli görüşü | M | KT2, G11 | Karar? → Vakayı değerlendir, görüş ver | AY-20 | 03 | UAT-15 |
| FR-23 | Uyum listesi ve 10 iş günü sayacı | M | G14 | ŞİB gereğini değerlendir, gerekiyorsa bildir | AY-21 | 05 | UAT-16 |
| FR-24 | Bildirim kaydını yalnızca Uyum'un görmesi | M | G15, RACI | — (yetki kuralı) | AY-21 | 05 | UAT-16 |
| FR-25 | Kapanan vakayı yeniden açma | S | Durum diyagramı | — (durum diyagramı: Yeniden açıldı) | AY-22 | — | UAT-17 |
| FR-31 | Ulaşılamayan müşteriyi yeniden arama | M | KT2 | — (durum diyagramı: Müşteri yeniden aranacak) | AY-31 | 03 | UAT-13 |
| FR-26 | Vardiya panosu | M | G16 | — (izleme ekranı) | AY-23 | 04 | UAT-19 |
| FR-27 | Haftalık KPI raporu | S | G16 | — (raporlama) | AY-24 | — | UAT-19 |
| FR-28 | Karar kodlarını Veri ekibine aktarma | S | G13 | Müşteriyi ara, karar tablosunu uygula (not) | AY-25 | — | UAT-20 |
| FR-29 | Haftalık 50 yeşil işlem örneklemi | S | KT1 | — (zamanlanmış iş) | AY-25 | — | UAT-20 |
| FR-30 | Denetim kaydı | M | G12 | — (arka plan kaydı) | AY-26 | — | UAT-18 |

## 3. Fonksiyonel olmayan gereksinimler ve geçiş gereksinimleri

| ID | Konu | Nasıl doğrulanacak |
| --- | --- | --- |
| NFR-01 | Puanlama süresi | Yük testi; canlıda günlük izleme · UAT-10 (yedek akış) |
| NFR-02 | İnceleme ekranının açılış süresi | Performans testi |
| NFR-03 | 7/24 erişilebilirlik | Canlıda aylık erişilebilirlik raporu |
| NFR-04 | Rol bazlı erişim | UAT-16 · Bilgi Güvenliği testi |
| NFR-05 | Şifreleme ve KVKK | Bilgi Güvenliği sızma testi, Uyum onayı |
| NFR-06 | Değiştirilemeyen denetim kaydı | UAT-18 · saklama süresi için Uyum onayı |
| TR-01 | Gölge çalışma | AY-27 · karşılaştırma raporu |
| TR-02 | Eğitim | AY-28 · eğitim katılım kaydı |
| TR-03 | Vardiya düzeni | AY-29 · İK onayı |
| TR-04 | Excel listesinin kapatılması | AY-30 · açık alarm sayısı 0 |

## 4. Matrisle bulunan boşluklar

Dokümanlar matris üzerinden karşılaştırılırken dört tutarsızlık bulundu ve giderildi.

| No | Bulgu | Çözüm |
| --- | --- | --- |
| B1 | Karar tablosu 2, müşteriye ulaşılamadığında yeniden aramayı öngörüyordu; bunu karşılayan gereksinim, story ve vaka durumu yoktu | FR-31, AY-31 ve "Müşteri yeniden aranacak" durumu eklendi |
| B2 | Hedef süreçte "Dolandırıcılık" kararı işlemi her durumda iptal ediyordu; sarı itirazında ise işlem zaten tamamlanmış oluyor | Adım "Bekleyen işlemi iptal et" olarak düzeltildi, AY-19'a ikinci kabul kriteri eklendi |
| B3 | Sarı itirazında hesap geçici olarak kısıtlanıyordu; vaka temiz kapanırsa kısıtlamanın kalkacağı hiçbir yerde yazmıyordu | FR-20 ve AY-18 genişletildi |
| B4 | Vaka alındığında SLA sayacı duruyordu; 2 saatlik bekletme sayacının sürüp sürmediği belirsizdi | AY-14'te iki sayaç ayrıldı: SLA durur, bekletme sayacı devam eder |

**Diyagramda gösterilmeyenler:** BPMN diyagramı olağan akışı anlatır. Modelin yanıt vermediği yedek akış (FR-05) ve yeniden arama döngüsü (FR-31) okunabilirlik için diyagrama alınmadı; ilgili story'lerin kabul kriterlerinde tanımlıdır.

## 5. Kapsama özeti

- 31 fonksiyonel gereksinimin **tamamı** en az bir story'ye ve en az bir UAT senaryosuna bağlı.
- 22 story'nin ve 20 UAT senaryosunun **tamamı** en az bir gereksinime dayanıyor.
- 16 boşluğun **tamamı** en az bir gereksinimle ya da geçiş göreviyle karşılanıyor (G9, TR-03 ile).
