# Karar Tabloları: Şüpheli İşlem Alarmlarının Yönetimi

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0  
**İlgili dokümanlar:** BPMN to-be (05), Kapasite, SLA ve KPI (08), BRD (09)

Karar tablosu, bir kararın bütün koşullarını ve her koşulda ne yapılacağını tek yerde gösterir. Süreçte iki karar bu yolla tanımlandı: **alarmın seviyesi** (sistem verir) ve **vakanın sonucu** (analist verir). Kurallar yukarıdan aşağıya okunur, uyan ilk kural uygulanır.

## 1. Karar tablosu 1: Alarmın seviyesi

| Kural | Risk puanı | Tutar | Son 24 saatte yeni cihaz | Seviye | İşlem | Kim sonuçlandırır | Süre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| K1-1 | Kırmızı sınırında ya da üstünde | — | — | **Kırmızı** | Bekletilir | Analist | 15 dk içinde ele alınır |
| K1-2 | Alarm sınırı ile kırmızı sınırı arasında | ≥ 200.000 | Evet | **Turuncu** | Bekletilir | Analist | 30 dk içinde ele alınır |
| K1-3 | Alarm sınırı ile kırmızı sınırı arasında | ≥ 200.000 | Hayır | **Turuncu** | Bekletilir | Önce müşteri; reddederse ya da 10 dk yanıt vermezse analist | Müşteri 10 dk, analist 30 dk |
| K1-4 | Alarm sınırı ile kırmızı sınırı arasında | < 200.000 | — | **Sarı** | Tamamlanır, müşteriye bildirim gider | Müşteri; itiraz ederse analist | İtiraz 60 dk içinde ele alınır |
| K1-5 | Alarm sınırının altında | — | — | **Yeşil** | Tamamlanır | Haftalık örneklem kontrolü | — |

"—" koşulun o kuralda sonucu değiştirmediğini gösterir. Üç puan aralığı, iki tutar aralığı ve iki cihaz durumundan oluşan 12 olasılığın tamamı bu beş kuraldan birine düşer.

### Sınırlar nasıl belirleniyor?

- **Kırmızı sınırı:** son 24 saatte en yüksek puanı alan 100. işlemin puanı
- **Alarm sınırı:** son 24 saatte en yüksek puanı alan 300. işlemin puanı

Sınırlar her saat başı yeniden hesaplanır. Sabit bir puan kullanmak daha basit olurdu, ancak test bu yolun çalışmadığını gösterdi: sabit 0,93 sınırı 17. günde 1.317 alarm üretirken ayarlanan sınır 260 alarm üretti. Ekip, alarm sayısı öngörülebilir olduğunda SLA verebilir.

![Sabit ve ayarlanan sınırın günlük alarm sayısı](04-karar-testi/alarm_siniri.png)

### Tablonun test sonucu

Tablo, dolandırıcılık modelinin eğitimde görmediği 16 günlük dönemde (16–31. günler) test edildi. Sınırlar her saat için yalnızca önceki 24 saatin verisiyle hesaplandı.

| Seviye | Günlük alarm | Doğru alarm oranı | Yakalanan olay | Yakalanan tutar | Günlük yanlış alarm |
| --- | ---: | ---: | ---: | ---: | ---: |
| Eski kurallar | 421,5 | %32,0 | %51,4 | %91,1 | 286,4 |
| Kırmızı | 102,2 | %83,4 | %41,3 | %87,0 | 17,0 |
| Turuncu | 101,9 | %41,1 | %26,3 | %21,0 | 60,0 |
| Sarı | 95,3 | %29,6 | %19,0 | %1,0 | 67,1 |
| **Bekletilenler (kırmızı + turuncu)** | **204,1** | **%62,3** | **%57,1** | **%94,3** | **77,0** |
| Bütün seviyeler | 299,4 | %51,9 | %72,3 | %95,0 | 144,1 |

