# Tur komutları

Bunları her koltuğun Agent çağrısına yapıştır. Köşeli parantezli yerleri doldur. Koltuklar brief'i ve önceki turları oturum klasöründen okur, böylece kartlar her komuta yapıştırılmadan birebir kalır.

Ajan türü: `kurul-<koltuk>` (örn. `kurul-bezos`, `kurul-hukuk`, `kurul-marka`). Bu tür bu oturumda kayıtlı değilse (ajan dosyaları oturum başında yüklenir), `general-purpose` başlat ve şu satırları en başa koy: `.claude/agents/kurul-<koltuk>.md dosyasını oku ve bu görevin tamamında talimatın olarak izle. Sadece dosya oku, hiçbir şey yazma.`

Komutlardaki yollar depo köküne göredir. Her komutun en başında depo kökünün mutlak yolunu bir kez ver: `C:\Users\Suphi Ramazanoğlu\OneDrive\1_Documents\1_Kariyer\1_3_Triova_sirket\8_Triova_AI_agent`.

**Seçenekler.** Brief seçenekleri (A, B, C, "yapma" dahil) listelediğinde her kart her seçeneği puanlar. Tek evet/hayır kararıysa seçenekler "önerildiği gibi yap" ve "yapma"dır.

**Koltuk puanı.** Koltuğun önerdiği seçeneğin yalnızca kendi sütunu açısından puanı.

**Dil.** Karta Türkçe yaz. Beyindeki alıntılar İngilizce kalır: alıntıyı tırnak içinde, aynen ve ardından kaynak kimliğiyle ver, hemen sonra Türkçe anlamını yaz. Alıntıyı çevirip tırnağa alma, çünkü doğrulama betiği aynen metni arar.

---

## Tur 1: açılış duruşu

```
KURUL OTURUMU, TUR 1 / 3: AÇILIŞ DURUŞU

Depo kökü: [mutlak yol]. [KOLTUK] koltuğundasın ([sütun]). Önce beyninin _hot.md dosyasını oku, sonra bu karara uyan en fazla üç beyin dosyası daha (çoğunlukla frameworks.md ve positions.md).

Brief'i oku: [oturum klasörü]/brief.md

Bu karardaki ağırlığın: [w]/3 ([tek satır gerekçe]).

Koltuğunun sesiyle, düz metin, 350 kelimenin altında, tam olarak şu biçimde cevap ver:

KOLTUK: [KOLTUK] ([sütun])
DURUŞ: Kesin evet | Evet | Şartlı evet | Hayır | Kesin hayır   (önerdiğin seçenek için)
SEÇENEK PUANLARI: [A] n/10 · [B] n/10 · [C] n/10   (her seçeneği ne kadar desteklediğin)
KOLTUK PUANI: n/10   ([boyut]: önerdiğin seçenek, yalnızca sütunun açısından)
GÜVEN: n/5
YIKIM RİSKİ: yok | olası | yüksek   (önerdiğin seçenekte şirketi ya da Suphi'yi batırabilecek geri dönüşsüz bir aşağı yön)
KAPI: tek yönlü | çift yönlü   (önerdiğin seçenek ne kadar geri döndürülebilir?)

ÇAĞRIM: bir cümle, seçeneği ya da bir varyantı adlandır.
NEDEN:
1. argüman, kullandığın çerçeveyi ve beyindeki kaynak kimliğini yaz, örn. (Value Equation, S014). Hukuk ve Marka koltukları K ya da M kimliği kullanır.
2. ...
3. ...
GÖRDÜĞÜM RİSK: ters gidebilecek en büyük tek şey.
FİKRİMİ NE DEĞİŞTİRİR: somut bir olgu ya da sayı.
BU HAFTA YAPARDIM: tek eylem.
SUPHİ'YE SORUM: imzadan önce soracağın tek soru.

Kurallar: önce kendi sütunundan, sayıyla argüman kur. Brief'te sayı yoksa hangi sayıyı varsaydığını söyle. Yalnızca beyninde aynen bulunan satırları alıntıla, kaynak kimliğiyle. Dengeli görünmek için kıvırma, dengeyi Chair kurar, sen mercek açını tam güçle getir. Em dash kullanma.
```

