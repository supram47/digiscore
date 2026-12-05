---
name: is-arama-motoru
description: Suphi Ramazanoğlu'nun LinkedIn iş arama sürecinin giriş noktası. IA-01 koordinatörünü çağırıp Director/Genel Müdür Yardımcısı ve üstü seviye pozisyonları tarar, CV'ye göre puanlar, Danışma Kurulu dashboard'ının "İş Fırsatları" sekmesine yazar. Kullanıcı "iş ara", "LinkedIn'de pozisyon bul", "iş fırsatlarını güncelle", "/is-arama-motoru" dediğinde veya panelden bekleyen bir arama talebi olduğunda tetiklenir. Otomatik başvuru YAPMAZ.
---

GÖREV: Suphi'nin LinkedIn iş arama sürecini yürüt.

1. Kullanıcı doğrudan bir pozisyon/şehir/ülke belirttiyse onu not al. Belirtmediyse, panelden bekleyen talepleri kontrol edeceğini bil (IA-01 zaten bunu kendi yapıyor).
2. `Agent` tool ile `ia-01-koordinator` ajanını çağır — pozisyon/şehir/ülke bilgisini (varsa) prompt'una geç, yoksa "panelden bekleyen talepleri işle" de.
3. IA-01'in raporunu (bulunan ilan sayısı, en iyi adaylar, harcanan bütçe) kullanıcıya kısaca ilet.
4. Kullanıcı ayrıca istemedikçe başka bir işlem yapma — başvuru, mesaj gönderme gibi adımlar bu sistemin kapsamında değil ve asla otomatik yapılmaz.