- **Bekletilen işlemler dolandırıcılık tutarının %94,3'ünü kapsıyor.** Eski kurallar iki katından fazla alarmla %91,1'ini yakalıyordu ve parayı durdurmuyordu.
- **Sarı seviyeyi bekletmemek bilinçli bir tercih.** Olayların %19'u, tutarın ise yalnızca %1'i bu seviyede. Günde 67 meşru müşteriyi bekletmek bu tutarı karşılamaz.
- **Olayların %27,7'si hiçbir seviyeye girmiyor.** Bu olaylar tutarın %5'ini oluşturuyor ve haftalık yeşil örneklem kontrolüyle izleniyor.

Aynı olay hem kırmızı hem turuncu seviyede alarm üretebildiği için seviyelerin olay ve tutar oranları toplandığında alt toplamı aşar.

**Testin sınırı:** Veri setinde cihaz bilgisi yok; K1-2 kuralının payı ölçülemedi. Bu kural, doğrulamayla kapanacak turuncu alarmların bir bölümünü analiste taşır. Etkisi pilotun ilk iki haftasında ölçülecek.

Test kodu ve verisi: [04-karar-testi](04-karar-testi/)

## 2. Karar tablosu 2: Vakanın sonucu

Analist önce müşteriyi kayıtlı numarasından arar, sonra tabloyu uygular.

| Kural | Müşteriye ulaşıldı | İşlemi kendisi yaptığını söylüyor | Ek risk işareti | Karar | Yapılacak iş |
| --- | --- | --- | --- | --- | --- |
| K2-1 | Evet | Evet | Yok | **Temiz** | Bekleme kaldırılır, işlem tamamlanır |
| K2-2 | Evet | Evet | Var | **Kıdemli görüşü** | Vaka kıdemli analiste sorulur, karar görüşe göre verilir |
| K2-3 | Evet | Hayır | — | **Dolandırıcılık** | Bekleyen işlem iptal edilir, hesap kısıtlanır, vaka Uyum'a iletilir |
| K2-4 | Hayır | — | Var | **Kıdemli görüşü** | Vaka kıdemli analiste sorulur; işlem bu sırada bekler |
| K2-5 | Hayır | — | Yok | **Yeniden ara** | 30 dakika arayla en çok 3 deneme; 2 saat dolunca vardiya sorumlusu karar verir |

**Ek risk işaretleri** (biri yeterlidir):
- Son 24 saatte yeni cihaz ya da değişen telefon numarası
- Alıcı hesabın başka bir vakada yer alması
- Müşterinin görüşme sırasında yönlendirildiğini düşündüren ifadeler ("bankadan aradılar", "güvenli hesaba aktarıyorum")

K2-2 kuralı özellikle önemlidir: dolandırıcının ikna ettiği müşteri işlemi **gerçekten kendisi yapar** ve onaylar. Yalnızca "Siz mi yaptınız?" sorusuna dayanan bir süreç bu vakaları temiz sayardı.

## 3. Karar kodları

Vaka, karar kodu seçilmeden kapatılamaz.

| Kod | Anlamı | Modele etkisi |
| --- | --- | --- |
| T1 | Temiz: müşteri işlemi doğruladı | Yanlış alarm |
| T2 | Temiz: veri ya da sistem hatası | Eğitim verisine alınmaz |
| D1 | Dolandırıcılık: hesap ele geçirilmiş | Doğru alarm |
| D2 | Dolandırıcılık: müşteri kandırılmış | Doğru alarm |
| D3 | Dolandırıcılık: hesap başkasının parasını aktarmak için kullanılıyor | Doğru alarm |

## 4. Tablonun yönetimi

- Sınırları belirleyen işlem sayıları (100 ve 300), tutar sınırı ve süreler ayar ekranından değiştirilir. Değişikliği Risk Müdürü onaylar ve her değişiklik kayda geçer (FR-04).
- Tablo ayda bir kez, karar kodları ve KPI raporuyla birlikte gözden geçirilir.
- Tutarlar veri setinin para birimindedir; canlıya geçmeden önce Risk ekibi TL karşılığını belirler (Künye, A2).
