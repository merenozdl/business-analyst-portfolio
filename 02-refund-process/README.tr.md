[English](README.md) | **Türkçe**

# İade Sürecinin İyileştirilmesi: 8,5 günden yaklaşık 3 güne

**Öneri: yeniden tasarlanan süreci 4 haftalık bir pilotla denemek.** PayKolay'da bir iade talebi ortalama 8,5 gün sürüyor, ama bunun yalnızca 48 dakikası gerçek iş. Beş değişiklikle ortalamanın **yaklaşık 3,1 güne**, tekrar arayan müşteri oranının %46'dan **yaklaşık %16'ya** inmesi bekleniyor. Haksız iade oranı artmıyor.

*PayKolay kurgusal bir elektronik para kuruluşudur; veri sentetiktir ve [veri_uret.py](02-veri/veri_uret.py) ile üretilmiştir. İyileşme değerleri simülasyon tahminidir.*

![Bekleme nedenleri](05-pareto.png)

## İş problemi

[Karekod ile ödeme](../01-qr-payment/README.tr.md) lansmanından sonra iadeler telefon ve e-postayla yürütülmeye devam etti. Müşteriler bir haftadan uzun bekliyor, taleplerinin durumunu göremiyor ve tekrar tekrar arıyordu.

**Hedef:** ortalama çözüm süresi en fazla 3 gün, tekrar arayan müşteri oranı en fazla %20. Denge ölçütü: haksız iade oranı (%0,63) artmamalı.

## Yaklaşım: DMAIC

| Aşama | Çıktı | Dosya |
| --- | --- | --- |
| Define | Künye: ölçülebilir problem tanımı, hedefler, denge ölçütü, kapsam | [01](01-proje-kunyesi.md) |
| Measure | 23.864 talep ve 222.754 satırlık olay günlüğü; PostgreSQL ile mevcut durum analizi | [02](02-veri), [03](03-mevcut-durum-analizi.md) · [SQL](03-mevcut-durum-analizi.sql) |
| Analyze | As-is BPMN, Pareto, balık kılçığı, 5 Neden | [04](04-bpmn-as-is.png), [05](05-kok-neden-analizi.md) |
| Improve | To-be BPMN, gap analizi, her iyileştirmenin simülasyonu | [06](06-bpmn-to-be.png), [07](07-gap-analizi-ve-iyilestirmeler.md) · [simülasyon](02-veri/simulasyon.py) |
| Control | Uyarı eşikli KPI'lar, kontrol planı, maliyet-fayda modeli | [08](08-kpi-ve-maliyet-fayda.md) · [Excel](08-maliyet-fayda.xlsx) |
| Sunum | Yönetim için 10 slayt | [09](09-sunum.pdf) |

## Ana bulgular

1. **Sorun iş yükü değil, bekleme.** Beklemenin %50'si işyerinin yanıtını, %29'u ilk inceleme kuyruğunu beklemek.
2. **Taleplerin %38'inde işyerine sormak gerekmeyebilir.** İşyeri başarısız ödeme taleplerinin yalnızca %0,8'ini, çift ödeme taleplerinin %2,6'sını reddediyor. İkisi de PayKolay'ın kendi ödeme kaydından kontrol edilebilir.
3. **İlk akla gelen neden asıl neden değildi.** Operasyon hafta sonu çalışmıyor, ama pazartesi açılan talepler de 2,2 gün bekliyor. Hafta sonu vardiyası tek başına kuyruğu çözmez.

## Beklenen etki

| Eklenen değişiklik | Ortalama gün | Tekrar arayan |
| --- | --- | --- |
| Bugün | 8,5 | %46 |
| + Başarısız ve çift ödemeyi kendi kaydımızdan kontrol | 6,6 | %35 |
| + Zorunlu form ve otomatik yönlendirme | 4,6 | %25 |
| + 1. gün hatırlatma, 2. gün karar | 4,0 | %21 |
| + Günde üç yükleme | 3,8 | %20 |
| + İş yükü azaldıkça kuyruğun yarıya inmesi | **3,1** | **%16** |

1. aşama 3 günlük hedefi kıl payı kaçırıyor. Ödeme kaydını sistemin otomatik kontrol ettiği 2. aşamada tahmin yaklaşık 2,8 güne iniyor.

## Verinin değiştirdiği karar

İlk önerim, işyeri yanıt vermediğinde 250 TL'ye kadar iadelerin otomatik onaylanmasıydı. Simülasyon bunun yalnızca yarım gün kazandırdığını, haksız iadeyi ise %0,6'dan yaklaşık %4,2'ye çıkardığını gösterdi. Denge ölçütü bozulduğu için son tasarımda kararı operasyon veriyor.

## Sınırlar

- Veri sentetik; bulgular gerçek bir şirketin sonucunu değil, yöntemi gösteriyor.
- En belirsiz varsayım kuyruğun yarıya inmesi. Hiç değişmezse ortalama 3,8 günde kalır. Pilot bunu ölçmek için tasarlandı.
- Maliyet-fayda modelindeki birim maliyetler varsayım. Baz senaryo 2,7 ayda geri dönüyor, kötümser senaryoda ilk yıl zarar var.

## Nasıl çalıştırılır?

```bash
cd 02-veri
pip install pandas numpy matplotlib
python veri_uret.py     # üç CSV dosyasını oluşturur
python pareto.py        # Pareto grafiğini çizer
python simulasyon.py    # etki tablolarını yazdırır
```

SQL analizi için PostgreSQL'de `01_tablolar.sql` dosyasını çalıştırın, CSV'leri `isyerleri`, `talepler`, `olay_gunlugu` sırasıyla içe aktarın, sonra `03-mevcut-durum-analizi.sql` dosyasını çalıştırın.

## Araçlar

PostgreSQL · Python (pandas, NumPy, matplotlib) · draw.io (BPMN 2.0) · Excel
