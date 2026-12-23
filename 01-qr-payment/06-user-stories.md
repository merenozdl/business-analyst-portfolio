# User Story'ler: Karekod ile Ödeme

**İlgili doküman:** BRD v1.1 (05) · Her story'nin "Kaynak" satırı karşıladığı BRD gereksinimlerini gösterir.
**Öncelik:** Must / Should (MoSCoW)
**Jira:** Story'ler Jira'da "Karekod ile Ödeme" alanında aynı numaralarla takip ediliyor. Epic'ler QR-1 – QR-5 numaralarını taşıyor.

Not: Örneklerdeki tutar ve limit değerleri (ör. üst sınır 20.000 TL) test için seçilmiş örneklerdir; gerçek değerler Risk ve Uyum tarafından belirlenecek (Proje Künyesi, Açık sorular).

## Bitti tanımı (Definition of Done)

Bir story ancak aşağıdakilerin hepsi sağlandığında "bitti" sayılır:
- Bütün kabul kriterleri test edildi ve geçti
- Ödeme akışındaki story'lerde sonuç, işlemlerin %95'inde en fazla 3 saniyede gösteriliyor (NFR-01)
- Uygulamayı açmaktan ödeme onayına en fazla 2 dokunuş gerekiyor (NFR-02)
- Müşteri ve işlem verileri iletimde ve depolamada şifreleniyor (NFR-05)
- Mevzuat ve KVKK açısından Risk ve Uyum'un itirazı yok (NFR-06)
- Ürün Müdürü story'yi kabul etti

---

## Epic E1: Ödemenin başlatılması

### QR-6 Kısayolla kamerayı açma
**Müşteri olarak**, ana ekrandan tek dokunuşla karekod kamerasını açmak **istiyorum**, **böylece** kasada beklemeden ödemeye başlayabileyim.

**Kabul kriterleri**
1. **Given** uygulamaya giriş yapmışım ve ana ekrandayım **When** "Karekodla öde" kısayoluna dokunduğumda **Then** karekod kamerası açılır
2. **Given** uygulamaya henüz kamera izni vermemişim **When** kısayola dokunduğumda **Then** uygulama kamera izni ister **And** izin verirsem kamera açılır

**Öncelik:** Must · **Kaynak:** FR-01, NFR-02

### QR-7 Karekodu okutma
**Müşteri olarak**, POS ekranındaki karekodu okutarak ödemeyi başlatmak **istiyorum**, **böylece** tutarı ya da işyeri bilgisini elle girmek zorunda kalmayayım.

**Kabul kriterleri**
1. **Given** kamera açık **When** POS'ta gösterilen 250 TL'lik dinamik karekodu okuttuğumda **Then** işyeri adı ve 250 TL tutarıyla onay ekranı açılır
2. **Given** kamera açık **When** bir işyerinin sabit (statik) karekodunu okuttuğumda **Then** ödeme başlamaz **And** "Bu karekod türü desteklenmiyor" mesajı görünür
3. **Given** bir karekodla ödemeyi tamamlamışım **When** aynı karekodu tekrar okuttuğumda **Then** "Bu karekodla ödeme zaten yapıldı" mesajı görünür **And** ikinci ödeme başlamaz

**Öncelik:** Must · **Kaynak:** FR-02, FR-04, FR-05

### QR-8 İşlem kodunu elle girme
**Müşteri olarak**, karekod okunamadığında POS ekranındaki işlem kodunu elle girmek **istiyorum**, **böylece** kamera ya da ekrandaki bir sorun yüzünden ödemeden vazgeçmek zorunda kalmayayım.

**Kabul kriterleri**
1. **Given** kamera açık ve karekod okunamıyor **When** "Kodu elle gir" seçeneğine dokunup POS'taki işlem kodunu girdiğimde **Then** okutmadaki gibi işyeri adı ve tutarla onay ekranı açılır
2. **Given** işlem kodunu yanlış girdim **When** kodu gönderdiğimde **Then** "İşlem kodu bulunamadı" mesajı görünür **And** kodu yeniden girebilirim

