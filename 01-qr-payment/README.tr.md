[English](README.md) | **Türkçe**

# Karekod ile Ödeme: Mobil Cüzdan için İş Analizi

**Öneri: ilk sürümde mağazada karekodla ödeme devreye alınmalı, ön ödemeli kart yol haritasında tutulmalı.** PayKolay'ın 2 milyon cüzdan kullanıcısı uygulamada bakiye bulunduruyor, ancak mağazada banka kartıyla ödeme yapıyor; ödeme hacmi bankalara gidiyor. Bu proje, özelliği iş probleminden test edilebilir bir backlog'a taşıyor ve şu çıktıları sunuyor: süreç modelleri, 28 fonksiyonel gereksinim, Jira'da 17 user story, 13 wireframe ekranı, izlenebilirlik matrisi ve 18 kabul testi senaryosu.

*PayKolay kurgusal bir elektronik para kuruluşudur.*

![Hedef süreç](03-bpmn-to-be.png)

## İş problemi

Büyük bankalar TCMB'nin TR Karekod standardıyla mağazada karekodla ödemeyi zaten sunuyor. PayKolay kullanıcıları kasada banka uygulamasına geçiyor. Bu yüzden proje **rekabet paritesi** sağlamayı amaçlıyor; farkı daha hızlı ve sade bir ödeme akışı yaratmalı.

**Hedef:** Uygulama üzerinden yapılan mağaza ödemelerinin hacmini **12 ayda %20 artırmak**.

## Çıktılar

| Çıktı | İçerik | Dosya |
| --- | --- | --- |
| Paydaş görüşme planı (Risk ve Uyum) | 10 soru ve yol açtıkları kararlar | [00](00-gorusme-plani-risk-uyum.md) |
| Proje künyesi | Problem, hedef, 3 çözüm alternatifi, kapsam içi/dışı, KPI'lar, kararlar, kabul edilen riskler, açık sorular | [01](01-proje-kunyesi.md) |
| Mevcut ve hedef süreç (BPMN 2.0) | Kulvarlar, karar kapıları, 60 saniyelik zamanlayıcı, hata bitiş olayları | [02](02-bpmn-as-is.png), [03](03-bpmn-to-be.png) |
| Gap analizi | İnsan, süreç ve teknoloji boyutunda 16 boşluk | [04](04-gap-analizi.md) |
| İş gereksinimleri dokümanı (BRD) | 2 iş, 5 paydaş, 28 fonksiyonel, 6 fonksiyonel olmayan ve 3 geçiş gereksinimi, MoSCoW önceliklendirme | [05](05-brd.md) |
| User story'ler | 5 epic, Given/When/Then kabul kriterli 17 story, 3 görev, Bitti tanımı | [06](06-user-stories.md) |
| Wireframe (Figma) | Her biri gereksinimlerine bağlanmış 13 düşük detaylı ekran | [07](images/07-wireframe-genel.png) · [Figma](https://www.figma.com/design/bZGnUikUwFe8GW9V7votIw) |
| İzlenebilirlik matrisi (RTM) | 28 fonksiyonel gereksinimin tamamı kaynağına, Jira story'sine ve UAT senaryosuna; ilgili olanlar süreç adımına ve ekrana bağlı | [08](08-rtm.md) |
| UAT senaryoları | Giriş/çıkış kriterleri, test verisi ve sınır değerlerle 18 senaryo | [09](09-uat-senaryolari.md) |

## Önemli kararlar

- **Yalnızca dinamik karekod.** Statik karekodda tutarı müşteri girer ve işyeri için anlaşmazlık doğar. Her ödeme POS'tan kendi kodunu ve tutarını alır.
- **Önce karekod, sonra kart.** Ön ödemeli kart kasada en hızlı deneyimi verir ama kart programı ve kart kuruluşu anlaşması gerektirir. Karekod akışı, uygulamayı açmaktan onaya en fazla iki dokunuş olacak şekilde tasarlandı.
- **Günlük limiti kullanıcı kendisi belirler,** Risk ve Uyum'un belirlediği üst sınırı aşmadan. Limit değişikliği biyometrik doğrulama ya da şifreyle onaylanır ve anında geçerli olur. Anında değişikliğin riski kabul edildi; bildirim (FR-26) ve denetim kaydıyla (FR-25) azaltıldı.
- **10.000 TL üzeri ödemeler sonradan incelenir;** risk ekibi inceler, ödeme kasada bekletilmez.

## İzlenebilirlik matrisiyle bulunan boşluklar

İzlenebilirlik matrisi, dokümanlar arasında altı boşluğu ortaya çıkardı. En belirgin örnek: hedef süreç diyagramında "10.000 TL **ve üzeri**", gereksinimde ise "10.000 TL'nin **üzerinde**" yazıyordu; tam 10.000 TL'lik ödeme iki dokümanda farklı davranıyordu. Diyagram düzeltildi, eksik "vazgeç" yolu ve iki eksik ekran eklendi, tam 10.000 TL için sınır değer testi tanımlandı (UAT-18).

## Wireframe

![Wireframe](images/07-wireframe-genel.png)

## Jira backlog'u

Backlog Jira'da (Scrum) yönetiliyor: 5 epic, 17 story ve 3 görev; anahtarlar dokümanlarla aynı (QR-1 – QR-25). Ekran görüntüsündeki sprint durumu **temsilidir**; yazılım geliştirilmedi.

![Jira panosu](images/jira-board.png)

## Araçlar

draw.io (BPMN 2.0) · Jira (Scrum) · Figma · Markdown ve Git
