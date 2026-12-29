# İş Gereksinimleri Dokümanı (BRD): Şüpheli İşlem Alarmlarının Yönetimi

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0  
**İlgili dokümanlar:** Proje Künyesi (01), RACI (02), Karar tabloları (04), BPMN to-be (05), Durum diyagramı (06), Gap Analizi (07), Kapasite, SLA ve KPI (08)

**Öncelik (MoSCoW):** **M** Must · **S** Should · **C** Could · **W** Won't (bu fazda yok)  
**Kaynak:** G = Gap Analizi · K = Künye kararı · KT = Karar tablosu · RACI = 02

## 1. İş gereksinimleri

| ID | Gereksinim | Kaynak |
| --- | --- | --- |
| BR-01 | Dolandırıcılık tutarının en az %90'ı, para çıkmadan bekletilen işlemlerin içinde olmalıdır | Künye: iş hedefi |
| BR-02 | Alarm süreci mevcut 10 kişilik ekiple 7/24 yürütülebilmelidir | Künye: iş hedefi |
| BR-03 | Her vakanın kararı ve gerekçesi denetlenebilir olmalıdır | Künye: iş hedefi |

## 2. Paydaş gereksinimleri

| ID | Paydaş | Gereksinim | Kaynak |
| --- | --- | --- | --- |
| SR-01 | Fraud analisti | Sıradaki en önemli vakayı, gereken bütün bilgiyle tek ekranda görmelidir | G4, G7 |
| SR-02 | Vardiya sorumlusu | Birikmeyi ve SLA aşımını oluşurken görmeli ve müdahale edebilmelidir | G10, G16 |
| SR-03 | Risk Müdürü | Kaç işlemin bekletileceğini yazılım geliştirme gerektirmeden belirleyebilmelidir | G3 |
| SR-04 | Uyum | Dolandırıcılık vakalarını kanıtıyla birlikte almalı ve bildirim süresini izleyebilmelidir | G14, G15 |
| SR-05 | Müşteri | Kendi işlemini uygulamadan hızlıca doğrulayabilmeli, kendisinin yapmadığı işlemi bildirebilmelidir | G5 |
| SR-06 | Veri ekibi | Vaka sonuçlarını modeli izlemek için düzenli olarak almalıdır | G13 |

## 3. Fonksiyonel gereksinimler

### 3.1 Puanlama ve seviyelendirme

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | :-: | --- |
| FR-01 | Sistem her transfer ve nakit çıkış işlemini, işlem gerçekleşmeden önce modelle puanlamalıdır | M | G1, G2 |
| FR-02 | Sistem kırmızı sınırını ve alarm sınırını her saat başı son 24 saatin puanlarına göre yeniden hesaplamalıdır | M | G3, K1 |
| FR-03 | Sistem işlemin seviyesini Karar tablosu 1'e göre belirlemelidir | M | KT1 |
| FR-04 | Yetkili kullanıcı işlem sayılarını (100 ve 300), tutar sınırını ve süreleri ayar ekranından değiştirebilmelidir; değişiklik Risk Müdürü onayıyla geçerli olmalıdır | M | G3, RACI |
| FR-05 | Model 500 ms içinde yanıt vermezse sistem eski kuralları çalıştırmalı, kurala takılan işlemi turuncu saymalıdır | M | G1 |

### 3.2 Bekletme ve müşteri doğrulaması

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | :-: | --- |
| FR-06 | Sistem kırmızı ve turuncu işlemi karar verilene kadar bekletmeli, tutarı müşterinin bakiyesinde bloke etmelidir | M | G2, K2 |
| FR-07 | Turuncu işlemde sistem müşteriden uygulama üzerinden biyometrik doğrulama istemeli; müşteri onaylarsa işlemi tamamlamalıdır | M | G5 |
| FR-08 | Müşteri işlemi reddederse ya da 10 dakika içinde yanıt vermezse sistem vaka açmalıdır | M | G5, KT1 |
| FR-09 | Son 24 saatte yeni cihaz eklenmişse sistem müşteriden doğrulama istemeden vaka açmalıdır | M | G6, K4 |
| FR-10 | Sarı işlemde sistem işlemi tamamlamalı, müşteriye "Ben yapmadım" seçeneği olan bir bildirim göndermeli; itirazda vaka açıp hesabı geçici olarak kısıtlamalıdır | S | G5, K2 |
| FR-11 | Müşteriye giden mesajlar yalnızca Uyum'un onayladığı şablonlardan seçilmeli; şüpheli işlem bildiriminden ve inceleme gerekçesinden söz etmemelidir | M | G15 |

