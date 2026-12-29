# Paydaş Analizi ve RACI: Şüpheli İşlem Alarmlarının Yönetimi

**Kurum:** PayKolay · **Doküman sahibi:** Mehmet Eren Özdil, İş Analisti · **Sürüm:** 1.0  
**İlgili dokümanlar:** Proje Künyesi (01), BPMN to-be (05)

## 1. Paydaş analizi

| Paydaş | Beklentisi | Güç | İlgi | Yaklaşım |
| --- | --- | --- | --- | --- |
| Risk Müdürü (proje sponsoru) | Kaybın azalması, ekip bütçesinin korunması | Yüksek | Yüksek | Yakın yönet: haftalık durum toplantısı |
| Uyum | Mevzuata uygun bildirim, izlenebilir kayıt | Yüksek | Yüksek | Yakın yönet: mesaj metinleri ve bekletme süresi onayı |
| Fraud analistleri | Anlaşılır öncelik, daha az ekran, adil iş dağılımı | Düşük | Yüksek | Bilgilendir ve dahil et: ekran testleri, pilot geri bildirimi |
| Vardiya sorumlusu | Birikmeyi erken görmek, ekibi yönlendirebilmek | Orta | Yüksek | Bilgilendir ve dahil et: pano tasarımı |
| Veri ekibi | Karar sonuçlarının modele geri dönmesi | Orta | Yüksek | Bilgilendir: karar kodu listesi birlikte belirlenir |
| BT | Net gereksinim, gerçekçi takvim | Yüksek | Orta | Memnun tut: puanlama süresi ve entegrasyonlar erken netleşir |
| Çağrı Merkezi | Müşteriye ne söyleyeceğini bilmek | Düşük | Orta | Bilgilendir: onaylı konuşma metni ve eğitim |
| Hukuk ve İK | Bekletme süresi ve vardiya düzeninin uygunluğu | Yüksek | Düşük | Memnun tut: açık sorular için tek oturum |
| Müşteri | İşleminin gecikmemesi, parasının güvende olması | Düşük | Yüksek | Temsil et: Çağrı Merkezi verisi ve kullanılabilirlik testi |

## 2. RACI matrisi

RACI, her işin sorumluluğunu dört role ayırır:

- **R (Responsible):** İşi yapan
- **A (Accountable):** Sonuçtan hesap veren; her satırda yalnızca bir kişi
- **C (Consulted):** İş yapılmadan önce görüşü alınan
- **I (Informed):** Sonuçtan haberdar edilen

| İş | Fraud analisti | Kıdemli analist | Vardiya sorumlusu | Risk Müdürü | Uyum | Veri ekibi | BT | Çağrı Merkezi |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1. Karar tablosunun ve sınırların belirlenmesi | C | C | C | **A** | C | R | I | I |
| 2. İşlemin puanlanması ve seviyelendirilmesi | I | | | I | | **A** | R | |
| 3. Vakanın incelenmesi ve karara bağlanması | R | C | **A** | | | | | I |
| 4. Şüpheli durumda ikinci görüş verilmesi | I | R | **A** | | C | | | |
| 5. SLA aşımında müdahale | I | I | **A/R** | I | | | | |
| 6. İşlemin iptali ve hesabın kısıtlanması | R | C | **A** | I | I | | | I |
| 7. Şüpheli işlem bildirimi (ŞİB) kararı ve gönderimi | | | | | **A/R** | | | |
| 8. Müşteri mesajlarının onaylanması | C | | | C | **A/R** | | I | C |
| 9. Müşteri sorularının yanıtlanması | C | | I | | | | | **A/R** |
| 10. Karar kodlarıyla modelin izlenmesi | C | | | I | | **A/R** | | |
| 11. SLA ve KPI raporu | I | I | R | **A** | I | C | | |
| 12. Denetim kaydının tutulması | | | | I | C | | **A/R** | |

## 3. Matristen çıkan kararlar

- **7. satırda Fraud ekibi yer almıyor.** Bildirimin yapıldığı yalnızca Uyum tarafından bilinir. Analist kanıtı iletir, bildirimin sonucunu görmez. Bu ayrım BRD'de yetki gereksinimi olarak karşılandı (FR-24).
- **3. ve 6. satırlarda hesap veren kişi vardiya sorumlusu.** Analist kararı tek başına verir, ancak gece vardiyasında da kararın bir sahibi bulunur.
- **1. satırda model ekibi sınırları önerir, Risk Müdürü onaylar.** Kaç işlemin bekletileceği teknik değil, iş kararıdır.
