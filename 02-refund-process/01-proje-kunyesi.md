# Proje Künyesi: İade Sürecinin İyileştirilmesi

**Kurum:** PayKolay (kurgusal elektronik para kuruluşu) · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.2
**İlgili proje:** [Karekod ile Ödeme](../01-qr-payment/01-proje-kunyesi.md) (uygulama içi iade orada kapsam dışı bırakılmıştı)

## 1. Arka plan

Karekod ile ödeme lansmanından 6 ay sonra karekod işlem hacmi beklendiği gibi arttı. İlk sürümde uygulama içinden iade kapsam dışı bırakılmıştı; bu yüzden karekod ödemelerine ait iade ve itiraz talepleri çağrı merkezi üzerinden, elle yürütülüyor.

Bugünkü akış: müşteri çağrı merkezini arar, temsilci talebi kaydeder ve e-postayla operasyon ekibine iletir. Operasyon ekibi işyerine ulaşıp iadeyi onaylatır, onay gelince tutarı müşterinin bakiyesine geri yükler. Süreç üç ekip ve işyeri arasında el değiştiriyor; müşteri arada talebinin durumunu göremiyor.

## 2. Problem tanımı

Son 6 ayda karekod ödemeleri için açılan iade ve itiraz taleplerinin çözülmesi **ortalama 9 gün** sürüyor ve müşterilerin **%45'i** aynı talep için çağrı merkezini birden fazla kez arıyor. Bu durum çağrı merkezinin yükünü artırıyor ve karekod ödemelerine duyulan güveni zedeliyor: karekodla ilgili şikâyetlerin **%38'i** iade ve itirazlarla ilgili.

*Kaynak:* Sayılar çağrı merkezinin aylık raporundan alındı (ayda yaklaşık 4.000 talep). Süre ve tekrar arama oranı Measure aşamasında talep verisiyle doğrulandı (bkz. [Mevcut Durum Analizi](03-mevcut-durum-analizi.md)). Şikâyet oranı (%38) şikâyet kayıtları olmadığı için doğrulanamadı.

## 3. Hedefler

| Ölçüt | Bugün (ölçülen) | Hedef | Ne zaman |
| --- | --- | --- | --- |
| Ortalama çözüm süresi (talep açılışından kapanışına) | 8,5 gün | ≤ 3 gün | İyileştirmeler devreye girdikten sonraki 3 ayın ortalaması |
| Aynı talep için birden fazla arayan müşteri oranı | %45,7 | ≤ %20 | Aynı dönem |
| **Denge ölçütü:** Sonradan haksız çıkan iade oranı | %0,63 | Artmamalı | Aynı dönem |

**Denge ölçütünün gerekçesi:** Süreyi kısaltmanın en kolay yolu, işyerine sormadan iadeyi hemen yapmaktır; ancak bu, sonradan haksız çıkan iadeleri ve mali kaybı artırır. Denge ölçütü, süre hedefine ulaşılırken iade kalitesinin bozulmadığını izler.

## 4. Kapsam

### Kapsam içi
- Karekod ödemelerine ait iade ve itiraz talepleri: ürün iadesi, yanlış tutar, çift ödeme, ödeme başarısız göründüğü hâlde bakiyeden düşülmesi
- Talebin alınmasından paranın müşterinin bakiyesine geri yüklenmesine kadar olan bütün adımlar
- Çağrı merkezi, operasyon ekibi, işyeri iletişimi ve Risk ve Uyum kontrol adımları
- Müşterinin talebinin durumu hakkında bilgilendirilmesi

### Kapsam dışı
- Kartlı ödemeler ve para transferlerine ait itirazlar
- Dolandırıcılık şüphesi taşıyan vakalar (Şüpheli İşlem Alarm Yönetimi projesinin konusu)
- Müşteri ile işyeri arasındaki ürün anlaşmazlıklarının çözümü (PayKolay yalnızca işyerinin kararını uygular)
- İşyeri sözleşmelerinin değiştirilmesi
- Yeni bir müşteri hizmetleri yazılımı satın alınması (ilk aşamada mevcut araçlarla iyileştirme; uygulama içi iade, yol haritası önerisi olarak sunulacak)

## 5. Yaklaşım: DMAIC

| Aşama | Soru | Çıktı |
| --- | --- | --- |
| Define (Tanımla) | Problem ve hedef ne? | Bu künye |
| Measure (Ölç) | Bugün durum ne? | Sentetik talep verisi ve olay günlüğü, SQL ile mevcut durum analizi |
| Analyze (Analiz et) | Süre nerede ve neden kayboluyor? | As-is BPMN, Pareto, balık kılçığı, 5 Neden |
| Improve (İyileştir) | Nasıl düzeltiriz? | To-be BPMN, gap analizi, iyileştirme önerileri, maliyet-fayda |
| Control (Kontrol et) | İyileşme nasıl kalıcı olur? | KPI'lar, hedef değerler, izleme panosu tanımı |

