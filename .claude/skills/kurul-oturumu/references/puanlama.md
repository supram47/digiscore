# Puanlama

Tüm sayılar koltukların kartlarından gelir. Chair hesaplar, kendisi sayı uydurmaz. Çalışan son turun kartlarını kullan (Tur 3 çalıştıysa Tur 3, yoksa Tur 2). Her toplamı alt kalemlerden yeniden hesapla ve doğrula, formülü yazmakla yetinme.

## Seçenek puanları (ana sayı)

Her kart her seçeneği 0 ile 10 arası puanlar. Her seçenek için:

`seçenek puanı = toplam(ağırlık x koltuğun o seçenek puanı) / toplam(ağırlık)`, bir ondalık.

**Önerilen seçenek**, aşağıdaki geçersiz kılmalar elemezse en yüksek seçenek puanlısıdır. Her seçeneğin hesabını tek satırda göster, örneğin: `B (3x6 + 2x7 + 2x8 + 2x6) / 9 = 6,7`.

## Karar bantları (önerilen seçeneğin puanına göre)

| Seçenek puanı | Karar |
|---|---|
| 7,5 ile 10 | YAP |
| 6,0 ile 7,4 | ŞARTLARLA YAP |
| 4,5 ile 5,9 | ŞEKİLLENDİR |
| 4,5 altı | YAPMA |

Uygun düştüğünde iki etiket bandın yerine geçer ve rapor nedenini yazar:

- **BEKLE:** önerilen seçenek iyi ama henüz karşılanmamış bir ön koşula bağlı (test sonucu, nakit, doğrulama). BEKLE her zaman tetikleyiciyi, onu YAP'a çeviren tarihi ve tetikleyici başarısız olursa ne olacağını yazar.
- **YAPMA**, "yapma" seçeneği kendi başına en yüksek puanı alırsa da geçerlidir.

## Karar desteği

Tur 3'ün NİHAİ PUAN'ı her koltuğun taslak kararı olduğu gibi desteklemesidir. Ağırlıklı ortalamasını "Karara destek" olarak yaz. Bu, fikrin iyi olup olmadığını değil, Chair'in planının odayı ne kadar yakaladığını ölçer.

## Geçersiz kılmalar (banttan sonra uygulanır, raporda belirtilir)

1. **Yıkım sınırı.** Önerilen seçenekte `YIKIM RİSKİ: yüksek` ile biten herhangi bir koltuk, kararı o koltuğun onayladığı bir önlem yazılana kadar ŞEKİLLENDİR ile sınırlar. Bir koltuğun yıkım riski, altı hevesli koltuğu geçer.
2. **Tek yönlü kapı sınırı.** Önerilen seçenek tek yönlü kapıysa (Bezos'un çağrısı ya da koltukların çoğunluğu) ve seçenek üzerinde yayılım 4 ya da daha fazlaysa, ŞARTLARLA YAP ile sınırla ve en ucuz testi ön koşul yap.
3. **Doğrulama sınırı.** Hukuk ve Vergi koltuğu "doğrulanmadan geri döndürülemez adım atılamaz" derse, doğrulayacak kişi (mali müşavir ya da avukat) ve tarih kararın ön koşulu olur.
4. **Oybirliği kontrolü.** Tur 1'de her koltuğun en iyi seçeneği aynıysa ve puanları 1 puan içindeyse, Chair en güçlü savunulmamış alternatifi Tur 2'de bir ayrışma noktası yapar ve sütunu en riskte olan koltuklardan onu tam güçle savunmalarını ister.

## Yayılım ve güven

- `yayılım` = önerilen seçenekte en yüksek eksi en düşük koltuk puanı.
- `kurul güveni` = koltukların ortalama güveni x 2, yuvarlanmış, yayılım 5 ya da daha fazlaysa eksi 1. Ölçek 1 ile 10.
- İkisini birlikte raporla. Yayılım 1 olan 7,0 ile yayılım 6 olan 7,0 farklı cevaplardır.

## Sütun skor kartı

Her koltuk için bir sütun: o koltuğun NİHAİ KOLTUK PUANI, yani önerilen seçeneği yalnızca kendi sütunu açısından değerlendirmesi. 4 ve altı olan her sütun için "Sonraki adımlar" içinde adlandırılmış bir çözüm yaz, karar YAP olsa bile.

| Sütun | Boyut etiketi |
|---|---|
| Strateji ve karar (Bezos) | Stratejik uyum ve geri döndürülebilirlik |
| Para ve risk (Buffett) | Aşağı yön ve sermaye verimliliği |
| Ürün ve talep (Graham) | Gerçek talep ve büyüme |
| Teklif, fiyat, satış (Hormozi) | Teklif gücü ve birim ekonomisi |
| Zaman ve insan (Martell) | Takvim ve kapasite |
| Hukuk ve Vergi | Doğrulanmış güvenlik ve hak kaybı riski |
| Marka ve Pazarlama | Kanıtlı erişim ve ölçülebilirlik |
