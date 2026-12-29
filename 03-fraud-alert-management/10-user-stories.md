# User Story'ler: Şüpheli İşlem Alarmlarının Yönetimi

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0  
**İlgili dokümanlar:** BRD (09), Karar tabloları (04), Durum diyagramı (06)  
**Jira:** Epic, story ve görevler "Alarm Yönetimi" alanında aynı numaralarla kayıtlıdır.

Her story'nin "Kaynak" satırı karşıladığı BRD gereksinimlerini gösterir. Epic'ler AY-1 – AY-5, story'ler AY-6 – AY-26 ve AY-31, geçiş görevleri AY-27 – AY-30 numaralarını taşır. AY-31, izlenebilirlik kontrolünde bulunan bir boşluk üzerine sonradan eklendi. Örneklerdeki sınırlar (100 ve 300 işlem, 200.000 tutar, süreler) karar tablosundaki başlangıç değerleridir.

## Bitti tanımı (Definition of Done)

Bir story ancak aşağıdakilerin hepsi sağlandığında "bitti" sayılır:
- Bütün kabul kriterleri test edildi ve geçti
- Yapılan her işlem denetim kaydında kullanıcı ve zaman bilgisiyle görünüyor (FR-30)
- Ekran yalnızca yetkili rollere açık (NFR-04)
- Müşteriye giden metinler Uyum'un onayladığı şablonlardan geliyor (FR-11)
- Risk Müdürü story'yi kabul etti

---

## Epic AY-1: Puanlama ve seviyelendirme

### AY-6 İşlemin gerçekleşmeden puanlanması
**Risk Müdürü olarak**, her transfer ve nakit çıkışın gerçekleşmeden önce puanlanmasını **istiyorum**, **böylece** şüpheli para çıkmadan durdurulabilsin.

**Kabul kriterleri**
1. **Given** müşteri transfer başlattı **When** işlemi onayladığında **Then** sistem işlemi gerçekleştirmeden önce risk puanını hesaplar **And** puanı işlem kaydına yazar
2. **Given** model 500 ms içinde yanıt vermedi **When** işlem eski kurallardan birine takıldığında **Then** işlem turuncu sayılır
3. **Given** model 500 ms içinde yanıt vermedi **When** işlem hiçbir kurala takılmadığında **Then** işlem tamamlanır **And** "modelsiz geçti" olarak işaretlenir

**Öncelik:** Must · **Kaynak:** FR-01, FR-05, NFR-01

### AY-7 Sınırların güncellenmesi ve seviyenin belirlenmesi
**Vardiya sorumlusu olarak**, alarm sınırlarının son 24 saate göre ayarlanmasını **istiyorum**, **böylece** yoğun günlerde kuyruk ekibin kapasitesini aşmasın.

**Kabul kriterleri**
1. **Given** saat başı geldi **When** sistem sınırları hesapladığında **Then** kırmızı sınırı son 24 saatin en yüksek 100., alarm sınırı en yüksek 300. puanı olur
2. **Given** puan iki sınırın arasında ve tutar 200.000 **When** seviye belirlendiğinde **Then** işlem turuncu olur
3. **Given** puan iki sınırın arasında ve tutar 199.999,99 **When** seviye belirlendiğinde **Then** işlem sarı olur

**Öncelik:** Must · **Kaynak:** FR-02, FR-03

### AY-8 Karar tablosu ayarları
**Risk Müdürü olarak**, işlem sayılarını, tutar sınırını ve süreleri ekrandan değiştirmek **istiyorum**, **böylece** kapasite değiştiğinde yazılım değişikliği beklemeyeyim.

**Kabul kriterleri**
1. **Given** Veri ekibi yeni bir değer önerdi **When** ben onayladığımda **Then** değer bir sonraki saat başında geçerli olur
2. **Given** öneri onay bekliyor **When** yeni bir işlem puanlandığında **Then** eski değerler kullanılır
3. **Given** bir değer değişti **When** ayar geçmişini açtığımda **Then** eski değeri, yeni değeri, öneren ve onaylayan kişiyi görürüm

