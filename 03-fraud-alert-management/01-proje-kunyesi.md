# Proje Künyesi: Şüpheli İşlem Alarmlarının Yönetimi

**Kurum:** PayKolay (elektronik para kuruluşu, 2 milyon kullanıcı; bu proje için oluşturulmuş kurgusal bir şirkettir) · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0

## 1. Arka plan ve iş problemi

PayKolay, şüpheli transfer ve nakit çıkışları sabit kurallarla yakalıyor. Kurallar günde ortalama **421,5 alarm** üretiyor ve bu alarmların yalnızca **%32'si** gerçekten dolandırıcılık. Fraud ekibi alarmları ortak bir Excel listesinden, geliş sırasıyla inceliyor. Üç sorun öne çıkıyor:

1. **Ekip alarmlara yetişemiyor.** Haftada 2.951 alarm geliyor, 10 kişilik ekip en çok 1.300 alarm inceleyebiliyor (%44). Hangi alarmın incelenmeden kaldığını risk değil, listedeki sıra belirliyor.
2. **Para alarmdan önce çıkıyor.** İşlem gerçekleştikten sonra kural çalışıyor. İnceleme zararı önlemiyor, yalnızca sonradan görünür kılıyor.
3. **Kararlar iz bırakmıyor.** Alarmın neden kapatıldığı yazılmıyor; kurallar ve model sonuçlardan öğrenemiyor, denetimde gerekçe gösterilemiyor.