**Öncelik:** Should · **Kaynak:** FR-03

### QR-9 Okuma hatalarının izlenmesi
**Ürün Müdürü olarak**, başarısız karekod okuma oranını görmek **istiyorum**, **böylece** elle kod girişinin önceliğini veriye dayanarak belirleyebileyim.

**Kabul kriterleri**
1. **Given** bir kullanıcı kamerayı açtı **When** karekodu okutmadan kamerayı kapattığında ya da elle girişe geçtiğinde **Then** deneme "başarısız okuma" olarak kaydedilir
2. **Given** bir tarih aralığı seçtim **When** raporu açtığımda **Then** başarısız okuma oranı (başarısız deneme / toplam deneme) görünür

**Öncelik:** Should · **Kaynak:** FR-27

---

## Epic E2: Onay ve kontroller

### QR-10 Onay ekranı ve biyometrik onay
**Müşteri olarak**, ödemeyi onaylamadan önce işyeri adını ve tutarı görmek ve parmak izi ya da yüz tanımayla onaylamak **istiyorum**, **böylece** yanlış işyerine ya da yanlış tutarı ödemeyeyim ve telefonumu başkası kullanamasın.

**Kabul kriterleri**
1. **Given** onay ekranında "Kafe Ada, 250 TL" görünüyor **When** biyometrik onay verdiğimde **Then** ödeme işleme alınır
2. **Given** cihazımda biyometrik doğrulama yok ya da başarısız oldu **When** "Şifreyle onayla"yı seçip uygulama şifremi doğru girdiğimde **Then** ödeme işleme alınır
3. **Given** onay ekranındayım **When** "Vazgeç"e dokunduğumda **Then** ödeme yapılmaz **And** bakiyem değişmez

**Öncelik:** Must · **Kaynak:** FR-06, FR-07, FR-28

### QR-11 Onay zaman aşımı
**Müşteri olarak**, onay vermediğim bir ödemenin belirli bir süre sonra iptal edilmesini **istiyorum**, **böylece** yarım kalan bir işlem beklemediğim bir anda gerçekleşmesin.

**Kabul kriterleri**
1. **Given** onay ekranı açıldı **When** 60 saniye boyunca onay vermediğimde **Then** işlem iptal edilir **And** "İşlem zaman aşımına uğradı" mesajı görünür **And** bakiyemden para düşülmez
2. **Given** onay ekranı 59 saniyedir açık **When** onay verdiğimde **Then** ödeme işleme alınır

**Öncelik:** Must · **Kaynak:** FR-08

### QR-12 Yetersiz bakiye uyarısı
**Müşteri olarak**, bakiyem yetmediğinde bunu açıkça görmek **istiyorum**, **böylece** kasada başka bir ödeme yöntemine hemen geçebileyim.

**Kabul kriterleri**
1. **Given** bakiyem 100 TL **When** 150 TL'lik ödemeyi onayladığımda **Then** ödeme reddedilir **And** "Bakiyeniz yetersiz" uyarısı görünür **And** bakiyem değişmez
2. **Given** bakiyem 150 TL **When** 150 TL'lik ödemeyi onayladığımda **Then** ödeme gerçekleşir **And** bakiyem 0 TL olur

**Öncelik:** Must · **Kaynak:** FR-09

### QR-13 Günlük limit kontrolü
**Müşteri olarak**, belirlediğim günlük limitin aşılmasının engellenmesini **istiyorum**, **böylece** harcamamı kontrol altında tutabileyim.

**Kabul kriterleri**
1. **Given** günlük limitim 1.000 TL ve bugün 800 TL karekod ödemesi yaptım **When** 300 TL'lik ödemeyi onayladığımda **Then** ödeme reddedilir **And** "Günlük limitiniz aşılıyor. Kalan limit: 200 TL" mesajı görünür
2. **Given** aynı durum **When** 200 TL'lik ödemeyi onayladığımda **Then** ödeme gerçekleşir
3. **Given** dün günlük limitimi doldurdum **When** bugün saat 00:00'dan sonra ödeme yaptığımda **Then** günlük harcamam sıfırdan hesaplanır

