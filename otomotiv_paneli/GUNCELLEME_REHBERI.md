# Otomotiv Paneli: aylık güncelleme rehberi

Pano: https://claude.ai/artifact/8E5BZiX3tGTGvFcKv88EM6 (slug 3a83378a-ff9a-47a2-bd42-fb831cca6809)
Görev: `otomotiv-paneli-aylik-guncelleme` (ayın 6, 18 ve 28'i, 10:00)
Son düzenleme: 6 Aralık 2026

## Neden böyle

Sayfa 6 Aralık 2026'dan beri ay adı içermez. Dönem her CSV'nin `donem` (YYYY-AA) ve `bulten` (ör. "24 Kasım 2026") sütunlarından okunur. Aylık güncellemede **yalnız CSV ve veri kümesi kaydı değişir, sayfa değişmez.** "Bu ay ne değişti" kutusu da kendiliğinden yeniden hesaplanır.

## Kaynaklar ve takvim

| Kaynak | Ne zaman çıkar | Panodaki veri kümeleri | Bülten adresi |
|---|---|---|---|
| ODMD | ayın ilk günleri | ev_tr_motor, ev_tr_marka | odmd.org.tr (aylık pazar bülteni) |
| OSD | ayın ortası | osd_fabrika, osd_kapasite, osd_tip, osd_aylik | osd.org.tr/saved-files/PDF/YYYY/MM/DD/Otomotiv_Sanayii_Uretim_Bulteni-YYYY.MM.pdf |
| ACEA | ayın son haftası | uretici, guc | acea.auto/files/Press_release_car_registrations_<Month>_YYYY.pdf |

## Sütunlar (değiştirme, sıra aynı kalsın)

| CSV | Sütunlar |
|---|---|
| acea_uretici.csv | uretici, grup, grup_satiri, mensei, ay_bu, ay_gecen, yi_bu, yi_gecen, donem, bulten |
| acea_guc.csv | guc_kaynagi, yi_bu, yi_gecen, donem, bulten |
| osd_fabrika.csv | firma, tesis, il, urun_grubu, ay_bu, ay_gecen, yi_bu, yi_gecen, gecen_yil, elektrikli_yi_bu, donem, bulten |
| osd_kapasite.csv | arac_tipi, kapasite_yi_bu, uretim_yi_bu, kapasite_gecen_yil, uretim_gecen_yil, donem, bulten |
| osd_tip.csv | arac_tipi, yi_gecen, yi_bu, donem, bulten |
| osd_aylik.csv | yil, ay, toplam, otomobil (yeni ayı satır olarak ekle, donem sütunu yok) |
| ev_tr_motor.csv | arac, motor_tipi, grup, ay_gecen, ay_bu, yi_gecen, yi_bu, donem, bulten |
| ev_tr_marka.csv | marka, kaynak_ulke, uretim, ay_bu, yi_bu, not, donem, bulten |

Anlamlar: `ay_bu` son ay, `ay_gecen` geçen yılın aynı ayı, `yi_bu` yıl başından son aya, `yi_gecen` geçen yılın aynı dönemi, `gecen_yil` geçen yılın tamamı. Satır adları (firma, tesis, marka, motor tipi, grup) mevcut CSV ile aynı yazılır; yeni satır gerekiyorsa not düş.

## Her kaynak için adımlar

1. Panodaki güncel dönemi oku: veri kümesinin CSV'sinin ilk satırındaki `donem` (yerel kopya `veri/` klasöründe).
2. Kaynağın sitesinde daha yeni bülten var mı bak. Yoksa: "yeni bülten yok" notu, dur.
3. Varsa PDF'i indir ve oku. Rakamları **PDF'ten** al, tahmin etme. Okunamayan rakam varsa o kaynağı güncelleme, notta söyle.
4. CSV'yi aynı sütunlarla yaz; `donem` ve `bulten` yeni değerleri al.
5. **Doğrula** (biri tutmazsa yükleme yapma):
   - ACEA: grup satırlarının (grup_satiri=1) yi_bu toplamı ile acea_guc yi_bu toplamı bültendeki AB+EFTA+BK toplamına eşit ya da en fazla binde 1 farklı.
   - OSD: osd_fabrika yi_bu toplamı = osd_tip yi_bu toplamı = bültendeki toplam üretim. osd_aylik'e eklenen ayın toplamı bültendeki aylık toplamla aynı.
   - OSD geçen yıl: `yi_gecen` ve `ay_gecen` geçen yılın aynı ay bülteninden alınır; firma toplamı bültendeki geçen yıl toplamıyla birebir tutmalı.
   - ODMD: otomobil satırlarının yi_bu toplamı bültendeki otomobil pazarı toplamı.
6. Kopyayı `veri/` klasörüne yaz, eski dosyayı `arsiv/<CSV>_<eskidonem>.csv` olarak sakla.
7. Panoya yükle: `upload_asset` (dönen url), sonra veri kümesi kaydını `update` ile değiştir (ifVersion ile): `source.url` yeni url, `updated.at` şimdi (+03:00), `updated.by` "Claude, <kaynak> <bülten tarihi> bülteni", `description` içindeki dönem metni.
8. Panoyu aç, "Bu ay ne değişti" kutusunun ve ilgili kartın yeni dönemi gösterdiğini kontrol et.

## Kurallar

- Sayfa dosyalarına (files/index.html, ot-temel.js, ot-cizim.js) dokunma. Sütun değişikliği gerekiyorsa dur, Suphi'ye yaz.
- Yıllık kaynaklar (OICA, IEA, SNE, JATO, üretici grupları) bu görevin kapsamı dışında.
- Üretici grupları (8 Aralık 2026 eklendi, `datasets/uretici_dunya`, `arsiv/uretici_dunya.csv`): yılda bir, Şubat sonunda elle. Her grup için yeni yıl satırını şirketin resmi yıl sonu açıklamasından ekle: Toyota üretim Excel'i (Toyota+Lexus), VW faaliyet raporu üretim sayfası (Çin ortaklıkları dahil), BYD HKEX Aralık duyurusu, Tesla 4. çeyrek açıklaması, Stellantis yıllık sonuç (birleşik sevkiyat), GM 10-K (konsolide + Çin ortaklığı bayiye satış), Ford 10-K ya da 4. çeyrek (bölüm toplamı), Hyundai ve Kia yıllık sonuç. Ölçü sütununu değiştirme; bir şirket üretim yayımlamaya başlarsa Suphi'ye sor. Toplamları alt kalemlerden yeniden topla.
  - 8 Aralık 2026 (2): seri 2015-2025 ve 17 gruba genişletildi (ek: Honda, Nissan, Suzuki, Mazda üretim; Renault Grubu, Mercedes-Benz Cars+Vans, Geely Auto, Chery Holding satış; BMW Grubu üretim). Yeni yıl ekleme kaynakları: Honda/Nissan/Suzuki/Mazda Ocak sonu üretim bültenleri, Renault yıllık satış bülteni, BMW ve Mercedes faaliyet raporu, Geely HKEX yıllık sonuç, Chery Holding yıl sonu duyurusu.
  - Her satırın `url` sütunu dolu olmalı (değerin yayımlandığı belge). `kapsam` metni grup içinde birebir aynı kalır; yalnız şirket kapsamı gerçekten değiştiğinde yeni metin yaz (grafik kırılma halkasını metin değişiminden çizer, yanlış metin farkı sahte kırılma üretir).
  - Kurallar: küçük düzeltmede son revize değer; kapsamı değiştiren yeniden düzenlemede ilk yayımlanan değer + kırılma; resmi kaynak yoksa boş. Gruptaki bir şirket boşsa grup toplamı boş.
  - Geçmiş yılı yeniden kurmak gerekirse: `python araclar/birlestir_uretici.py <araştırma_klasörü>` (girdi: temel_2021_2025.csv + japonya/avrupa/abd_stellantis/kore_byd/cin.csv). Revize ve bilinçli boş değerler betikteki DEGER sözlüğünde, gerekçeleriyle.
  - Marka sütunu (8 Aralık 2026): "2025 sıralaması" kartında her grubun rakamına giren markalar, ot-cizim.js içindeki `UMARKA` sabitinde. Kaynak ve kanıtlar `arsiv/uretici_markalar.csv`. Yeni yıl eklenirken listeyi o yılın belgesine göre gözden geçir (satılan/alınan marka, yeni ortaklık). Yalnız belgede açıkça görünen markayı sütuna (d) yaz; emin olunmayanı b alanına ("belgede açık değil") koy. Sayfa dosyası değişikliği olduğu için Suphi onayıyla yapılır.
- Em dash yok. Rakam uydurma yok.
- Görev sonunda `_Sistem/kalp_atisi/otomotiv-paneli-aylik-guncelleme.json` yaz.

## Araçlar

- `araclar/donusum_donemden_bagimsiz.py`: 6 Aralık dönüşümü (bir kez çalıştı, tekrar gerekmez).
- `araclar/acea.py`, `osd.py`: eski elle girilmiş dizilerle CSV üretimi; doğrulama toplamlarının örneği olarak bakılabilir.
