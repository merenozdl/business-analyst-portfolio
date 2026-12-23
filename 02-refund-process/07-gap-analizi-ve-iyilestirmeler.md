# Gap Analizi ve İyileştirme Önerileri: İade Süreci (Improve)

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0
**Girdiler:** [As-is BPMN (04)](04-bpmn-as-is.png), [Kök neden analizi (05)](05-kok-neden-analizi.md), [To-be BPMN (06)](06-bpmn-to-be.png)

## Özet

Beş iyileştirmeyle ortalama çözüm süresinin 8,5 günden **yaklaşık 3,1 güne**, tekrar arama oranının %45,7'den **yaklaşık %16'ya** inmesi bekleniyor. Tekrar arama hedefi (≤%20) tutuyor. Süre hedefi (≤3 gün) 1. aşamada az farkla yakalanamıyor; ödeme kaydını sistemin otomatik kontrol ettiği 2. aşamayla yaklaşık 2,8 güne iniyor. Bu değerler simülasyon tahminidir, pilotla doğrulanmalıdır.

## 1. Gap analizi

| # | Konu | Mevcut durum (as-is) | Hedef durum (to-be) | Doğan ihtiyaç | Boyut |
| --- | --- | --- | --- | --- | --- |
| G1 | Talep girişi | Serbest metin ve e-posta; taleplerin %13'ünde bilgi eksik | Zorunlu alanları olan tek form | Form tasarımı, kanal bazında kullanım | Süreç, teknoloji |
| G2 | Yönlendirme | Bütün talepler aynı kuyrukta | Talep nedenine göre iki ayrı yol | Yönlendirme kuralı | Süreç |
| G3 | Çift ve başarısız ödeme | İşyerine soruluyor, ortalama 4,3 gün bekleniyor | Operasyon ödeme kaydından kontrol ediyor | Operasyonun karekod işlem durumunu görebilmesi | Teknoloji |
| G4 | İşyerine soru | Operasyon incelemesinden sonra, elle (önünde 2,5 gün kuyruk) | Talep açılır açılmaz otomatik bildirim | Bildirim şablonu, işyeri iletişim bilgileri | Teknoloji |
| G5 | Hatırlatma | 5 gün sonra, elle | 1. gün otomatik | Zamanlanmış bildirim | Teknoloji |
| G6 | Yanıt gelmezse | Süre sınırı yok | 2. gün operasyon arar ve karara bağlar | Karar kuralları, işyeriyle süre mutabakatı | Süreç, politika |
| G7 | Bakiyeye yükleme | Günde bir kez, 17:00 | Günde üç kez | Finans çalışma düzeni | Süreç |
| G8 | Müşteri bilgilendirme | Müşteri talebin durumunu göremiyor | Her durum değişikliğinde bildirim | Bildirim metinleri | Teknoloji |
| G9 | Ekip becerisi | Operasyon her talebi aynı şekilde işliyor | Kayıttan kontrol ve karar verme | Eğitim, karar rehberi | İnsan |

Risk kontrolü (1.000 TL üzeri) **değişmiyor**: beklemenin yalnızca %0,7'si, buna karşılık önemli bir güvence.

## 2. İyileştirmelerin beklenen etkisi

Etki, aynı 23.864 talep yeni süreçten geçirilerek simülasyonla tahmin edildi. İyileştirmeler sırayla eklendi ([simulasyon.py](02-veri/simulasyon.py)).

| Adım | Ortalama süre | P90 | Tekrar arama | Operasyon işi (dk/talep) |
| --- | --- | --- | --- | --- |
| Bugün (model) | 8,5 gün | 14,0 | %45,7 | 34 |
| + Çift ve başarısız ödemede PayKolay kaydından kontrol | 6,6 gün | 12,8 | %35,3 | 27 |
| + Zorunlu form ve otomatik yönlendirme | 4,6 gün | 9,1 | %25,0 | 12 |
| + 1. gün hatırlatma, 2. gün karar | 4,0 gün | 7,1 | %20,8 | 16 |
| + Günde üç yükleme | 3,8 gün | 6,9 | %19,7 | 16 |
| + Azalan iş yüküyle kuyruğun yarıya inmesi | **3,1 gün** | 5,9 | **%16,2** | 16 |

**Modelin doğrulanması:** Model mevcut süreç için ortalama 8,48 gün üretiyor; ölçülen değer 8,53 gün.

**En belirsiz varsayım kuyruk süresi.** Talep başına operasyon işi 34 dakikadan 16 dakikaya indiği için kuyruğun yarıya inmesi makul bir beklenti, ancak kesin değil:

| Kuyruk süresi | Değişmezse | Dörtte bir azalırsa | Yarıya inerse | Dörtte bire inerse |
| --- | --- | --- | --- | --- |
| Ortalama çözüm süresi | 3,8 gün | 3,4 gün | 3,1 gün | 2,8 gün |

## 3. Değerlendirilip seçilmeyen seçenek: otomatik onay

İşyeri 2 günde yanıt vermezse iadenin otomatik onaylanması değerlendirildi.

| Otomatik onay sınırı | Ortalama süre | Haksız iade oranı |
| --- | --- | --- |
| **Yok (seçilen)** | 3,1 gün | **%0,6** |
| 100 TL | 2,9 gün | %2,1 |
| 250 TL | 2,7 gün | %4,2 |
| 500 TL | 2,5 gün | %5,4 |

250 TL sınırı süreyi yaklaşık yarım gün kısaltıyor, ama haksız iade oranını yaklaşık 7 katına çıkarıyor. Künyedeki denge ölçütü ("haksız iade artmamalı") bozulduğu için **1. aşamaya alınmadı**. Riski kimin üstleneceği netleşirse Risk ve Uyum ile yeniden değerlendirilebilir.

## 4. Uygulama planı

| Aşama | İçerik | Beklenen süre |
| --- | --- | --- |
| **1. aşama** | G1–G9: form, yönlendirme, kayıttan elle kontrol, otomatik bildirim ve hatırlatma, üç yükleme | yaklaşık 3,1 gün |
| **2. aşama** | Çift ve başarısız ödemede kaydı sistemin otomatik kontrol etmesi | yaklaşık 2,8 gün |
| **Yol haritası** | Uygulama içinden iade talebi; çift ödeme uyarısı | Ölçülmedi |

**Çift ödeme uyarısı (Karekod ile Ödeme projesine öneri):** Kullanıcı kısa süre içinde aynı işyerine aynı tutarı ikinci kez öderken "Az önce bu işyerine aynı tutarı ödediniz. Yine de devam edilsin mi?" onayı istenir. Ödeme engellenmez. Böylece hata oluştuktan sonra düzeltilmek yerine baştan önlenir; çift ödeme bugün taleplerin %17'si (ayda yaklaşık 680). Uyarı süresi (ör. 2–3 dakika) gerçek ödeme verisiyle belirlenmeli. Aynı karekodun ikinci kez ödenmesi zaten engelleniyor (Karekod BRD, FR-05).

## 5. Simülasyon varsayımları

- Formla eksik bilgi oranı %4'e iner (bugün %13).
- Otomatik hatırlatma, bugünkü elle hatırlatma kadar etkilidir ve yanıtı geciktirmez.
- Süre dolduğunda operasyonun kararı, işyerinin vereceği kararla aynıdır.
- Haksız iade oranı otomatik onay dışında değişmez. Kayıttan kontrolün bu orana etkisi **ölçülmedi**, pilotta izlenmelidir.
- Durum bildirimlerinin tekrar aramayı ayrıca azaltması hesaba katılmadı.
- Operasyon bugünkü gibi yalnızca iş günlerinde çalışır.
