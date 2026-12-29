# Kapasite, SLA ve KPI: Şüpheli İşlem Alarmlarının Yönetimi

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0  
**İlgili dokümanlar:** Karar tabloları (04), BRD (09) · **Hesaplar:** [04-karar-testi/karar_testi.py](04-karar-testi/karar_testi.py)

## 1. Özet

- Mevcut ekip alarmların **%44'üne** yetişebiliyor.
- Hedef süreçte aynı 10 kişi, 7/24 çalışarak günde 170 vakayı **%62 dolulukla** karşılayabiliyor.
- Kırmızı vakaların **%78'i** 15 dakika içinde ele alınıyor. Oranı %88–89'a çıkarmak 14–16 kişi gerektiriyor.
- Sonuç, inceleme süresinin 15 dakikadan 10 dakikaya inmesine bağlı. Süre inmezse oran %46'ya düşüyor.

## 2. Mevcut kapasite

| Kalem | Hesap | Sonuç |
| --- | --- | ---: |
| Haftalık alarm | 421,5 × 7 | 2.951 |
| Haftalık kapasite | 10 kişi × 5 gün × 6,5 saat ÷ 15 dakika | 1.300 |
| Karşılama oranı | 1.300 ÷ 2.951 | %44 |
| Çalışma saatlerinin haftaya oranı | 45 ÷ 168 saat | %27 |

## 3. Hedef süreçte analiste gelen iş

| Kaynak | Günlük alarm | Analiste gelen | Neden |
| --- | ---: | ---: | --- |
| Kırmızı | 102 | 102 | Tamamı doğrudan analiste gider |
| Turuncu | 102 | 54 | Yaklaşık yarısı müşteri onayıyla kapanır |
| Sarı | 95 | 14 | Yalnızca itiraz edilenler |
| **Toplam** | **299** | **170** | Alarmların %43'ü analiste gelmeden sonuçlanır |

## 4. Vardiya planı

Her koltuk haftada 7 gün doludur, bir kişi haftada 5 gün çalışır. Bu nedenle gereken kişi sayısı **koltuk × 7 ÷ 5** olur: 7 koltuk için 9,8, yani 10 kişi.

Kuyruk, test dönemindeki 16 günün alarmlarıyla dakika dakika simüle edildi. Sonuçlar 20 tekrarın ortalamasıdır. Vardiyalar 00–08, 08–16 ve 16–24 saatlerindeki koltuk sayısını gösterir.

| Plan | Kişi | İnceleme süresi | Doluluk | Kırmızı ≤ 15 dk | Turuncu ≤ 30 dk | 2 saati aşan vaka |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **3-2-2 (önerilen)** | **10** | **10 dk** | **%62** | **%78** | **%73** | **%9** |
| 2-3-2 | 10 | 10 dk | %62 | %59 | %61 | %13 |
| 3-2-2 | 10 | 12 dk | %75 | %68 | %51 | %14 |
| 3-2-2 | 10 | 15 dk | %93 | %46 | %22 | %32 |
| 4-3-3 | 14 | 10 dk | %44 | %88 | %90 | %4 |
| 4-3-3 | 14 | 15 dk | %65 | %75 | %70 | %9 |
| 5-3-3 | 16 | 10 dk | %40 | %89 | %92 | %4 |

**Tablodan çıkan kararlar**

1. **Fazla koltuk geceye konmalı.** Kırmızı alarmların yarıdan fazlası 00–08 arasında geliyor. Aynı 10 kişiyle gündüze ağırlık vermek (2-3-2), kırmızı SLA'sını %78'den %59'a düşürüyor.
2. **Tek ekran bir konfor değil, ön koşuldur.** 15 dakikalık incelemede ekip %93 dolulukla çalışıyor ve kuyruk eriyemiyor.
3. **%62 doluluk boş kapasite değildir.** Alarmlar düzenli gelmiyor; testte bir saatte 73 kırmızı alarm görüldü. Boşluk bu yığılmaları eritiyor.
4. **Meşru müşterinin bekleme süresi izlenmeli.** Analiste düşen meşru işlemler, karar dahil ortanca 47 dakika bekliyor. Yanlış alarmlar yoğun saatlerde toplandığı için bu süre SLA oranının düşündürdüğünden uzun.

## 5. SLA tanımları

SLA (hizmet seviyesi anlaşması), bir işin ne kadar sürede ele alınacağına dair ölçülebilir sözdür.