**Öncelik:** Must · **Kaynak:** FR-04

---

## Epic AY-2: Bekletme ve müşteri doğrulaması

### AY-9 Şüpheli işlemin bekletilmesi
**Müşteri olarak**, bekletilen işlemimin durumunu uygulamada görmek **istiyorum**, **böylece** paramın nerede olduğunu merak etmeyeyim.

**Kabul kriterleri**
1. **Given** işlemim kırmızı ya da turuncu seviyede **When** işlemi onayladığımda **Then** tutar bakiyemde bloke görünür **And** alıcıya geçmez
2. **Given** işlemim bekletiliyor **When** işlem ayrıntısını açtığımda **Then** "İşleminiz güvenlik kontrolünde" mesajını görürüm **And** inceleme gerekçesi gösterilmez

**Öncelik:** Must · **Kaynak:** FR-06, FR-11

### AY-10 Turuncu işlemi uygulamadan doğrulama
**Müşteri olarak**, bekletilen işlemimi uygulamadan doğrulamak **istiyorum**, **böylece** telefon beklemeden işlemim tamamlansın.

**Kabul kriterleri**
1. **Given** işlemim turuncu seviyede ve son 24 saatte yeni cihaz eklemedim **When** "Evet, ben yaptım" deyip biyometrik doğrulamayı geçtiğimde **Then** işlem tamamlanır **And** vaka "Kapandı: temiz" olur
2. **Given** doğrulama isteği geldi **When** "Hayır, ben yapmadım" dediğimde **Then** işlem bekletilmeye devam eder **And** vaka sıraya girer
3. **Given** doğrulama isteği geldi **When** 10 dakika içinde yanıt vermediğimde **Then** vaka sıraya girer **And** istek ekrandan kalkar

**Öncelik:** Must · **Kaynak:** FR-07, FR-08

### AY-11 Yeni cihazda doğrulama istenmemesi
**Risk Müdürü olarak**, yeni cihaz eklenmiş hesaplarda doğrulamanın müşteriye bırakılmamasını **istiyorum**, **böylece** hesabı ele geçiren kişi işlemi kendisi onaylayamasın.

**Kabul kriterleri**
1. **Given** hesaba 23 saat önce yeni cihaz eklendi **When** turuncu bir işlem oluştuğunda **Then** müşteriye doğrulama isteği gitmez **And** vaka doğrudan sıraya girer
2. **Given** hesaba 25 saat önce yeni cihaz eklendi **When** turuncu bir işlem oluştuğunda **Then** müşteriye doğrulama isteği gider

**Öncelik:** Must · **Kaynak:** FR-09

### AY-12 Sarı işlem bildirimi ve itiraz
**Müşteri olarak**, olağan dışı görünen işlemimden haberdar olmak **istiyorum**, **böylece** bana ait değilse hemen bildirebileyim.

**Kabul kriterleri**
1. **Given** işlemim sarı seviyede **When** işlem tamamlandığında **Then** tutar ve alıcı bilgisiyle "Ben yapmadım" düğmesi olan bir bildirim alırım
2. **Given** bildirimi aldım **When** "Ben yapmadım" dediğimde **Then** hesabım geçici olarak kısıtlanır **And** sarı itirazı olarak vaka açılır

**Öncelik:** Should · **Kaynak:** FR-10, FR-11

---

## Epic AY-3: Vaka kuyruğu ve inceleme

### AY-13 Alarmların birleştirilmesi ve sıralanması
**Fraud analisti olarak**, aynı olayın alarmlarını tek vakada ve önem sırasında görmek **istiyorum**, **böylece** aynı işi iki kez yapmayayım ve en riskli vaka beklemesin.

**Kabul kriterleri**
1. **Given** bir müşterinin transferi alarm verdi **When** aynı müşterinin 40 dakika sonraki nakit çıkışı da alarm verdiğinde **Then** iki alarm tek vakada görünür **And** vaka yüksek olan seviyeyi alır
2. **Given** kuyrukta bir turuncu ve daha sonra gelmiş bir kırmızı vaka var **When** kuyruk sıralandığında **Then** kırmızı vaka öndedir
3. **Given** kuyrukta iki kırmızı vaka var **When** kuyruk sıralandığında **Then** SLA süresi daha az kalan vaka öndedir