**Öncelik:** Must · **Kaynak:** FR-10, FR-11

---

## Epic E3: Ödemenin tamamlanması

### QR-14 Ödemenin kaydedilmesi ve başarı ekranı
**Müşteri olarak**, ödeme tamamlandığında bunu gösteren bir ekran görmek ve bildirim almak **istiyorum**, **böylece** kasiyere ödemenin yapıldığını gösterebileyim.

**Kabul kriterleri**
1. **Given** bakiyem 500 TL **When** 250 TL'lik ödemeyi onayladığımda ve ödeme gerçekleştiğinde **Then** bakiyem 250 TL olur **And** başarı ekranında işyeri adı, 250 TL ve işlem kodu görünür
2. **Given** ödeme gerçekleşti **Then** telefonuma "Kafe Ada'ya 250 TL ödeme yapıldı" bildirimi gelir
3. **Given** ödeme gerçekleşti **Then** ödeme işyeri, tutar, tarih-saat ve işlem koduyla kaydedilir

**Öncelik:** Must · **Kaynak:** FR-12, FR-13, FR-23

### QR-15 Ödeme onayının POS'ta görünmesi
**Kasiyer olarak**, karekod ödemesinin onayını POS ekranında görmek **istiyorum**, **böylece** müşteriye fişi güvenle verebileyim.

**Kabul kriterleri**
1. **Given** POS'ta 250 TL'lik karekod gösteriliyor **When** müşteri ödemeyi tamamladığında **Then** POS ekranında ödeme onayı görünür

**Öncelik:** Must · **Kaynak:** FR-14

### QR-16 Bağlantı kopmasında tutarlılık
**Müşteri olarak**, ödeme sırasında bağlantım koparsa paramın kaybolmamasını ve ödemenin sonucunu öğrenmeyi **istiyorum**, **böylece** yanlışlıkla iki kez ödeme yapmayayım.

**Kabul kriterleri**
1. **Given** ödemeyi onayladım ve bağlantım kesildi **When** bağlantı geri geldiğinde **Then** uygulama işlemin son durumunu (başarılı ya da başarısız) gösterir
2. **Given** tutar bakiyemden düşüldü ama ödeme işyerine iletilemedi **When** işlem başarısız sayıldığında **Then** tutar otomatik olarak bakiyeme geri yüklenir **And** bana bildirim gelir
3. **Given** işlemin sonucu henüz belli değil **When** aynı karekodu tekrar okutmaya çalıştığımda **Then** "Bu işlemin sonucu bekleniyor" mesajı görünür **And** ikinci ödeme başlamaz

**Öncelik:** Must · **Kaynak:** FR-24, FR-05

### QR-17 İşlem geçmişi
**Müşteri olarak**, karekod ödemelerimi işlem geçmişimde görmek **istiyorum**, **böylece** harcamalarımı kontrol edebileyim ve bir sorun olduğunda kanıt gösterebileyim.

**Kabul kriterleri**
1. **Given** bugün biri başarılı, biri reddedilmiş, biri zaman aşımına uğramış üç karekod ödemem var **When** işlem geçmişini açtığımda **Then** üçü de işyeri adı, tutar, tarih-saat ve durumla görünür **And** her biri "Karekod" etiketi taşır

**Öncelik:** Must · **Kaynak:** FR-22

---

## Epic E4: Limit yönetimi

### QR-18 Günlük limiti belirleme
**Müşteri olarak**, günlük karekod limitimi kendim belirlemek **istiyorum**, **böylece** harcamamı istediğim seviyede tutabileyim.

