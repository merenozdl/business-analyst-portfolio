# Gap Analizi: Karekod ile Ödeme

As-is ve to-be süreçleri arasındaki farklar ve her farkın doğurduğu ihtiyaç. Son sütundaki her madde, BRD'de bir ya da daha fazla gereksinime dönüşecek.

| # | Konu | Mevcut durum (as-is) | Hedef durum (to-be) | Doğan ihtiyaç |
| --- | --- | --- | --- | --- |
| G1 | Ödeme kaynağı | PayKolay bakiyesi mağazada kullanılamıyor; müşteri banka kartı ya da banka uygulaması kullanıyor | Müşteri PayKolay bakiyesiyle ödüyor | Bakiyeden ödeme altyapısı |
| G2 | Ödemeyi işleyen taraf | Banka | PayKolay sistemi | TR Karekod ile işyeri ödemesi alma entegrasyonu |
| G3 | Ödemeye erişim | Yok | Ana ekrandan tek dokunuşla kamerayı açan kısayol | "Karekodla öde" kısayolu; en fazla 2 dokunuşta onay |
| G4 | Karekod okuma | Yok | POS'taki dinamik karekod okunuyor | Dinamik TR Karekod okuma ve çözümleme |
| G5 | Okuma hatası | Yok | Okunamazsa işlem kodu elle giriliyor | Elle işlem kodu girişi ekranı |
| G6 | Onay | Yok | Biyometrik doğrulama ya da şifreyle onay | Onay ekranı: işyeri adı, tutar, biyometrik onay |
| G7 | Zaman aşımı | Yok | Onay 60 sn içinde gelmezse işlem iptal | Onay zaman aşımı ve iptal mantığı |
| G8 | Bakiye kontrolü | Yok | Yetersiz bakiyede ödeme reddediliyor | Bakiye kontrolü ve yetersiz bakiye uyarısı |
| G9 | Harcama limiti | Yok | Kullanıcının belirlediği günlük limit uygulanıyor | Limit kontrolü; limit ayar ekranı; üst sınır yönetimi |
| G10 | Bildirim | Yok | Ödeme sonrası müşteriye ve işyerine anlık bildirim | Bildirim altyapısı |
| G11 | Risk kontrolü | Yok | 10.000 TL üzeri ödemeler sonradan inceleme listesine düşüyor | Risk ekibi için inceleme listesi |
| G12 | İşyeri raporlama | Yok | İşyeri gün sonunda karekodlu ödemelerini görüyor | Gün sonu ödeme listesi |
| G13 | Müşteri desteği | Çağrı merkezi karekod ödemelerini bilmiyor | Çağrı merkezi karekod ödeme sorunlarını çözebiliyor | Çağrı merkezine eğitim ve sorun çözme prosedürü (geçiş gereksinimi) |
| G14 | Kasiyer deneyimi | Kasiyer PayKolay ile ödeme almayı bilmiyor | Kasiyer müşteriyi karekod ödemesine yönlendirip onayı görebiliyor | İşyerleri için kısa kullanım rehberi; lansman iletişimi |
| G15 | Performans ve kullanılabilirlik | Tanımlı değil | Ödeme en fazla 3 sn, kasada en fazla 2 dokunuş | Fonksiyonel olmayan gereksinimler ve ölçüm yöntemi |
| G16 | Mevzuat ve veri güvenliği | Tanımlı değil | 6493 sayılı Kanun, TCMB düzenlemeleri ve KVKK'ya uyum | Uyum kontrol listesi; Risk ve Uyum ile Bilgi Güvenliği onayı |

**Not:** Karekodla yapılan ödemelerin iadesi ilk sürümün kapsamı dışında. İadeler mevcut çağrı merkezi sürecinden yürütülecek (bkz. Proje Künyesi, Kapsam dışı). Bu sürecin iyileştirilmesi ayrı bir projenin konusu.