Veri ekibi, kuralların yerine geçebilecek bir dolandırıcılık modeli geliştirdi ([Fraud Detection projesi](https://github.com/merenozdl/data-analyst-portfolio/tree/main/05-fraud-detection)). Model alarm üretiyor, ancak alarmı kimin, hangi sırayla, ne kadar sürede ve hangi kurala göre sonuçlandıracağını söylemiyor. Bu proje o süreci tanımlıyor.

## 2. İş hedefi

Üç aylık pilotun sonunda, **ekibi büyütmeden**:

- Dolandırıcılık tutarının **en az %90'ı**, para çıkmadan önce bekletilen işlemlerin içinde olacak (bugün hiçbir işlem bekletilmiyor).
- Kırmızı vakaların **en az %75'i** 15 dakika içinde ele alınacak.
- Kapatılan vakaların **tamamında** karar kodu bulunacak.

## 3. Çözüm alternatifleri

| Seçenek | Gereken ekip | Artıları | Eksileri |
| --- | --- | --- | --- |
| **A. Mevcut süreci koruyup ekibi büyütmek** | En az 23 kişi | Yazılım gerektirmez | Alarmların %68'i yine yanlış; para yine alarmdan önce çıkar |
| **B. Kuralların yerine modeli koymak, süreci değiştirmemek** | En az 17 kişi | Alarm sayısı ve yanlış alarm azalır | Bütün alarmlar aynı muameleyi görür; ekip yine yetersiz kalır |
| **C. Modeli karar tablosu, müşteri doğrulaması ve öncelikli kuyrukla kullanmak (önerilen)** | 10 kişi, 7/24 vardiya | Ekip en riskli işlemlere odaklanır; alarmların %43'ü analiste gelmeden sonuçlanır | Uygulama geliştirmesi ve vardiya düzeni gerektirir; meşru müşterinin işlemi de bekleyebilir |

A ve B'deki kişi sayıları, 15 dakikalık inceleme süresi ve %100 doluluk varsayımıyla bulunan alt sınırlardır. C'nin sayıları [08-kapasite-sla-kpi.md](08-kapasite-sla-kpi.md) dokümanındaki kuyruk simülasyonuna dayanır.

**Karar:** C seçeneği. A ve B kapasite sorununu insan ekleyerek çözer ve kapasite dışındaki iki sorunu çözmez.

## 4. Kapsam

**Kapsam içi**
- Cüzdandan yapılan transfer ve nakit çıkış işlemlerinin alarm süreci
- Alarmın seviyelendirilmesi (karar tablosu), bekletme ve müşteri doğrulaması
- Fraud analistinin vaka kuyruğu, inceleme ekranı ve karar kodları
- SLA takibi, üst kademeye aktarma ve vardiya sorumlusu panosu
- Vakanın Uyum'a aktarılması ve bildirim süresinin izlenmesi

**Kapsam dışı**
- Dolandırıcılık modelinin geliştirilmesi ve yeniden eğitilmesi (Veri ekibi)
- Karekodlu ödeme ve kart işlemleri (sonraki faz)
- Şüpheli işlem bildiriminin MASAK sistemine otomatik gönderilmesi
- Müşteriye zarar tazmini süreci

## 5. Varsayımlar ve kısıtlar

**Varsayımlar** (pilotta ölçülecek)

| No | Varsayım | Neden önemli |
| --- | --- | --- |
| V1 | İşlemi kendisi yapan müşterilerin %80'i 10 dakika içinde onay verir | Oran düşerse turuncu vakalar analiste kayar |
| V2 | Sarı bildirimi alan mağdurların %50'si "Ben yapmadım" der | Sarı seviyedeki kaybın ne kadarının geri bildirileceğini belirler |
| V3 | İnceleme süresi tek ekranla 15 dakikadan 10 dakikaya iner | Süre 15 dakikada kalırsa kırmızı SLA'sı %78'den %46'ya düşer |
| V4 | 8 saatlik vardiyanın 6,5 saati incelemeye ayrılabilir | Kapasite hesabının temelidir |

**Kısıtlar**
- Şüpheli işlem bildirimi yapıldığı, işlemin taraflarına açıklanamaz (5549 sayılı Kanun, md. 4). Müşteri mesajları buna göre yazılır.
- Bekletme süresi ve müşteriye bildirim yükümlülüğü Uyum ve Hukuk onayı olmadan kesinleşmez.
- Sayılar [PaySim](https://www.kaggle.com/datasets/ealaxi/paysim1) sentetik veri setinden gelir. Tutarlar veri setinin para birimindedir; TL karşılıkları canlı veriyle belirlenir.

## 6. KPI özeti

| KPI | Bugün | Pilot hedefi |
| --- | --- | --- |
| Bekletilen işlemlerdeki dolandırıcılık tutarının payı | %0 (işlem bekletilmiyor) | ≥ %90 |
| Kırmızı vakada 15 dakika içinde ele alma | Ölçülmüyor | ≥ %75 |
| Turuncu vakada 30 dakika içinde ele alma | Ölçülmüyor | ≥ %70 |
| Bekletilen işlemlerde doğru alarm oranı | Eski kurallarda %32 | ≥ %55 |
| Karar kodu olan vaka oranı | Kayıt yok | %100 |

Tanımlar, hesaplama yöntemi ve ölçüm sıklığı 08 numaralı dokümandadır.

## 7. Teslimatlar

| No | Doküman |
| --- | --- |
| 01 | Proje künyesi |
| 02 | Paydaş analizi ve RACI |
| 03 | Mevcut süreç (BPMN as-is) |
| 04 | Karar tabloları ve veriyle testi |
| 05 | Hedef süreç (BPMN to-be) |
| 06 | Vaka durum diyagramı |
| 07 | Gap analizi |
| 08 | Kapasite, SLA ve KPI |
| 09 | İş gereksinimleri dokümanı (BRD) |
| 10 | User story'ler |
| 11 | Wireframe'ler |
| 12 | İzlenebilirlik matrisi (RTM) |
| 13 | UAT senaryoları |

## 8. Alınan kararlar

| No | Karar | Gerekçe |
| --- | --- | --- |
| K1 | Alarm sınırı sabit puan değil, son 24 saate göre ayarlanan sıralamadır | Sabit 0,93 sınırı 17. günde 1.317 alarm üretti; ayarlanan sınır aynı gün 260 alarm üretti |
| K2 | Kırmızı ve turuncu işlemler bekletilir, sarı işlemler bekletilmez | Sarı seviyede dolandırıcılık tutarının yalnızca %1'i var; bekletmek müşteriyi boşuna yorar |
| K3 | Hiçbir işlem süre dolduğu için kendiliğinden serbest kalmaz ya da iptal edilmez | Son karar bir kişiye aittir; süre dolunca vaka vardiya sorumlusuna geçer |
| K4 | Son 24 saatte yeni cihaz eklenmişse müşteri doğrulaması istenmez | Hesabı ele geçiren kişi, onayı da kendi cihazından verir |
| K5 | Analist vaka seçemez, sıradaki vakayı alır | Kolay vakaların seçilip zor vakaların bekletilmesini önler |

## 9. Kabul edilen riskler

| Risk | Etki | Önlem |
| --- | --- | --- |
| Meşru müşterinin işlemi bekletilir (günde ortalama 77 işlem) | Memnuniyetsizlik, çağrı artışı | Uygulamadan tek dokunuşla doğrulama; analiste düşen haksız bekletmelerin ortancası 47 dakika |
| Alarm bir saatte yığılır (testte bir saatte 73 kırmızı alarm görüldü) | SLA aşılır | Gece vardiyasında 3 kişi, vardiya sorumlusuna uyarı, nöbetçi destek |
| 10 kişide izin ve hastalık yedeği yok | Vardiya boş kalır | Pilotta Çağrı Merkezi'nden eğitimli yedek; kalıcı çözüm için İK ile norm kadro çalışması |

## 10. Açık sorular

| No | Soru | Muhatap |
| --- | --- | --- |
| A1 | Bir işlem yasal olarak en çok ne kadar bekletilebilir? 2 saatlik üst sınır uygun mu? | Hukuk, Uyum |
| A2 | 200.000 sınırının TL karşılığı ne olmalı? | Risk |
| A3 | Gece vardiyası süresi ve ücretlendirmesi nasıl düzenlenecek? | İK |
| A4 | Vaka kayıtları kaç yıl saklanacak? | Uyum, Bilgi Güvenliği |
| A5 | Kısıtlanan hesabın yeniden açılması için hangi belge istenecek? | Uyum, Çağrı Merkezi |