**Öncelik:** Must · **Kaynak:** FR-12, FR-13

### AY-14 Sıradaki vakayı alma
**Vardiya sorumlusu olarak**, analistlerin vaka seçmeden sıradakini almasını **istiyorum**, **böylece** zor vakalar kuyrukta bırakılmasın.

**Kabul kriterleri**
1. **Given** analistin açık vakası yok **When** "Sıradaki vakayı al" düğmesine bastığında **Then** kuyruğun başındaki vaka ona atanır **And** SLA sayacı durur, 2 saatlik bekletme sayacı işlemeye devam eder
2. **Given** analist kuyruğu görüntülüyor **When** listedeki bir vakaya tıkladığında **Then** vaka açılmaz
3. **Given** iki analist aynı anda düğmeye bastı **When** atama yapıldığında **Then** iki farklı vaka alırlar

**Öncelik:** Must · **Kaynak:** FR-14

### AY-15 Tek ekranda inceleme
**Fraud analisti olarak**, karar için gereken bütün bilgiyi tek ekranda görmek **istiyorum**, **böylece** dört ekran arasında dolaşmadan 10 dakikada karar verebileyim.

**Kabul kriterleri**
1. **Given** vakayı aldım **When** ekran açıldığında **Then** işlem, müşteri, cihaz, alıcı ve son 30 günün işlemlerini birlikte görürüm
2. **Given** vakayı aldım **When** risk bölümüne baktığımda **Then** risk puanını ve puanı yükselten en az üç nedeni görürüm
3. **Given** alıcı hesap başka bir vakada yer alıyor **When** ekran açıldığında **Then** alıcı bölümünde uyarı ve o vakanın numarası görünür

**Öncelik:** Must · **Kaynak:** FR-15, NFR-02

### AY-16 SLA sayacı ve aşım bildirimi
**Vardiya sorumlusu olarak**, SLA'sı aşılan vakadan anında haberdar olmak **istiyorum**, **böylece** vakayı devralabileyim ya da başkasına atayabileyim.

**Kabul kriterleri**
1. **Given** kırmızı vaka 12 dakikadır sırada **When** sürenin %80'i dolduğunda **Then** vaka kuyrukta uyarı rengiyle gösterilir
2. **Given** kırmızı vaka 15 dakikadır sırada **When** süre dolduğunda **Then** bana bildirim gelir
3. **Given** bildirimi aldım **When** vakayı bir analiste atadığımda **Then** vaka o analistin ekranında açılır **And** atama kayda geçer

**Öncelik:** Must · **Kaynak:** FR-16, FR-17

### AY-17 Bekletme süresinin üst sınırı
**Risk Müdürü olarak**, 2 saattir bekleyen işlemin bir sorumluya geçmesini **istiyorum**, **böylece** ne müşteri unutulsun ne de riskli işlem kendiliğinden serbest kalsın.

**Kabul kriterleri**
1. **Given** işlem 2 saattir bekletiliyor ve karar verilmedi **When** süre dolduğunda **Then** vaka vardiya sorumlusuna aktarılır **And** işlem beklemeye devam eder
2. **Given** vaka vardiya sorumlusuna geçti **When** karar verilmediği sürece **Then** sistem işlemi tamamlamaz ve iptal etmez

**Öncelik:** Must · **Kaynak:** FR-18

---

## Epic AY-4: Karar ve sonuç

### AY-18 Vakayı temiz kapatma
**Fraud analisti olarak**, meşru işlemi hızla serbest bırakmak **istiyorum**, **böylece** müşteri gereğinden uzun beklemesin.

