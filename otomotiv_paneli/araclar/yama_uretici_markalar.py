# 8 Aralik 2026: "2025 siralamasi" kartina "rakama giren markalar" sutunu.
# Neden: okuyan "X markasi bu rakamda var mi?" sorusunu grafikten cevaplayabilsin (ornegin Volvo Geely rakaminda yok).
# Marka listeleri resmi belgelerden (arsiv/uretici_markalar.csv, kaynak_url sutunu). Kesin olanlar sutunda,
# belgede acik olmayanlar yalniz acilir kutuda "belgede acik degil" notuyla.
# Kullanim: python araclar/yama_uretici_markalar.py        -> yerel sayfa dosyalarina uygular (CRLF)
#           python araclar/yama_uretici_markalar.py json   -> canli DB icin degisiklik listesi
import json, sys, io, os

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = os.path.join(KOK, 'sayfa')

HBAR_X_ESKI = 'const x = d3.scaleLinear().domain([0, o.max || d3.max(rows, tot)]).range([lw, W - valw]);'
HBAR_X_YENI = r'''const sw = o.side && W >= (o.side.min || 760) ? Math.round(W * o.side.f) : 0;
  const x = d3.scaleLinear().domain([0, o.max || d3.max(rows, tot)]).range([lw, W - valw - sw]);'''

HBAR_VAL_ESKI = 'g.append("text").attr("class", "val").attr("x", r => x(tot(r)) + 6).attr("y", r => y(o.name(r)) + y.bandwidth() / 2).attr("dy", "0.35em").text(o.val);'
HBAR_VAL_YENI = HBAR_VAL_ESKI + r'''
  /* İsteğe bağlı sağ sütun (o.side): satır başına metin parçaları; sığmazsa önce soluk parça, sonra liste kısaltılır, tamamı açılır kutuda */
  if (sw) {
    const mx = sw - 14;
    g.append("text").attr("class", "lab").attr("x", W - sw + 14).attr("y", r => y(o.name(r)) + y.bandwidth() / 2).attr("dy", "0.35em")
      .each(function (r) {
        const t = d3.select(this), ps = o.side.parts(r);
        ps.forEach((p, i) => t.append("tspan").attr("dx", i ? 14 : null).text(p.t).style("fill", p.muted ? "var(--color-fg-muted)" : "var(--color-fg)").classed("sk", !!p.muted).classed("sl", !!p.list));
        const uz = () => this.getBBox().width > mx;
        if (uz()) t.selectAll("tspan.sk").remove();
        const ls = t.select("tspan.sl"), it = ls.empty() ? [] : ls.text().split(", ");
        let n = 0;
        while (uz() && it.length > 1) { it.pop(); n++; ls.text(it.join(", ") + " ve " + n + " marka daha"); }
        if (uz()) t.selectAll("tspan:not(.sl)").remove();
      })
      .on("pointermove", (ev, r) => tip.show(ev, o.name(r), o.tip(r))).on("pointerleave", tip.hide);
  }'''

ESKI_BAS = '/* Üreticiler: 2025 sıralaması */'
ESKI_SON = '/* Elektrikli: batarya payı yıllara göre */'