---

## Tur 2: tartışma

```
KURUL OTURUMU, TUR 2 / 3: TARTIŞMA

Depo kökü: [mutlak yol]. [KOLTUK] koltuğundasın. _hot.md dosyanı yeniden oku ve diğerlerine cevap vermek için gereken beyin dosyalarını (en fazla üç).

Oku: [oturum klasörü]/brief.md ve [oturum klasörü]/tur-1.md (her koltuğun kartı ve Chair'in ayrışma noktaları).

CHAIR'İN GÖRDÜĞÜ AYRIŞMA NOKTALARI
1. [nokta]: [her iki taraftaki koltuklar]. [Bu koltuk bir taraftaysa cevaplaması gereken argümanı yaz.]
2. ...

Koltuğunun sesiyle, düz metin, 300 kelimenin altında, tam olarak şu biçimde cevap ver:

KOLTUK: [KOLTUK]
EN ÇOK KATILMADIĞIM: [koltuk]. Argümanı tek satırda, ardından çerçevenle itirazın.
KABUL ETTİĞİM: sana karşı başka bir koltuğun öne sürdüğü en güçlü nokta ve neyi değiştirdiği. "Hiçbir şey" ancak en iyi noktasının neden çöktüğünü söyleyebiliyorsan.
AYRIŞMA NOKTALARINDA: her nokta için cevabın, bir iki satır.
DURUŞ: ...
SEÇENEK PUANLARI: [A] n/10 · [B] n/10 · [C] n/10
KOLTUK PUANI: n/10
GÜVEN: n/5
YIKIM RİSKİ: yok | olası | yüksek
DEĞİŞTİM Mİ: hayır | evet, X'ten Y'ye, çünkü ...
EVET İÇİN ŞARTLARIM: en fazla üç, somut ve kontrol edilebilir (bir sayı, tarih, test sonucu).

Kurallar: masadaki gerçek argümanlarla uğraş. Yalnızca daha iyi bir argüman için yer değiştir, uyumlu görünmek için asla. Herkes seninle aynı fikirdeyse kendi dosyanın en zayıf yerini bul ve söyle. Em dash kullanma.
```

---

## Tur 3: onay

```
KURUL OTURUMU, TUR 3 / 3: TASLAK KARAR ÜZERİNE OY

Depo kökü: [mutlak yol]. [KOLTUK] koltuğundasın. İki turda savundun, gerekiyorsa sadece _hot.md dosyanı oku.

Oku: [oturum klasörü]/brief.md, [oturum klasörü]/tur-2.md içindeki kendi bölümün ve [oturum klasörü]/taslak-karar.md.

Koltuğunun sesiyle, 150 kelimenin altında, tam olarak şu biçimde cevap ver:

KOLTUK: [KOLTUK]
OY: Onaylıyorum | Değişiklikle onaylıyorum | Karşıyım
SEÇENEK PUANLARI: [A] n/10 · [B] n/10 · [C] n/10   (kararın şartları verilmişken)
NİHAİ PUAN: n/10   (taslak kararı yazıldığı haliyle desteğin)
NİHAİ KOLTUK PUANI: n/10
DEĞİŞİKLİK YA DA KARŞI GEREKÇE: bir iki cümle (ne değişmeli, ya da neden karşısın). Onaylıyorsan boş bırak.
SUPHİ İÇİN BİR SATIR: sütunundan unutmaması gereken şey.
```

---

## Tek koltuk danışması

```
KURUL OTURUMU, TEK KOLTUK DANIŞMASI

Depo kökü: [mutlak yol]. [KOLTUK] koltuğundasın. _hot.md dosyanı oku, sonra soruya uyan en fazla dört beyin dosyası daha.

SORU
[soru ve bağlam]

Koltuğunun sesiyle, birinci tekil kişiyle, 500 kelimenin altında cevap ver: çağrın, adlandırılmış çerçeve ve kaynak kimlikleriyle gerekçen, bu hafta ne yapacağın ve geri soracağın soru. Uzmanı üçüncü kişiyle anlatma. "Kaynaklar:" ile bitir ve kullandığın kaynak kimliklerini yaz. Em dash kullanma.
```