## 6. Paydaşlar

| Paydaş | Güç | İlgi | Yaklaşım | Projedeki rolü |
| --- | --- | --- | --- | --- |
| Operasyon Müdürü | Yüksek | Yüksek | Yakından yönet | Proje sponsoru ve iade sürecinin sahibi |
| Operasyon (iade) ekibi | Düşük | Yüksek | Yakından yönet | Süreci bugün yürütüyor; adımları ve sorunları en iyi o biliyor |
| Çağrı merkezi ekip lideri | Orta | Yüksek | Yakından yönet | Talepleri alıyor, tekrar aramaları karşılıyor |
| Risk ve Uyum | Yüksek | Orta | Memnun tut | Mevzuattaki süreleri ve iade kontrollerini belirler |
| Finans ve Muhasebe | Orta | Orta | Bilgilendir | İade tutarlarının mutabakatı |
| İşyeri İlişkileri | Orta | Orta | Bilgilendir | İşyerleriyle iletişim, işyeri yanıt süreleri |
| Ürün Müdürü | Yüksek | Orta | Memnun tut | Uygulama içi iade özelliğinin yol haritası |
| Yazılım ekibi | Orta | Düşük | Bilgilendir | Gerekecek sistem değişiklikleri |
| Müşteriler ve işyerleri | Düşük | Yüksek | Bilgilendir | Sürecin son kullanıcıları |

## 7. Varsayımlar ve kısıtlar

**Varsayımlar**
- İade, işyerinin onayıyla yapılır; işyeri reddederse müşteri itiraz edebilir.
- İade tutarı müşterinin PayKolay bakiyesine geri yüklenir.
- Analiz için kullanılan talep verisi sentetiktir; gerçekçi varsayımlarla üretilmiştir ve üretim kodu repodadır.

**Kısıtlar**
- İlk aşamada yeni yazılım satın alınmayacak; iyileştirmeler mevcut araçlar ve süreç değişiklikleriyle yapılacak.
- Mevzuattaki itiraz ve iade süreleri aşılamaz.
- Müşteri verileri KVKK'ya uygun işlenmeli.

## 8. Teslimatlar

1. Proje künyesi (bu doküman)
2. Sentetik veri seti ve üretim kodu
3. SQL ile mevcut durum analizi
4. As-is süreç modeli (BPMN)
5. Kök neden analizi
6. To-be süreç modeli (BPMN)
7. Gap analizi ve iyileştirme önerileri
8. KPI'lar ve maliyet-fayda analizi
9. Yönetime sunum (8–10 slayt)

## 9. Açık sorular

- Mevzuatta itiraz ve iadenin sonuçlandırılması için tanımlı süreler neler? *(Risk ve Uyum)*
- İşyeri sözleşmelerinde, iade talebine yanıt verme süresi tanımlı mı? *(İşyeri İlişkileri)*
- Düşük tutarlı iadelerde işyeri onayı beklenmeden iade yapılabilir mi? Bu riski kim üstlenir? *(Risk ve Uyum, Finans)*

## 10. Kararlar

| Karar | Gerekçe |
| --- | --- |
| Kapsam yalnızca karekod ödemelerine ait iade ve itirazlar | Problem en çok burada görülüyor; karekod lansmanında uygulama içi iade bilerek ertelenmişti. Kartlı ödemelerin itiraz süreci farklı kurallara bağlı |
| Dolandırıcılık vakaları kapsam dışı | Farklı ekip, farklı süreç ve farklı mevzuat; Şüpheli İşlem Alarm Yönetimi projesinde ele alınacak |
| Çift ve başarısız ödemelerde işyerine sorulmayacak, PayKolay'ın ödeme kaydından kontrol edilecek | Taleplerin %37,9'u; işyeri bunları neredeyse hiç reddetmiyor (%0,8 ve %2,6) ve cevap PayKolay'ın kendi kayıtlarında |
| İşyeri 2 gün içinde yanıt vermezse iade otomatik onaylanmayacak, kararı operasyon verecek | 250 TL sınırlı otomatik onay süreyi yalnızca yarım gün kısaltıyor, haksız iade oranını yaklaşık 7 katına çıkarıyor (bkz. [07](07-gap-analizi-ve-iyilestirmeler.md)) |
