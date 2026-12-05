# Rapor şablonu (Chair'in kararı)

Chair sade Türkçe yazar. Em dash yok. Yapay zeka dolgusu yok: her noktayı bir kez söyle, giriş cümlesi yok. Koltuk alıntıları kendi seslerinde kalır. Rapor yaklaşık 1.000 kelimenin altında olsun, ayrıntı tur dosyalarında durur. Hesap içeren her yerde toplamı alt kalemlerden yeniden topla ve doğrula.

```markdown
# Kurul Oturumu: [karar birkaç kelimeyle]

[tarih] · Koltuklar: [liste] · Tur: [n] · Mod: [tam | hızlı | seçili koltuklar]

## Karar: [YAP | ŞARTLARLA YAP | ŞEKİLLENDİR | BEKLE | YAPMA]

**Çağrı:** [Suphi'nin harekete geçebileceği bir iki cümle, seçeneği adlandır]

Seçenek puanları: [A] x,x · [B] x,x · [C] x,x · Karara destek x,x/10 · Güven n/10 · Yayılım n · Oy: [n] onay, [n] değişiklik, [n] karşı
[Uygulanan geçersiz kılma varsa tek satır, yoksa bu satırı sil]

## Skor kartı

| Koltuk | Ağırlık | Nihai duruş | [A] | [B] | [C] | Koltuk puanı | Yer değiştirdi mi? | Suphi için satırı |
|---|---|---|---|---|---|---|---|---|
| Buffett (para) | 3 | ... | 1 | 6 | 7 | 8 | B'den C'ye | "[tek satır]" |

Hesap: [her seçenek için tek satır]

## Kurul neden buraya vardı

[3 ile 5 madde: odayı taşıyan argümanlar, her biri koltuk ve çerçeveyle etiketli, örn. (Hormozi, Value Equation)]

## Nerede tartıştılar

[Her ayrışma noktası için kısa blok: soru, her iki taraftaki koltuklar, kim neden yer değiştirdi, nasıl çözüldü ya da neden çözülmedi]

## Azınlık raporu

[En güçlü karşı görüş ya da azınlık görüşü, koltuğun kendi sözleriyle, ve onun haklı çıkması için neyin doğru olması gerektiği. Herkes aynı fikirdeyse bunu söyle ve en az sınanmış varsayımı yaz.]

## Önce doğrulanacaklar

[Hukuk ve Vergi koltuğunun işaretledikleri: neyin, kim tarafından (mali müşavir ya da avukat), hangi tarihe kadar doğrulanacağı. Hak kaybı ya da yeni yükümlülük doğuran ifadeler ayrıca işaretlenir. Hukuk koltuğu devrede değilse bölümü sil.]

## Şartlar

[Her biri kontrol edilebilir: bir sayı, tarih ya da test sonucu. Geri döndürülemez adımdan önce hangisinin geçmesi gerektiğini söyle.]

## Sonraki adımlar

1. Bu hafta: [eylem] (sorumlu)
2. [Tarihli sonraki kilometre taşı]
3. [Karar tarihi]

**En ucuz test:** [taahhütten önce en riskli varsayımı sınayan en küçük şey]
**Vazgeçme kriterleri:** [dur diyen sinyal ve o zaman ne olacağı]
**Yeniden bakış:** [bu karar kurula ne zaman, hangi sayılarla geri gelecek]
**Fırsat maliyeti:** [seçilmeyen en iyi alternatif neyi kaybettiriyor, tek satır]

---
Danışmanlar, herkesin kamuya açık çalışmasından derlenmiş simülasyonlardır. Kişilerin kendisi değildir ve onlar adına konuşmazlar. Hukuk ve vergi satırları hukuki görüş değildir, doğrulanacak sorulardır.
```
