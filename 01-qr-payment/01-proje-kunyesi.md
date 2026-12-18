# Proje Künyesi: Karekod ile Ödeme

**Kurum:** PayKolay (kurgusal elektronik para kuruluşu) · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0

## 1. Arka plan

PayKolay'ın mobil cüzdan uygulamasının 2 milyon kullanıcısı var. Kullanıcılar uygulamayı para transferi ve fatura ödemesi için kullanıyor, ancak mağazada ödeme yaparken hâlâ banka kartına başvuruyor. Bu durum uygulama içi işlem hacmini sınırlıyor.
**Rekabet durumu:** Büyük bankaların mobil uygulamaları, TCMB'nin TR Karekod standardıyla mağazada karekodla ödemeyi zaten sunuyor. PayKolay kullanıcıları mağazada ödeme yapmak için banka uygulamalarına geçiyor; bakiyeleri PayKolay'da dururken işlem hacmi rakiplere gidiyor. Bu proje, yenilikten çok **rekabet paritesi** sağlamayı amaçlıyor. Farklılaşma, ödeme akışının hızı ve sadeliğinden gelmeli.

## 2. İş hedefi

Mobil uygulama üzerinden yapılan işyeri ödemelerinin hacmini **bir yıl içinde %20 artırmak**.

## 3. Önerilen çözüm

Kullanıcıların mağazada, işyerinin gösterdiği karekodu uygulamayla okutarak bakiyelerinden ödeme yapabilmesi.

## 3a. Çözüm alternatifleri

| Seçenek | Artı | Eksi |
| --- | --- | --- |
| A) Karekod ile ödeme | Kart gerektirmez; ortak TR Karekod standardı sayesinde daha hızlı ve düşük maliyetle devreye alınabilir (varsayım) | Kasada temassız karta göre daha fazla adım |
| B) Bakiyeye bağlı ön ödemeli kart | Kasada tek dokunuşla en hızlı deneyim | Kart programı, basım ve kart kuruluşu anlaşması gerektirir; maliyetli ve uzun |
| C) Hiçbir şey yapmamak | Maliyet yok | Mağaza ödemeleri bankalara gitmeye devam eder |

**Öneri:** İlk sürümde A, yol haritasında B. Karekod akışı, kart deneyimine yaklaşmak için adım sayısını en aza indirecek şekilde tasarlanacak.

## 4. Kapsam

### Kapsam içi
- İşyeri karekodunu uygulama kamerasıyla okutma
- Karekod okunamazsa işyeri kodunu elle girme
- Onay ekranında işyeri adı ve tutarın gösterilmesi
- Biyometrik doğrulama ya da uygulama şifresiyle onay
- Bakiye kontrolü ve yetersiz bakiye uyarısı
- Başarılı ödeme sonrası anlık bildirim
- İşyeri için gün sonu karekodlu ödeme listesi
- 10.000 TL üzeri ödemelerin risk ekibinin incelemesine düşmesi

### Kapsam dışı (ilk sürüm)
- Online alışverişte (e-ticaret) karekodla ödeme
- Kişiden kişiye karekodla para transferi
- Taksitli ödeme ve kredi kullanımı
- Yurt dışındaki işyerlerinde ödeme
- Karekodla yapılan ödemelerin uygulama içinden otomatik iadesi (ilk sürümde iadeler mevcut çağrı merkezi sürecinden yürütülür)
- Karekod ödemelerine özel kampanya, puan ya da para iadesi (cashback) programları
- Statik karekod (işyerinin sabit karekodu, tutarı müşterinin girdiği akış)

## 5. Varsayımlar ve kısıtlar

**Varsayımlar**
- İşyerleri TR Karekod standardına uygun karekod üretebiliyor.
- Kullanıcıların telefon kamerası karekod okuyabiliyor.

**Kısıtlar**
- Çözüm, 6493 sayılı Kanun ve TCMB düzenlemelerine uygun olmalı.
- Müşteri verileri KVKK'ya uygun saklanmalı.
- Ödeme işlemi en fazla 3 saniyede tamamlanmalı.
- Kasada uygulamayı açmaktan ödeme onayına en fazla 2 dokunuş

## 6. Paydaşlar

| Paydaş | Güç | İlgi | Yaklaşım | Projedeki rolü |
| --- | --- | --- | --- | --- |
| Ürün Müdürü (PO) | Yüksek | Yüksek | Yakından yönet | Özelliğin sahibi, öncelikleri belirler |
| Risk ve Uyum ekibi | Yüksek | Yüksek | Yakından yönet | Limit ve kontrol kurallarını belirler, canlıya geçişi onaylar |
| Yazılım ekibi | Yüksek | Yüksek | Yakından yönet | Mobil ve backend geliştirme |
| Genel Müdür | Yüksek | Düşük | Memnun tut | Bütçeyi onaylar |
| Bilgi Güvenliği | Yüksek | Düşük | Memnun tut | Güvenlik gereksinimlerini onaylar |
| TCMB | Yüksek | Düşük | Memnun tut | Düzenleyici kurum; iletişim uyum ekibi üzerinden |
| Uygulama kullanıcıları | Düşük | Yüksek | Bilgilendir | Son kullanıcı; kullanıcı testleriyle görüşleri alınır |
| İşyerleri | Düşük | Yüksek | Bilgilendir | Karekodla ödeme kabul eder |
| Çağrı merkezi | Düşük | Yüksek | Bilgilendir | Kullanıcı sorunlarını karşılar |
| Pazarlama | Düşük | Yüksek | Bilgilendir | Lansmanı yürütür |

## 7. Başarı ölçütleri

| KPI | Hedef |
| --- | --- |
| Uygulama üzerinden işyeri ödeme hacmi | 12 ayda +%20 |
| Karekod işlem başarı oranı | ≥ %98 |
| Ortalama ödeme süresi (okutmadan onaya) | ≤ 3 saniye |
| Karekodla ödeme yapan aktif kullanıcı oranı | Lansmandan 6 ay sonra ≥ %15 |

## 8. Teslimatlar

1. Paydaş görüşme planları
2. Süreç modelleri (BPMN): mevcut ve hedef süreç
3. İş gereksinimleri dokümanı (BRD)
4. Jira'da epic ve user story'ler 
5. Ekran taslakları (wireframe)
6. Gereksinim izlenebilirlik matrisi (RTM)
7. Kullanıcı kabul testi (UAT) senaryoları

## 9. Açık sorular
- Karekodla ödeme için günlük toplam limit ne olacak? *(Risk ve Uyum görüşmesinde netleşecek)*
- Ödeme yalnızca PayKolay bakiyesinden mi yapılacak, yoksa uygulamaya tanımlı banka kartı da ödeme kaynağı olarak seçilebilecek mi? Bakiye yetmezse eksik tutar karttan tamamlanacak mı? *(Ürün Müdürü ve Risk-Uyum ile netleşecek)*

## 10. Kararlar

| Karar | Gerekçe |
| --- | --- |
| İlk sürümde yalnızca dinamik karekod desteklenecek: tutarı satıcı girer, her işlem için tek kullanımlık karekod oluşur | Tutarı müşterinin girmesi, yanlış ya da eksik tutar nedeniyle satıcıyı mağdur edebilir. Dinamik karekod tutarı ve işlemi eşleştirerek bu riski ve dolandırıcılık riskini azaltır, akışı sadeleştirir |
| İlk sürümde karekod, yol haritasında ön ödemeli kart | Kart deneyimi kasada daha hızlı, ancak karekod daha kısa sürede ve daha düşük maliyetle devreye alınabilir. Adım farkı tasarımla azaltılacak |