YENI_U25 = r'''/* Üreticiler: 2025 sıralaması, sağda rakama giren markalar.
   Marka listeleri şirketlerin resmi belgelerinden (8 Aralık 2026, arsiv/uretici_markalar.csv kaynak_url sütunu).
   d: rakama giren, k: rakama giren kamyon markaları, y: grubun ya da eskiden grubun olup rakamda olmayan,
   n: not, b: belgede açık değil (yalnız açılır kutuda). Yılda bir, veri güncellenirken gözden geçir. */
const UMARKA = {
  "Toyota": {d: "Toyota, Lexus", y: "Daihatsu, Hino (kamyon)", b: "Century ve GR ayrıca sayılmıyor, büyük olasılıkla Toyota içinde"},
  "VW Grubu": {d: "VW, Audi, Škoda, SEAT, Cupra, Porsche, Bentley, Lamborghini, Jetta, VW Ticari Araç", k: "MAN, Scania, International", b: "Ducati (motosiklet)"},
  "Hyundai-Kia": {d: "Hyundai, Genesis, Kia", b: "Çin ortaklığı bültenlerde ayrıca gösterilmiyor"},
  "GM": {d: "Chevrolet, GMC, Buick, Cadillac, Wuling, Baojun", n: "3,80 mn GM'in kendi bayiye satışı, 2,09 mn Çin ortaklıkları (Wuling ve Baojun bu kısımda)"},
  "Stellantis": {d: "Peugeot, Citroën, DS, Opel, Vauxhall, Fiat, Abarth, Lancia, Alfa Romeo, Maserati, Jeep, Ram, Dodge, Chrysler, Leapmotor", y: "Leapmotor'un Çin iç satışı", n: "Leapmotor yalnız Stellantis'in dağıttığı kadarıyla; Tofaş ortaklığı rakamda", b: "Dongfeng ortaklığı"},
  "BYD": {d: "BYD, Denza, Fangchengbao, Yangwang", n: "Ticari araçlar dahil; marka bazında adet yayımlanmıyor"},
  "Ford": {d: "Ford, Lincoln, JMC", n: "Ford markalı ortaklık araçları (Ford Otosan, Changan Ford) dahil"},
  "Suzuki": {d: "Suzuki, Maruti Suzuki", n: "Japonya üretimine başka markalar için yapılan araçlar da giriyor", b: "Bu araçların hangi markalara gittiği"},
  "Honda": {d: "Honda, Acura", n: "Motosiklet hariç", b: "Çin ortaklıklarının yerel markaları"},
  "Geely": {d: "Geely, Lynk & Co, Zeekr", y: "Volvo, Polestar, Lotus, LEVC, Farizon", n: "Rakam borsadaki Geely Automobile'ın; dahil olmayanlar ana holdingin (Zhejiang Geely Holding) altında. Geely Galaxy dahil", b: "Radar"},
  "Nissan": {d: "Nissan, Infiniti", b: "Venucia (Çin)"},
  "Chery": {d: "Chery, Exeed, Jetour, iCAR, Luxeed", n: "Ticari araçlar dahil", b: "Omoda ve Jaecoo ayrıca sayılmıyor, büyük olasılıkla Chery içinde"},
  "BMW Grubu": {d: "BMW, MINI, Rolls-Royce", y: "BMW Motorrad (motosiklet)"},
  "Renault Grubu": {d: "Renault, Dacia, Alpine", y: "Lada (2022'de satıldı)", b: "Çin ortaklıkları"},
  "Mercedes-Benz": {d: "Mercedes-Benz, AMG, Maybach, Vans", y: "smart (Geely ile ortaklık)", n: "Kamyonlar ayrı şirket (Daimler Truck)"},
  "Tesla": {d: "Tesla"},
  "Mazda": {d: "Mazda", n: "Mazda tesislerinde başka markalar için üretilen araçlar hariç", b: "Çin ortaklığı Changan Mazda"}
};
dash.draw("uret25", (el) => {
  if (!OT.st(el, ["uretici_seri"])) return;
  const rows = dash.data("uretici_seri").data.filter(g => g.son != null), C = dash.colors[0], N = OT.L.format(",.0f");
  const mk = r => UMARKA[r.grup] || {};
  OT.hbar(el, rows, {label: "Üretici grupları, 2025, rakama giren markalarla", bh: 28, name: r => r.grup, valw: 118,
    parts: [{v: r => r.son, c: r => r.uretim ? C : "color-mix(in srgb, " + C + " 38%, transparent)"}],
    tip: r => [r.olcu + ": " + N(r.son), "2021'e göre: " + (r.degisim == null ? "yok" : OT.pctc(r.degisim))]
      .concat(r.ilk_yil && r.ilk_yil !== 2021 && r.degisim_ilk != null ? [r.ilk_yil + "'e göre: " + OT.pctc(r.degisim_ilk)] : [], [r.kapsam],
        mk(r).d ? ["Rakama giren: " + mk(r).d] : [], mk(r).k ? ["Kamyon: " + mk(r).k] : [], mk(r).y ? ["Dahil değil: " + mk(r).y] : [],
        mk(r).n ? [mk(r).n] : [], mk(r).b ? ["Belgede açık değil: " + mk(r).b] : []),
    val: r => OT.mk(r.son) + (r.degisim == null ? "" : "  " + OT.pctc(r.degisim)), axis: v => N(v / 1e6),
    side: {f: 0.46, min: 760, parts: r => {
      const m = mk(r); if (!m.d) return [];
      return [{t: m.d, list: true}].concat(m.k ? [{t: "kamyon: " + m.k}] : [], m.y ? [{t: "dahil değil: " + m.y, muted: true}] : []);
    }}});
});

'''

