# Kök Neden Analizi: İade Süreci (Analyze)

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0
**Girdiler:** [Mevcut durum analizi (03)](03-mevcut-durum-analizi.md), [As-is BPMN (04)](04-bpmn-as-is.png)

## Özet

Gecikmenin iki ana kaynağı var: işyerinin yanıtını beklemek (%50,1) ve ilk inceleme kuyruğu (%29,4). İkisi beklemenin yaklaşık %80'ini oluşturuyor. Altlarındaki ortak kök neden, sürecin **bütün talepleri aynı yoldan geçirmesi**: nedeni ve tutarı ne olursa olsun her talep aynı kuyruğa giriyor ve işyerine soruluyor.

Bu dokümanda her neden iki gruptan birinde: **✓ veriyle doğrulandı** ya da **? varsayım, görüşmeyle doğrulanacak**.

## 1. Pareto: öncelikli bekleme nedenleri

![Pareto](05-pareto.png)

*Grafik [02-veri/pareto.py](02-veri/pareto.py) ile olay günlüğünden üretildi; hesap [SQL dosyasındaki](03-mevcut-durum-analizi.sql) 2. soruyla aynı.*

| Bekleme nedeni | Pay | Birikimli |
| --- | --- | --- |
| İşyeri yanıtını bekleme | %50,1 | %50,1 |
| İlk inceleme kuyruğu | %29,4 | %79,5 |
| Onay / red kuyruğu | %11,2 | %90,7 |
| Toplu yükleme saati | %3,4 | %94,1 |
| Müşteriden eksik bilgi | %2,8 | %96,9 |
| Yeniden inceleme | %2,4 | %99,3 |
| Risk kontrolü | %0,7 | %100 |

**Sonuç:** İyileştirmeler önce ilk iki nedene yönelmeli. Risk kontrolünü kaldırmak süreye en fazla %0,7 etki eder; buna karşılık kontrolü zayıflatır. Bu nedenle risk kontrolü korunmalıdır.

## 2. Balık kılçığı: olası nedenler

![Balık kılçığı](05-balik-kilcigi.png)

## 3. 5 Neden

### Zincir A: İşyeri yanıtının beklenmesi

| | Soru | Cevap | Dayanak |
| --- | --- | --- | --- |
| 1 | Talep neden 8,5 gün sürüyor? | Beklemenin yarısı işyerinin yanıtını beklemekle geçiyor | ✓ Pareto |
| 2 | İşyerinin yanıtı neden bekleniyor? | Her talepte işyerine soruluyor (23.864 / 23.864) | ✓ Olay günlüğü |
| 3 | Neden her talepte soruluyor? | Süreçte tek yol var, talep nedenine göre ayrım yapılmıyor | ✓ As-is BPMN |
| 4 | Neden ayrım yapılmıyor? | Operasyon, ödemenin işyerine ulaşıp ulaşmadığını kendi ekranından göremiyor | ? Operasyon ekibi |
| 5 | Neden göremiyor? | Karekod lansmanında iade kapsam dışı bırakıldı; işlem durumu operasyon ekranına eklenmedi | ? Yazılım ekibi |

**Kök neden A:** Karekodun kendi iade süreci hiç tasarlanmadı. PayKolay'ın elindeki ödeme kaydı sürece bağlı olmadığı için, cevabı bilinen taleplerde bile işyerine soruluyor.

### Zincir B: İlk inceleme kuyruğu (ortalama 2,5 gün)

| | Soru | Cevap | Dayanak |
| --- | --- | --- | --- |
| 1 | Neden kuyrukta bekliyor? | Operasyon gelen talebe hemen yetişemiyor | ✓ Olay günlüğü |
| 2 | Hafta sonu çalışılmadığı için mi? | Yalnızca kısmen. Taleplerin %33'ü hafta sonu geliyor, ama pazartesi gelenler de 2,2 gün bekliyor | ✓ Gün bazında kuyruk (2,2–3,1 gün) |
| 3 | O zaman kuyruk neden her gün var? | Aynı ekip hem yeni talepleri inceliyor hem işyerine soruyor, hatırlatma ve onay yapıyor | ✓ As-is BPMN |
| 4 | Neden bu kadar çok adım aynı ekipte? | Bütün talepler tek sırada, kolay ve zor ayrılmadan işleniyor | ? Operasyon ekibi |
| 5 | Neden ayrılmıyor? | Talep açılırken nedenine göre yönlendiren bir kural ya da form yok | ? Çağrı merkezi, Operasyon |

**Kök neden B:** Talepler girişte sınıflandırılmıyor. Birkaç dakikada kapanabilecek talepler, işyeri yanıtı gerektirenlerle aynı kuyrukta bekliyor.

**Elenen neden:** "Operasyon hafta sonu çalışmıyor" ilk bakışta güçlü bir açıklama. Ancak kuyruk haftanın her günü 2 günün üzerinde olduğu için hafta sonu vardiyası tek başına sorunu çözmez.

## 4. Doğrulanacak varsayımlar

| Varsayım | Kime sorulacak | Yanlış çıkarsa |
| --- | --- | --- |
| Operasyon, karekod işleminin durumunu göremiyor | Operasyon ekibi, Yazılım ekibi | Teknik değişiklik gerekmez; yalnızca kural değişikliği yeterli olur |
| Talepler önceliğe göre sıralanmıyor | Operasyon ekibi | Kuyruğun nedeni kapasite olabilir; iş yükü ölçümü gerekir |
| Küçük işletmede iadeye bakan belli bir kişi yok | İşyeri İlişkileri | Gecikmenin nedeni iletişim kanalı olabilir |
| Sözleşmelerde yanıt süresi tanımlı değil | İşyeri İlişkileri | Tanımlıysa sorun kural değil, takip eksikliği olur |

## 5. Improve aşamasına taşınanlar

| Kök neden | İyileştirme yönü |
| --- | --- |
| A. Ödeme kaydı sürece bağlı değil | Başarısız ve çift ödemelerde (%37,9) işyerine sormadan PayKolay kaydından kontrol |
| B. Talepler girişte sınıflandırılmıyor | Talep açılırken nedenine göre yönlendirme ve zorunlu bilgi formu |
| İşyeri geç yanıt veriyor (küçük işletme 5,7 gün) | Daha erken otomatik hatırlatma; yanıt süresi kuralı |
| Müşteri durumu göremiyor | Her durum değişikliğinde bilgilendirme |