**Kabul kriterleri**
1. **Given** üst sınır 20.000 TL **When** limitimi 5.000 TL yapıp biyometrik onay verdiğimde **Then** yeni limit anında geçerli olur
2. **Given** üst sınır 20.000 TL **When** 25.000 TL girmeye çalıştığımda **Then** "Limit en fazla 20.000 TL olabilir" mesajı görünür **And** limitim değişmez
3. **Given** limit değiştiriyorum **When** doğrulama adımında vazgeçtiğimde **Then** limitim değişmez
4. **Given** hiç limit belirlemedim **When** ödeme yaptığımda **Then** varsayılan limit uygulanır

**Öncelik:** Must · **Kaynak:** FR-15, FR-16, FR-17, FR-18

### QR-19 Limit değişikliğinin kaydı ve bildirimi
**Müşteri olarak**, limitim değiştiğinde haberdar olmak **istiyorum**, **böylece** benim yapmadığım bir değişikliği hemen fark edebileyim.

**Kabul kriterleri**
1. **Given** limitimi 5.000 TL'den 10.000 TL'ye çıkardım **When** değişiklik kaydedildiğinde **Then** telefonuma "Günlük karekod limitiniz 10.000 TL olarak güncellendi" bildirimi gelir
2. **Given** limit değişti **Then** değişiklik eski limit, yeni limit, tarih-saat ve kullanıcı bilgisiyle kaydedilir

**Öncelik:** Must · **Kaynak:** FR-25, FR-26

### QR-20 Üst sınır ve varsayılan limitin yönetimi
**Risk ve Uyum uzmanı olarak**, üst sınırı ve varsayılan limiti bir yönetim ekranından güncellemek **istiyorum**, **böylece** risk politikası değiştiğinde yazılım ekibine bağımlı kalmayayım.

**Kabul kriterleri**
1. **Given** üst sınır 20.000 TL **When** 15.000 TL yapıp kaydettiğimde **Then** yeni üst sınır geçerli olur
2. **Açık soru:** Üst sınır, bazı kullanıcıların mevcut limitinin altına düşürülürse o kullanıcıların limiti ne olacak?

**Öncelik:** Should · **Kaynak:** FR-19

---

## Epic E5: İşyeri ve risk

### QR-21 İşyeri gün sonu listesi
**İşyeri sahibi olarak**, gün sonunda karekodla aldığım ödemelerin listesini görmek **istiyorum**, **böylece** kasa kapanışında hesabı tutturabileyim.

**Kabul kriterleri**
1. **Given** bugün 12 başarılı karekod ödemesi aldım **When** gün sonu listesini açtığımda **Then** 12 ödeme tutar, saat ve işlem koduyla listelenir **And** toplam tutar görünür
2. **Given** bugün reddedilen ya da zaman aşımına uğrayan işlemler oldu **Then** bunlar listede yer almaz

**Öncelik:** Should · **Kaynak:** FR-20

### QR-22 Risk inceleme listesi
**Risk ve Uyum uzmanı olarak**, 10.000 TL üzerindeki karekod ödemelerini bir listede görmek **istiyorum**, **böylece** şüpheli işlemleri sonradan inceleyebileyim.

**Kabul kriterleri**
1. **Given** 12.500 TL'lik bir karekod ödemesi yapıldı **Then** ödeme bekletilmeden gerçekleşir **And** inceleme listesine eklenir
2. **Given** tam 10.000 TL'lik bir karekod ödemesi yapıldı **Then** inceleme listesine eklenmez

**Öncelik:** Must · **Kaynak:** FR-21

---

## Görevler

| ID | Görev | Kaynak |
| --- | --- | --- |
| QR-23 | Canlıya geçişten önce çağrı merkezi ekibine eğitim ver ve karekod sorunları için çözüm prosedürünü hazırla | TR-01 |
| QR-24 | İşyerleri için kısa kullanım rehberini hazırla ve lansmandan önce ilet | TR-02 |
| QR-25 | Risk ve Uyum ile Bilgi Güvenliği'nden canlıya geçiş onayını al | TR-03 |
