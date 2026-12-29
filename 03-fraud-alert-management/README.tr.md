[English](README.md) | **Türkçe**

# Şüpheli İşlem Alarmlarının Yönetimi: Ortak Excel Listesinden Risk Odaklı Vaka Sürecine

**Öneri: yüksek riskli işlemi para çıkmadan bekleten ve her alarmı risk seviyesine göre yönlendiren süreç pilot olarak denenmeli.** PayKolay'ın fraud ekibi alarmların yalnızca %44'ünü, geliş sırasıyla ve para çıktıktan sonra inceleyebiliyor. Yeni süreç, 16 günlük işlem üzerinde yapılan testte **dolandırıcılık tutarının %94'ünü** kapsayan işlemleri bekletiyor ve 7/24 vardiya düzeniyle **aynı 10 kişilik ekiple** yürütülebiliyor.

*PayKolay kurgusal bir elektronik para kuruluşudur. Testte sentetik PaySim veri seti kullanıldı. Hizmet süresi sonuçları simülasyon tahminidir.*

![Hedef süreç](05-bpmn-to-be.png)

## İş problemi

Veri portföyümdeki [dolandırıcılık tespiti projesi](https://github.com/merenozdl/data-analyst-portfolio/tree/main/05-fraud-detection) alarmı üreten modeli kurdu. Model; alarmı kimin, hangi sırayla, ne kadar sürede ve hangi kurala göre inceleyeceğini söylemez. Bu proje o süreci tasarlıyor.

Bugün üç sorun öne çıkıyor: ekibe haftada 2.951 alarm geliyor, ekip 1.300'ünü inceleyebiliyor; işlem alarmdan önce tamamlanıyor; kapatma kararları yazılmadığı için ne kurallar ne de denetim bu kararlardan yararlanabiliyor.

**Üç aylık pilotun sonundaki hedef (ekip büyütülmeden):** dolandırıcılık tutarının en az %90'ının para çıkmadan bekletilmesi, kırmızı vakaların en az %75'inin 15 dakika içinde ele alınması ve kapatılan her vakada karar kodu bulunması.

## Tasarımın özeti

| Seviye | Dolandırıcılık tutarındaki payı | Ne oluyor? | Kim karar veriyor? |
| --- | --- | --- | --- |
| **Kırmızı** | %87 | İşlem bekletilir | Analist, 15 dakika içinde ele alır |
| **Turuncu** | %21 | İşlem bekletilir, müşteri uygulamadan doğrular | Önce müşteri; reddederse ya da yanıt vermezse 30 dakika içinde analist |
| **Sarı** | %1 | İşlem tamamlanır, müşteriye bildirim gider | Müşteri; itiraz ederse analist |
| **Yeşil** | – | İşlem tamamlanır | Haftalık örneklem kontrolü |

Bir dolandırıcılık olayı birden fazla seviyede alarm üretebildiği için paylar %100'e tamamlanmaz.

## Çıktılar

| Çıktı | İçerik | Dosya |
| --- | --- | --- |
| Proje künyesi | Problem, hedefler, 3 çözüm alternatifi, kapsam, varsayımlar, kararlar, kabul edilen riskler | [01](01-proje-kunyesi.md) |
| Paydaş analizi ve RACI | 9 paydaş, 8 rol için 12 iş | [02](02-paydaslar-ve-raci.md) |
| Mevcut ve hedef süreç (BPMN 2.0) | Kulvarlar, zamanlayıcılar, üst kademeye aktarma | [03](03-bpmn-as-is.png), [05](05-bpmn-to-be.png) |
| Karar tabloları | Alarmın seviyesi (veriyle test edildi) ve vakanın sonucu | [04](04-karar-tablosu.md) · [test](04-karar-testi/karar_testi.py) |
| Vaka durum diyagramı | 10 durum ve durumlar arasındaki olaylar | [06](06-vaka-durum-diyagrami.png) |
| Gap analizi | İnsan, süreç ve teknoloji boyutunda 16 boşluk | [07](07-gap-analizi.md) |
| Kapasite, SLA ve KPI | Vardiya planlarının kuyruk simülasyonu, 5 SLA, 8 KPI | [08](08-kapasite-sla-kpi.md) |
| İş gereksinimleri dokümanı (BRD) | 3 iş, 6 paydaş, 31 fonksiyonel, 6 fonksiyonel olmayan ve 4 geçiş gereksinimi | [09](09-brd.md) |
| User story'ler | 5 epic, Given/When/Then kriterli 22 story ve 4 geçiş görevi; Jira'da da kayıtlı | [10](10-user-stories.md) |
| Wireframe (Figma) | Her biri gereksinimlerine bağlı 6 masaüstü ve 4 mobil ekran | [11](images/11-wireframe-genel.png) · [Figma](https://www.figma.com/design/bBnLQEtiW93U9tBN1ecGYe) |
| İzlenebilirlik matrisi (RTM) | Her fonksiyonel gereksinim kaynağına, story'sine ve testine bağlı | [12](12-rtm.md) |
| UAT senaryoları | Sınır değerleri de içeren 20 senaryo | [13](13-uat-senaryolari.md) |

## Önemli kararlar

- **Alarm sınırı ekibin kapasitesini izliyor.** Sabit puan sınırı tek günde 1.317 alarm üretti. Son 24 saate göre ayarlanan sınır aynı gün 260 alarm üretti.
- **Müşterinin onayı her zaman yeterli sayılmıyor.** Son 24 saatte yeni cihaz eklenmişse uygulama doğrulama istemiyor, çünkü hesabı ele geçiren kişi işlemi kendisi onaylar. Müşterinin telefonda yönlendirildiği düşünülüyorsa vakayı kıdemli analist de değerlendiriyor.
- **Süre dolduğu için hiçbir işlem serbest kalmıyor ya da iptal edilmiyor.** İki saat sonunda vaka vardiya sorumlusuna geçiyor ve kararı o veriyor.
- **Müşteri işlemi hakkında bilgilendiriliyor, bildirim hakkında bilgilendirilmiyor.** Şüpheli işlem bildirimi yapıldığını taraflara açıklamak yasak olduğu için mesajlar yalnızca Uyum'un onayladığı şablonlardan geliyor.
- **En kalabalık vardiya gece vardiyası.** 00:00–08:00 arasında üç, diğer iki vardiyada ikişer analist çalışıyor; çünkü kırmızı alarmların yarıdan fazlası gece geliyor. Bir analisti gündüze almak kırmızı SLA uyumunu %78'den %59'a düşürüyor.

![Vaka inceleme ekranı](images/11-inceleme-ekrani.png)

## Jira backlog'u

Backlog Jira'da (Scrum) tutuluyor: 5 epic, 22 story ve 4 görev; anahtarlar dokümanlarla aynı (AY-1 – AY-31). Yazılım geliştirilmediği için bütün kayıtlar backlog'dadır. Ekran görüntüsünde ilk 16 story yer alıyor.

![Jira backlog'u](images/jira-backlog.png)

## İzlenebilirlik matrisiyle bulunan boşluklar

Dokümanlar matris üzerinden karşılaştırıldığında dört boşluk ortaya çıktı. En belirgin örnek: karar tablosu, ulaşılamayan müşterinin yeniden aranmasını istiyordu, ancak bunu karşılayan bir gereksinim, story ya da vaka durumu yoktu. FR-31, AY-31 ve yeni bir vaka durumu eklendi.

## Sınırlar

- Veri sentetiktir ve 16 günü kapsar. Vardiya ihtiyacı canlı veriyle yeniden hesaplanmalıdır.
- Sonuç, incelemenin tek ekranda 10 dakikaya inmesine bağlıdır. Süre bugünkü gibi 15 dakikada kalırsa kırmızı SLA uyumu %46'ya düşer.
- Müşteri onay oranı (%80) ve itiraz oranı (%50) varsayımdır; pilotun ilk iki haftasında ölçülecektir.
- Veri setinde cihaz bilgisi olmadığı için yeni cihaz kuralının getireceği iş yükü ölçülemedi.
- 10 kişilik ekip vardiyaları izin ve hastalık yedeği olmadan karşılar. Kırmızı SLA uyumunu %88–89'a çıkarmak 14–16 kişi gerektirir.
- Mevzuata ilişkin noktalar Uyum ve Hukuk birimlerinin teyidini gerektirir.

## Testin çalıştırılması

```bash
cd 04-karar-testi
pip install pandas numpy matplotlib
python karar_testi.py    # sonuç tablolarını yazdırır, sınır grafiğini çizer
```

`alarm_adaylari.csv`, [PaySim](https://www.kaggle.com/datasets/ealaxi/paysim1) veri setinden (E. A. Lopez-Rojas) türetildi. Dosyada yalnızca sınırlara yakın işlemler, eski kuralların alarmları ve dolandırıcılık işlemleri yer alır; modelin risk puanı sonradan eklendi. PaySim [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) lisansıyla yayımlanmıştır; türetilen bu dosya da aynı lisansla paylaşılmaktadır.

## Araçlar

draw.io (BPMN 2.0, durum diyagramı) · Jira (Scrum) · Figma · Python (pandas, NumPy, matplotlib) · Markdown ve Git