### 3.3 Vaka kuyruğu ve inceleme

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | :-: | --- |
| FR-12 | Sistem aynı müşterinin bir saat içindeki alarmlarını tek vakada birleştirmelidir | M | G8 |
| FR-13 | Kuyruk önce seviyeye (kırmızı, turuncu, sarı itirazı), sonra SLA'ya kalan süreye göre sıralanmalıdır | M | G4 |
| FR-14 | Analist yalnızca "Sıradaki vakayı al" düğmesiyle vaka alabilmeli, listeden vaka seçememelidir | M | K5 |
| FR-15 | İnceleme ekranı işlem, müşteri, cihaz, alıcı, geçmiş işlem bilgilerini ve puanı yükselten başlıca nedenleri birlikte göstermelidir | M | G7 |
| FR-16 | Sistem her vakada kalan SLA süresini göstermeli, sürenin %80'i dolduğunda uyarmalıdır | S | G10 |
| FR-17 | SLA aşıldığında sistem vardiya sorumlusuna bildirim göndermeli; vardiya sorumlusu vakayı devralabilmeli ya da yeniden atayabilmelidir | M | G10 |
| FR-18 | Bekletme süresi 2 saate ulaştığında sistem vakayı vardiya sorumlusuna aktarmalı; işlemi kendiliğinden serbest bırakmamalı ya da iptal etmemelidir | M | G10, K3 |

### 3.4 Karar ve sonuç

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | :-: | --- |
| FR-19 | Vaka, karar kodu ve kısa not girilmeden kapatılamamalıdır | M | G12 |
| FR-20 | "Temiz" kararında sistem beklemeyi ve varsa geçici hesap kısıtlamasını kaldırmalı, bekleyen işlemi tamamlamalıdır | M | KT2 |
| FR-21 | "Dolandırıcılık" kararında sistem bekleyen işlemi iptal etmeli, hesabı kısıtlamalı ve vakayı Uyum'a iletmelidir | M | KT2, G14 |
| FR-22 | Analist kıdemli analistten görüş isteyebilmeli; Karar tablosu 2'nin görüş gerektirdiği durumda görüş alınmadan vaka kapatılamamalıdır | M | KT2, G11 |
| FR-23 | Uyum, kendisine iletilen vakaları kanıtlarıyla ve 10 iş günlük süreden kalan günle birlikte görmelidir | M | G14 |
| FR-24 | Şüpheli işlem bildirimi kararını ve kaydını yalnızca Uyum rolü görebilmelidir | M | G15, RACI |
| FR-25 | Müşteri itirazında temiz kapanan vaka yeniden açılabilmeli ve kırmızı önceliğiyle kuyruğa girmelidir | S | Durum diyagramı |
| FR-31 | Müşteriye ulaşılamadığında analist vakayı yeniden arama için erteleyebilmeli; sistem vakayı 30 dakika sonra yeniden önüne getirmeli ve en çok 3 deneme yapılmalıdır | M | KT2 |

### 3.5 İzleme ve geri bildirim

| ID | Gereksinim | Öncelik | Kaynak |
| --- | --- | :-: | --- |
| FR-26 | Vardiya sorumlusu bekleyen vaka sayısını, SLA durumunu ve analist yükünü anlık görmelidir | M | G16 |
| FR-27 | Sistem 08 numaralı dokümandaki KPI'ları haftalık raporlamalıdır | S | G16 |
| FR-28 | Sistem karar kodlarını her gün Veri ekibine aktarmalıdır | S | G13 |
| FR-29 | Sistem her hafta yeşil seviyeden rastgele 50 işlemi inceleme için ayırmalıdır | S | KT1 |
| FR-30 | Sistem vakadaki her işlemi (atama, görüntüleme, karar, ayar değişikliği) kullanıcı ve zaman bilgisiyle kaydetmelidir | M | G12 |

