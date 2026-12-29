# Gap Analizi: Şüpheli İşlem Alarmlarının Yönetimi

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0  
**İlgili dokümanlar:** BPMN as-is (03), Karar tabloları (04), BPMN to-be (05)

Bu doküman mevcut ve hedef süreci adım adım karşılaştırır. Her boşluk, BRD'deki (09) en az bir gereksinimin kaynağıdır.

| ID | Süreç adımı | Bugün (as-is) | Hedef (to-be) | Boşluk | Boyut | Etki |
| --- | --- | --- | --- | --- | --- | --- |
| G1 | Alarmın üretilmesi | Sabit kurallar; alarmların %32'si doğru | Model puanı; bekletilenlerin %62'si doğru | İşlem gerçekleşmeden puanlayan bir servis yok | Teknoloji | Yüksek |
| G2 | İşlemin zamanlaması | İşlem önce gerçekleşir, alarm sonra gelir | Kırmızı ve turuncu işlem karar verilene kadar bekler | Bekletme özelliği yok | Teknoloji | Yüksek |
| G3 | Alarm sayısı | Sabit sınır; sayı günden güne değişir | Sınır son 24 saate göre ayarlanır | Kapasiteye bağlı sınır yok | Süreç | Yüksek |
| G4 | Önceliklendirme | Geliş sırası | Seviye, ardından SLA'ya kalan süre | Öncelik kuralı yok | Süreç | Yüksek |
| G5 | Müşterinin katılımı | Müşteri yalnızca telefonla aranır | Turuncuda uygulamadan doğrulama, sarıda bildirim | Uygulama içi doğrulama yok | Teknoloji | Yüksek |
| G6 | Hesap ele geçirme riski | Dikkate alınmaz | Yeni cihazda müşteri doğrulaması istenmez | Cihaz bilgisi sürece girmiyor | Süreç | Yüksek |
| G7 | İnceleme ekranı | Dört ayrı ekran, alarm başına 15 dk | Tek ekran, 10 dk | Bilgi bir arada değil | Teknoloji | Yüksek |
| G8 | Aynı olayın alarmları | Transfer ve nakit çıkış ayrı satır | Tek vaka | Olay düzeyinde birleştirme yok | Süreç | Orta |
| G9 | Çalışma saatleri | Hafta içi 09–18; haftanın %27'si | 7/24, üç vardiya | Gece ve hafta sonu boş | İnsan | Yüksek |
| G10 | Süre hedefi | Tanımlı değil | Kırmızı 15 dk, turuncu 30 dk; aşımda vardiya sorumlusu | SLA ve üst kademeye aktarma yok | Süreç | Yüksek |
| G11 | Karar ölçütü | Analistin tecrübesi | Karar tablosu ve kıdemli görüşü | Ortak karar kuralı yok | İnsan | Orta |
| G12 | Karar kaydı | Yazılmaz | Zorunlu karar kodu ve not | Gerekçe ve denetim izi yok | Süreç | Yüksek |
| G13 | Modele geri bildirim | Yok | Karar kodları her gün Veri ekibine aktarılır | Öğrenme döngüsü yok | Teknoloji | Orta |
| G14 | Uyum'a aktarma | E-posta; süre izlenmez | Vaka olarak aktarılır, 10 iş günü sayaçla izlenir | Bildirim süresi görünmüyor | Süreç | Yüksek |
| G15 | Müşteriye bilgi | Analist kendi sözleriyle anlatır | Uyum onaylı mesaj ve konuşma metni | Bildirimin varlığını açık etme riski | İnsan | Yüksek |
| G16 | Performans takibi | Ölçüm yok | Vardiya panosu ve haftalık KPI raporu | Yönetim görünürlüğü yok | Süreç | Orta |

## Öne çıkanlar

- **En kritik ikili G2 ve G3.** İşlem bekletilmeden inceleme zararı önlemez; alarm sayısı kapasiteye bağlanmadan bekletilen işlemler kuyrukta kalır. İkisi birlikte devreye alınmalıdır.
- **G9 yalnızca teknolojiyle kapanmaz.** Kırmızı alarmların yarıdan fazlası 00–08 arasında geliyor; bugün bu saatlerde kimse çalışmıyor.
- **G15 mevzuattan doğar.** Şüpheli işlem bildirimi yapıldığı müşteriye açıklanamaz. Bu nedenle mesajlar serbest metin olarak bırakılmadı.
