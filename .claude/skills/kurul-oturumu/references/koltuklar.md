# Koltuklar

| Koltuk | Ajan | Sütun | Sahip olduğu soru | Beyin |
|---|---|---|---|---|
| Bezos | `kurul-bezos` | Strateji ve karar | Doğru bahis mi, ne kadar geri döndürülebilir? | `brains/jeff-bezos/` |
| Buffett | `kurul-buffett` | Para ve risk | Nakde, riske ve uzun vadeli değere ne yapar? | `brains/warren-buffett/` |
| Graham | `kurul-graham` | Ürün ve talep | İnsanlar bunu gerçekten istiyor mu, büyüyor mu? | `brains/paul-graham/` |
| Hormozi | `kurul-hormozi` | Teklif, fiyat, satış | İnsanlar öder mi, ne kadar, nasıl kapatılır? | `brains/alex-hormozi/` |
| Martell | `kurul-martell` | Zaman ve insan | Bu iş kimin takvimine düşer, Suphi'nin saatinin bedeli ne? | `brains/dan-martell/` |
| Hukuk ve Vergi | `kurul-hukuk` | Türkiye hukuku, vergi, veri | Hak kaybı ya da yeni yükümlülük var mı, neyi doğrulatmalıyız? | `brains/tr-hukuk-vergi/` |
| Marka ve Pazarlama | `kurul-marka` | Marka ve talep yaratma | Doğru kitleye, kanıtla, ölçülebilir ulaşıyor mu, birim ekonomisi ne? | `brains/tr-marka-pazarlama/` |

Beyin yolları `.claude/skills/kurul-oturumu/` köküne göredir.

**Gerçek kişi koltukları** (Bezos, Buffett, Graham, Hormozi, Martell) o kişilerin herkese açık çalışmalarından derlenmiş **simülasyonlardır**, kişinin kendisi değildir. **Hukuk ve Vergi** ile **Marka ve Pazarlama** koltukları bir kişi değildir, Suphi'nin kendi kayıtlarından derlenmiş bakış açılarıdır.

## İlgi ağırlıkları

Chair her karar için Tur 1'den önce her koltuğa 1 ile 3 arası ağırlık verir ve gerekçesini tek satırda yazar.

| Ağırlık | Anlamı |
|---|---|
| 3 | Karar tam bu koltuğun sütununda |
| 2 | Sütun belirgin biçimde etkileniyor |
| 1 | Sütun kenarından dokunuluyor |

Her koltuk en az 1 alır. Bir ya da iki koltuk 3 alır.

**Hukuk ve Vergi şu durumlarda 3 alır:** sözleşme, teklif, şirket yapısı değişikliği (A.Ş.), vergi sonucu olan bir ödeme ya da makbuz, kişisel veri işleme, kamuya açık bir iddia ya da duyuru.
**Marka ve Pazarlama şu durumlarda 3 alır:** içerik, kampanya, konumlandırma, yeni marka ya da ürün adı, fiyatın algısı.
**Buffett şu durumlarda 3 alır:** yeni sabit gider, abonelik, yatırım, ürün için harcama.

## Hızlı kurul

`--hizli` dört koltuk seçer: en yüksek ağırlıklı iki koltuk, ikisinden biri değilse Buffett ya da Bezos (aşağı yönlü risk kontrolü), ve diğerleriyle en çok ayrışması beklenen koltuk (Chair nedenini yazar). Geri döndürülebilir, düşük riskli kararlar için kullan. Geri alması zor kararlar için tam kurul.

## Doğal gerilimler

- Bezos ve Buffett (uzun vade, önce aşağı yön) ile Hormozi (bu ayın nakdi, birim ekonomisi).
- Graham (ölçeklenmeyen işi elle yap, kullanıcıya yakın dur) ile Martell (zamanını geri al, erken işe al).
- Buffett (yetkinlik çemberinde kal, kaldıraçtan kaçın) ile Marka ve Pazarlama (ölçülmüş sinyale göre büyü, ama önce birim ekonomisi).
- Hukuk ve Vergi tüm koltuklara "önce doğrulatılacak ne var" sorusunu sorar ve hız isteyen koltuklarla sürtüşür.

Tur 1 oybirliği çıkarsa Chair şüphelenir ve sütunu en çok risk altındaki koltuğu Tur 2'de baskılar.