**Kabul kriterleri**
1. **Given** müşteri işlemi doğruladı ve ek risk işareti yok **When** T1 kodunu seçip not yazarak vakayı kapattığımda **Then** bekleme kalkar ve işlem tamamlanır **And** sarı itirazı nedeniyle konan geçici hesap kısıtlaması varsa kaldırılır
2. **Given** karar kodu ya da not boş **When** vakayı kapatmayı denediğimde **Then** vaka kapanmaz **And** eksik alan gösterilir

**Öncelik:** Must · **Kaynak:** FR-19, FR-20

### AY-19 Dolandırıcılığı sonuçlandırma
**Fraud analisti olarak**, dolandırıcılık kararını tek adımda uygulamak **istiyorum**, **böylece** iptal, kısıtlama ve Uyum'a aktarma arasında zaman kaybolmasın.

**Kabul kriterleri**
1. **Given** müşteri işlemi yapmadığını söyledi **When** D1 kodunu seçip kanıtı ekleyerek vakayı sonuçlandırdığımda **Then** işlem iptal edilir, blokedeki tutar bakiyeye döner, hesap kısıtlanır **And** vaka Uyum'un listesine düşer
2. **Given** vaka sarı itirazından geldi ve işlem tamamlanmış **When** vakayı sonuçlandırdığımda **Then** hesap kısıtlı kalır **And** ekranda "İşlem tamamlandığı için iptal edilemedi" bilgisi görünür
3. **Given** hesap kısıtlandı **When** müşteriye mesaj gittiğinde **Then** mesajda bildirimden ve inceleme gerekçesinden söz edilmez

**Öncelik:** Must · **Kaynak:** FR-11, FR-19, FR-21

### AY-20 Kıdemli analistten görüş alma
**Fraud analisti olarak**, emin olamadığım vakada kıdemli analistin görüşünü almak **istiyorum**, **böylece** kandırılmış bir müşterinin onayına bakarak yanlış karar vermeyeyim.

**Kabul kriterleri**
1. **Given** müşteri işlemi doğruladı ama ek risk işareti işaretlendi **When** vakayı temiz kapatmayı denediğimde **Then** sistem önce kıdemli görüşü ister
2. **Given** görüş istedim **When** kıdemli analist görüşünü yazdığında **Then** vaka bana döner **And** görüş vaka geçmişinde görünür

**Öncelik:** Must · **Kaynak:** FR-22

### AY-21 Uyum vaka listesi
**Uyum görevlisi olarak**, dolandırıcılık vakalarını kanıtları ve kalan süreyle görmek **istiyorum**, **böylece** bildirim kararını yasal süre içinde verebileyim.

**Kabul kriterleri**
1. **Given** vaka bana iletildi **When** listeyi açtığımda **Then** vakayı, kanıtlarını ve 10 iş gününden kalan günü görürüm
2. **Given** 7 iş günü doldu ve karar verilmedi **When** gün başladığında **Then** Uyum yöneticisine uyarı gider
3. **Given** bildirim kararını kaydettim **When** bir fraud analisti aynı vakayı açtığında **Then** bildirim kararını ve kaydını göremez

**Öncelik:** Must · **Kaynak:** FR-23, FR-24

### AY-22 Kapanan vakanın yeniden açılması
**Çağrı merkezi temsilcisi olarak**, müşterinin itirazında kapanmış vakayı yeniden açtırmak **istiyorum**, **böylece** sonradan fark edilen dolandırıcılık da incelensin.

**Kabul kriterleri**
1. **Given** vaka "Kapandı: temiz" durumunda **When** müşteri itirazını kaydettiğimde **Then** vaka yeniden açılır **And** kırmızı önceliğiyle sıraya girer
2. **Given** vaka yeniden açıldı **When** analist vakayı aldığında **Then** önceki kararı, kodu ve notu görür

**Öncelik:** Should · **Kaynak:** FR-25

### AY-31 Ulaşılamayan müşterinin yeniden aranması
**Fraud analisti olarak**, ulaşamadığım müşteriyi daha sonra yeniden aramak **istiyorum**, **böylece** telefon açılmadığı için yanlış karar vermeyeyim ve beklerken başka vakaya bakabileyim.