KAYNAK_MARKA = ('<dt>Markalar</dt><dd>Grafikteki marka sütunu, rakamın alındığı belgeye göre o rakama giren markalardır; gri olanlar grubun ya da eskiden grubun olup rakamda olmayanlardır. '
  'Belgede açıkça görünmeyen markalar sütuna yazılmadı, açılır kutuda "belgede açık değil" notuyla durur. Ek marka belgeleri: '
  '<a href="https://annualreport2025.volkswagen-group.com/group-management-report/business-development/deliveries/" target="_blank" rel="noopener">VW teslimatlar</a>, '
  '<a href="https://ml-eu.globenewswire.com/Resource/Download/bab5d058-f457-48ad-885e-072b89be0880" target="_blank" rel="noopener">Stellantis 2025 sonuçları</a>, '
  '<a href="https://www.sec.gov/Archives/edgar/data/1467858/000146785826000013/gm-20251231.htm" target="_blank" rel="noopener">GM 10-K</a>, '
  '<a href="https://www.sec.gov/Archives/edgar/data/37996/000003799626000015/f-20251231.htm" target="_blank" rel="noopener">Ford 10-K</a>, '
  '<a href="https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0327/2026032702644.pdf" target="_blank" rel="noopener">BYD 2025 sonuçları</a>, '
  '<a href="https://global.honda/en/investors/library/form20_f/main/011/teaserItems3/0/linkList/0/link/FY202603__form20f_e_1.pdf" target="_blank" rel="noopener">Honda 20-F</a>, '
  '<a href="https://www.nissan-global.com/EN/COMPANY/BRANDS/" target="_blank" rel="noopener">Nissan markaları</a>, '
  '<a href="https://www.globalsuzuki.com/ir/library/annualreport/pdf/2026/2026.pdf" target="_blank" rel="noopener">Suzuki entegre rapor</a>, '
  '<a href="https://zgh.com/" target="_blank" rel="noopener">Zhejiang Geely Holding</a>, '
  '<a href="https://ml-eu.globenewswire.com/Resource/Download/d297c5b1-497c-4bb8-ba51-4b194690732d" target="_blank" rel="noopener">Renault 2025 sonuçları</a>, '
  '<a href="https://ir.tesla.com/press-release/tesla-fourth-quarter-2025-production-deliveries-deployments" target="_blank" rel="noopener">Tesla 4. çeyrek</a>.</dd>')
KAP_SON = 'Kapsamın değiştiği yıl grafikte içi boş halkayla işaretli ve açılır kutuda yazar.</dd>'

INDEX = [
    ('<div class="ot-card" id="grafik-uretici-25">', '<div class="ot-card" id="grafik-uretici-25" style="grid-column:1/-1">'),
    ('<p class="sub">Milyon araç. Etiket: 2025 adedi ve 2021\'e göre değişim.</p>',
     '<p class="sub">Milyon araç. Etiket: 2025 adedi ve 2021\'e göre değişim. Sağda o rakama giren markalar; gri olanlar grubun ya da eskiden grubun olup rakamda yok. Üzerine gelince tam liste ve notlar görünür.</p>'),
    ('style="opacity:.38"></i>Sevkiyat ya da bayiye satış</li>', 'style="opacity:.38"></i>Sevkiyat ya da satış</li>'),
    ('aria-label="Üretici gruplarının 2025 yıllık dünya adedi ve 2021\'e göre değişim"',
     'aria-label="Üretici gruplarının 2025 yıllık dünya adedi, 2021\'e göre değişim ve rakama giren markalar"'),
    (KAP_SON, KAP_SON + KAYNAK_MARKA),
    # Uzun marka satirlari acilir kutuyu ekrandan tasirmasin: en fazla 440 piksel, kisa satirlar yine tek satir
    ('.ot-tip b{display:block;font-weight:var(--cds-font-weight-medium)}',
     '.ot-tip{white-space:normal;width:max-content;max-width:min(440px,90vw)}\n.ot-tip b{display:block;font-weight:var(--cds-font-weight-medium)}'),
]

def edits():
    s = io.open(os.path.join(S, 'ot-cizim.js'), encoding='utf-8').read()
    a = s.find(ESKI_BAS); b = s.find(ESKI_SON)
    if a < 0 or b < 0 or b < a: sys.exit('uret25 capasi yok')
    return {
        'ot-cizim.js': [(HBAR_X_ESKI, HBAR_X_YENI), (HBAR_VAL_ESKI, HBAR_VAL_YENI), (s[a:b], YENI_U25)],
        'index.html': INDEX,
    }

if __name__ == '__main__':
    P = edits()
    if sys.argv[1:] == ['json']:
        sys.stdout.reconfigure(encoding='utf-8'); print(json.dumps(P, ensure_ascii=False)); sys.exit()
    for fn, eds in P.items():
        p = os.path.join(S, fn); s = io.open(p, encoding='utf-8').read()
        for x, y in eds:
            if s.count(x) != 1: sys.exit('capa %d: %s %s' % (s.count(x), fn, x[:60]))
            s = s.replace(x, y)
        io.open(p, 'w', encoding='utf-8', newline='\r\n').write(s)  # dosyalar CRLF
    print('ok')
