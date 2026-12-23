# Mevcut Durum Analizi: İade Süreci (Measure)

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0
**Sorgular:** [03-mevcut-durum-analizi.sql](03-mevcut-durum-analizi.sql) · **Dönem:** Ocak–Haziran 2026, 23.864 talep, 222.754 olay

*Veri sentetiktir. Gerçekçi varsayımlarla üretildi; üretim kodu [02-veri/veri_uret.py](02-veri/veri_uret.py) dosyasında.*

## Özet

**Sürenin neredeyse tamamı beklemede geçiyor.** Bir talep ortalama 8,5 gün açık kalıyor, ancak üzerinde yalnızca 48 dakika çalışılıyor. Beklemenin %50'si işyerinin cevabını, %43'ü operasyon kuyruğunu beklemekle geçiyor. Taleplerin %38'inde ise işyerine sormak gerekmiyor olabilir: işyeri bu talepleri neredeyse hiç reddetmiyor ve cevap PayKolay'ın kendi kayıtlarından doğrulanabilir.

## 1. Rapor değerlerinin doğrulanması

| Ölçüt | Rapor | Veri | Sonuç |
| --- | --- | --- | --- |
| Ortalama çözüm süresi | 9 gün | 8,53 gün | Doğrulandı |
| Tekrar arayan müşteri oranı | %45 | %45,7 | Doğrulandı |
| Aylık talep sayısı | yaklaşık 4.000 | 3.977 | Doğrulandı |
| Haksız çıkan iade oranı (denge ölçütü) | yok | %0,63 (21.680 iadede 137) | Başlangıç değeri belirlendi |
| Şikâyetlerde iadenin payı | %38 | – | Bu veriyle doğrulanamıyor; şikâyet kayıtları gerekli |

Medyan 8,0 gün, P90 14,0 gün. Medyan ortalamaya yakın olduğu için sorun birkaç aşırı geciken talep değil, **sürecin geneli yavaş**. Taleplerin yalnızca %4,1'i 3 gün içinde kapanıyor.

## 2. Beklemenin sürece dağılımı

| Beklenen taraf | Önünde beklenen adımlar | Toplam beklemedeki pay |
| --- | --- | --- |
| İşyeri | İşyeri yanıtladı (%28,7), İşyerine hatırlatma yapıldı (%21,4) | **%50,1** |
| Operasyon kuyruğu | Talep incelendi (%29,4), İade onaylandı (%10,1), Talep yeniden incelendi (%2,4), Müşteriye red bildirildi (%1,1) | **%43,0** |
| Finans, müşteri, risk | Bakiyeye yüklendi (%3,4), Müşteri eksik bilgiyi iletti (%2,8), Risk kontrolü (%0,7) | %6,9 |

Hatırlatmayı operasyon yapıyor; ancak öncesindeki ortalama 6 gün işyerinin cevabını beklemekle geçtiği için bu süre işyeri beklemesi olarak sınıflandırıldı.

## 3. İşyeri tipine göre yanıt süresi

| İşyeri tipi | Talep | İşyeri yanıt süresi |
| --- | --- | --- |
| Küçük işletme | 13.875 (%58) | 5,69 gün |
| Zincir | 9.989 (%42) | 2,27 gün |

Küçük işletmeler 2,5 kat daha geç yanıt veriyor.

## 4. İşyeri onayının gerekliliği

| Talep nedeni | Pay | Red oranı |
| --- | --- | --- |
| Başarısız ödeme, bakiyeden düşüldü | %20,8 | %0,8 |
| Çift ödeme | %17,1 | %2,6 |
| Yanlış tutar | %23,1 | %10,4 |
| Ürün iadesi | %39,0 | %15,7 |

İlk iki neden taleplerin **%37,9'u**. İkisi de PayKolay'ın kendi işlem kayıtlarından kontrol edilebilir. Yanlış tutar ve ürün iadesinde red oranı yüksek olduğu için işyerinin görüşü gerekli.

## 5. Çözüm süresinin çağrı merkezine etkisi

| Çözüm süresi | Talep | Tekrar arayan | Toplam tekrar arama |
| --- | --- | --- | --- |
| 0–3 gün | 987 | %12,2 | 133 |
| 3–7 gün | 8.658 | %24,5 | 2.433 |
| 7–14 gün | 11.788 | %57,6 | 10.314 |
| 14 günden uzun | 2.431 | %77,3 | 3.591 |

Altı ayda 16.471 tekrar arama yapıldı (ayda yaklaşık 2.750). Bunların **%84'ü 7 günden uzun süren taleplerden** geliyor. Süre kısaldığında tekrar aramaların da azalması beklenir.

## 6. Analyze aşamasına taşınan sorular

1. Küçük işletmeler neden geç yanıt veriyor? Soru onlara hangi kanaldan ulaşıyor?
2. Talep, ilk inceleme için neden ortalama 2,5 gün kuyrukta bekliyor?
3. Hatırlatma neden ancak 5 gün sonra yapılıyor?
4. Başarısız ve çift ödemelerde bugün neden işyerine soruluyor?