| Vaka | Sayaç başlangıcı | Sayaç bitişi | Süre | Pilot hedefi | Simülasyon | Aşımda |
| --- | --- | --- | --- | ---: | ---: | --- |
| Kırmızı | Vaka açıldığında | Analist vakayı aldığında | 15 dk | ≥ %75 | %78 | Vardiya sorumlusuna bildirim, vaka öne alınır |
| Turuncu | Müşteri reddettiğinde ya da 10 dk dolduğunda | Analist vakayı aldığında | 30 dk | ≥ %70 | %73 | Vardiya sorumlusuna bildirim |
| Sarı itirazı | Müşteri itiraz ettiğinde | Analist vakayı aldığında | 60 dk | ≥ %75 | %81 | Vardiya sorumlusuna bildirim |
| Bekletilen her vaka | İşlem bekletildiğinde | Karar verildiğinde | 2 saat | ≥ %90 | %91 | Vaka vardiya sorumlusuna geçer; otomatik karar verilmez |
| Uyum değerlendirmesi | Şüphenin oluştuğu tarih | Bildirim kararı | 10 iş günü | %100 | — | 7. iş gününde Uyum yöneticisine uyarı |

- Hedefler simülasyon sonucunun biraz altında tutuldu; simülasyon molaları 6,5 saatlik verimli süreyle hesaba katar, ancak sistem kesintisi, izin ve hastalık gibi etkenleri içermez.
- 10 iş günlük süre MASAK mevzuatındaki üst sınırdır; gecikmesinde sakınca bulunan durumda bildirim derhal yapılır. Uygulama ayrıntılarını Uyum teyit eder.
- Sayaç gece ve hafta sonu durmaz, çünkü işlemler de durmaz.

## 6. KPI tanımları

| No | KPI | Formül | Bugün | Pilot hedefi | Sıklık | Sorumlu |
| --- | --- | --- | --- | ---: | --- | --- |
| KPI-1 | Bekletilen dolandırıcılık tutarının payı | Bekletilen dolandırıcılık tutarı ÷ bilinen toplam dolandırıcılık tutarı | %0 | ≥ %90 | Aylık | Risk Müdürü |
| KPI-2 | Kırmızı SLA uyumu | 15 dk içinde ele alınan kırmızı vaka ÷ bütün kırmızı vakalar | Ölçülmüyor | ≥ %75 | Günlük | Vardiya sorumlusu |
| KPI-3 | Turuncu SLA uyumu | 30 dk içinde ele alınan ÷ analiste gelen turuncu vakalar | Ölçülmüyor | ≥ %70 | Günlük | Vardiya sorumlusu |
| KPI-4 | Bekletilenlerde doğru alarm oranı | D kodlu ÷ bekletilen bütün alarmlar | Eski kurallarda %32 | ≥ %55 | Haftalık | Veri ekibi |
| KPI-5 | Haksız bekletme süresi (ortanca) | Temiz kapanan ve analiste gelen vakada bekletme süresi | Bekletme yok | ≤ 60 dk | Haftalık | Risk Müdürü |
| KPI-6 | Müşterinin 10 dakikada onay oranı | Onaylanan ÷ meşru turuncu alarmlar | — | ≥ %80 | Haftalık | Ürün Müdürü |
| KPI-7 | Ortalama inceleme süresi | Vakanın alınmasından karara kadar geçen süre | 15 dk | ≤ 10 dk | Haftalık | Vardiya sorumlusu |
| KPI-8 | Karar kodu doluluğu | Kodlu kapanan ÷ kapanan bütün vakalar | Kayıt yok | %100 | Haftalık | Vardiya sorumlusu |

**KPI-2 ve KPI-4 birlikte okunmalı.** Yalnızca SLA izlenirse analist hızlanmak için vakaları yüzeysel kapatabilir. Doğru alarm oranı ile haftalık kalite örneklemi bu davranışı görünür kılar.

## 7. Sınırlar

- Veri sentetiktir ve 16 günü kapsar; vardiya dağılımı canlı veriyle yeniden hesaplanmalıdır.
- Müşteri onay oranı (%80), itiraz oranı (%50) ve inceleme süresi (10 dk) varsayımdır; pilotun ilk iki haftasında ölçülür.
- Bir vakada kıdemli görüşü istenmesi ve müşteriye birden çok kez ulaşılmaya çalışılması simülasyonda ayrıca modellenmedi. Bu iki durum inceleme süresini uzatabilir.
- Yeni cihaz kuralının (K1-2) yükü ölçülemedi, çünkü veri setinde cihaz bilgisi yok.