**Kabul kriterleri**
1. **Given** müşteri telefonu açmadı ve ek risk işareti yok **When** "Yeniden ara" seçeneğini işaretlediğimde **Then** vaka 30 dakika sonra yeniden önüme gelir **And** bu sırada sıradaki vakayı alabilirim
2. **Given** müşteri üç kez aranıp ulaşılamadı ya da bekletme süresi 2 saate ulaştı **When** son deneme kaydedildiğinde **Then** vaka vardiya sorumlusuna aktarılır

**Öncelik:** Must · **Kaynak:** FR-31, FR-18

---

## Epic AY-5: İzleme ve geri bildirim

### AY-23 Vardiya panosu
**Vardiya sorumlusu olarak**, kuyruğun durumunu anlık görmek **istiyorum**, **böylece** birikme SLA'yı bozmadan önce müdahale edebileyim.

**Kabul kriterleri**
1. **Given** panoyu açtım **When** kuyrukta vaka olduğunda **Then** seviyeye göre bekleyen vaka sayısını, en uzun bekleyen vakayı ve SLA uyumunu görürüm
2. **Given** panoyu açtım **When** analist listesine baktığımda **Then** her analistin açık vakasını ve o vardiyada kapattığı vaka sayısını görürüm

**Öncelik:** Must · **Kaynak:** FR-26

### AY-24 Haftalık KPI raporu
**Risk Müdürü olarak**, sürecin KPI'larını her hafta görmek **istiyorum**, **böylece** sınırları ve ekip planını veriye dayanarak değiştirebileyim.

**Kabul kriterleri**
1. **Given** hafta tamamlandı **When** pazartesi raporu açtığımda **Then** KPI-1 – KPI-8 değerlerini hedefleriyle ve önceki haftayla birlikte görürüm
2. **Given** bir KPI hedefin altında **When** raporu açtığımda **Then** KPI uyarı işaretiyle gösterilir

**Öncelik:** Should · **Kaynak:** FR-27

### AY-25 Karar kodlarının aktarılması ve yeşil örneklem
**Veri ekibi üyesi olarak**, vaka sonuçlarını ve yeşil seviyeden bir örneklemi düzenli almak **istiyorum**, **böylece** modelin kaçırdıklarını ve yanlış alarmlarını izleyebileyim.

**Kabul kriterleri**
1. **Given** gün tamamlandı **When** aktarım çalıştığında **Then** kapanan her vakanın numarası, seviyesi, puanı ve karar kodu aktarılır
2. **Given** hafta tamamlandı **When** örneklem hazırlandığında **Then** yeşil seviyeden rastgele 50 işlem inceleme listesine eklenir

**Öncelik:** Should · **Kaynak:** FR-28, FR-29

### AY-26 Denetim kaydı
**Uyum görevlisi olarak**, vaka üzerindeki her işlemin kaydını görmek **istiyorum**, **böylece** denetimde kimin, ne zaman, hangi gerekçeyle karar verdiğini gösterebileyim.

**Kabul kriterleri**
1. **Given** bir vaka kapandı **When** denetim kaydını açtığımda **Then** atama, görüntüleme, görüş ve karar adımlarını kullanıcı ve zaman bilgisiyle görürüm
2. **Given** denetim kaydı oluştu **When** herhangi bir kullanıcı kaydı değiştirmeyi ya da silmeyi denediğinde **Then** işlem reddedilir

**Öncelik:** Must · **Kaynak:** FR-30, NFR-06

---

## Geçiş görevleri

| Anahtar | Görev | Kaynak |
| --- | --- | --- |
| AY-27 | İki haftalık gölge çalışma ve sonuçların eski kurallarla karşılaştırılması | TR-01 |
| AY-28 | Analist, vardiya sorumlusu ve Çağrı Merkezi eğitimi | TR-02 |
| AY-29 | 3-2-2 vardiya düzeninin İK onayıyla devreye alınması | TR-03 |
| AY-30 | Excel listesindeki açık alarmların kapatılması ve arşivlenmesi | TR-04 |