### 3.6 Bu fazda yapılmayacaklar (Won't)

| ID | Gereksinim | Neden |
| --- | --- | --- |
| FR-W1 | Bildirimin MASAK sistemine otomatik gönderilmesi | Kararı Uyum verir; önce vaka kalitesi görülmeli |
| FR-W2 | Yüksek puanlı işlemin insan kararı olmadan iptal edilmesi | Kırmızı seviyede bile alarmların yaklaşık %17'si meşru işlem |
| FR-W3 | Sesli yanıt sistemiyle müşteri doğrulaması | Uygulama içi doğrulamanın onay oranı ölçülmeden yatırım yapılmamalı |
| FR-W4 | Karekodlu ödeme ve kart işlemlerinin kapsama alınması | Model bu işlemlerle eğitilmedi |

## 4. Fonksiyonel olmayan gereksinimler

| ID | Kategori | Gereksinim |
| --- | --- | --- |
| NFR-01 | Performans | Puanlama, işlemlerin %99'unda 500 ms içinde tamamlanmalıdır |
| NFR-02 | Performans | İnceleme ekranı, açılışların %95'inde 2 saniye içinde yüklenmelidir |
| NFR-03 | Süreklilik | Alarm ve kuyruk servisleri 7/24 çalışmalı, aylık erişilebilirlik en az %99,9 olmalıdır |
| NFR-04 | Güvenlik | Erişim role göre verilmeli, oturum açmak için iki aşamalı doğrulama gerekmelidir |
| NFR-05 | Gizlilik | Müşteri verisi iletimde ve depolamada şifrelenmeli, KVKK'ya uygun işlenmelidir |
| NFR-06 | Kayıt | Denetim kayıtları değiştirilememeli; saklama süresi Uyum'un belirleyeceği süreye uymalıdır (Künye, A4) |

## 5. Geçiş gereksinimleri

| ID | Gereksinim |
| --- | --- |
| TR-01 | Yeni süreç iki hafta boyunca gölge modda çalışmalı: model puanlar ve seviye verir, işlem bekletilmez, sonuçlar eski kurallarla karşılaştırılır |
| TR-02 | Analistler, vardiya sorumluları ve Çağrı Merkezi, karar tabloları ve onaylı konuşma metni üzerine eğitilmelidir |
| TR-03 | 3-2-2 vardiya düzeni İK onayıyla devreye alınmalıdır (kaynak: G9) |
| TR-04 | Excel listesindeki açık alarmlar kapatılmalı, liste salt okunur arşive alınmalıdır |

## 6. Mevzuat notları

Aşağıdaki maddeler gereksinimleri şekillendirdi. Yorum ve uygulama Uyum ve Hukuk birimlerinin onayına tabidir.

| Konu | Dayanak | Etkilediği gereksinim |
| --- | --- | --- |
| Bildirim yapıldığı, işlemin taraflarına açıklanamaz | 5549 sayılı Kanun, md. 4 | FR-11, FR-24 |
| Bildirim, şüphenin oluştuğu tarihten başlayarak en geç 10 iş günü içinde yapılır; gecikmesinde sakınca varsa derhal | MASAK 13 Sıra No'lu Genel Tebliğ, md. 5 | FR-23 |
| Olağan dışı ve yüksek riskli işlemde müşteri en kısa sürede uyarılır | TCMB'nin ödeme ve elektronik para kuruluşlarına ilişkin tebliği | FR-07, FR-10, FR-11 |

Bu iki yükümlülük birbiriyle çelişmez: müşteri **işlemi hakkında** uyarılır, **bildirim hakkında** bilgilendirilmez.
