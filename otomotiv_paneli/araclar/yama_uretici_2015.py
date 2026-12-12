# 8 Aralik 2026: Uretici gruplari 2015-2025'e uzatildi, 9 yeni grup eklendi (Honda, Nissan, Suzuki, Mazda,
# Renault, BMW, Mercedes-Benz, Geely, Chery). Grafikte bolge dugmeleri (her gorunumde en fazla 8 cizgi) ve
# kapsam kirilmasi isaretleri. Canli DB'de ayni capalar db_str_replace ile: python araclar/yama_uretici_2015.py json
import json, sys, io

def blok(s, bas, son):
    a = s.find(bas); b = s.find(son, a)
    if a < 0 or b < 0: sys.exit('capa yok: ' + bas[:40])
    return s[a:b]

YENI_CALC = r'''dash.calc("uretici_seri", {
  inputs: ["uretici_dunya"],
  title: "Üretici grupları, yıllık dünya adedi",
  description: "Şirketlerin resmi yıllık açıklamaları; grup başına yıl toplamı (Hyundai ve Kia, 2015-2020 FCA ve PSA toplanır), ölçü (üretim, sevkiyat ya da satış), kapsam değişen yıllar ve 2021'e göre değişim.",
  fn: (u) => {
    const BOLGE = {"Toyota": "Japonya", "Honda": "Japonya", "Nissan": "Japonya", "Suzuki": "Japonya", "Mazda": "Japonya",
      "VW Grubu": "Avrupa", "Stellantis": "Avrupa", "Renault Grubu": "Avrupa", "BMW Grubu": "Avrupa", "Mercedes-Benz": "Avrupa",
      "GM": "ABD", "Ford": "ABD", "Tesla": "ABD", "Hyundai-Kia": "Kore ve Çin", "BYD": "Kore ve Çin", "Geely": "Kore ve Çin", "Chery": "Kore ve Çin"};
    const yrs = [...new Set(u.map(r => +r.yil))].sort((a, b) => a - b), BAZ = 2021;
    return d3.groups(u, r => r.grup).map(([grup, rs]) => {
      let onceki = null;
      const seri = yrs.map(y => {
        /* Grubun bir şirketinin o yıl verisi yoksa (boş satır) grup toplamı da boş kalır: eksik toplam gösterilmez */
        const hepsi = rs.filter(r => +r.yil === y), ys = hepsi.some(r => r.adet === "" || r.adet == null) ? [] : hepsi;
        const kapsam = ys.length ? [...new Set(ys.map(r => r.kapsam))].join("; ") : null;
        const kirilma = kapsam != null && onceki != null && kapsam !== onceki;
        if (kapsam != null) onceki = kapsam;
        return {yil: y, adet: ys.length ? d3.sum(ys, r => +r.adet) : null, kapsam, kirilma, not: ys.map(r => r.not).filter(Boolean).join(" ")};
      });
      const dolu = seri.filter(s => s.adet != null), ilk = dolu[0], son = seri[seri.length - 1], baz = seri.find(s => s.yil === BAZ);
      const sr = rs.filter(r => +r.yil === son.yil), olcu = (sr[0] || rs[rs.length - 1]).olcu;
      return {grup, bolge: BOLGE[grup] || "Diğer", olcu, uretim: olcu === "Üretim", kapsam: son.kapsam || (dolu.length ? dolu[dolu.length - 1].kapsam : ""),
        sirketler: [...new Set(rs.map(r => r.sirket))].join(" + "), seri, son: son.adet, ilk_yil: ilk ? ilk.yil : null,
        degisim: baz && baz.adet != null && son.adet != null ? (son.adet / baz.adet - 1) * 100 : null,
        degisim_ilk: ilk && son.adet != null && ilk.yil !== son.yil ? (son.adet / ilk.adet - 1) * 100 : null};
    }).sort((a, b) => (b.son == null ? -1 : b.son) - (a.son == null ? -1 : a.son));
  }
});
'''

YENI_CIZIM = r'''/* Üreticiler: yıllara göre çok çizgili grafik, ortak eksen, görünüm düğmeleri.
   Her görünümde en fazla 8 çizgi. Renk, sabit SIRA listesindeki yere göre görünüm içinde verilir (yıla göre sıralama renk değiştirmez).
   Düz çizgi üretim, kesikli çizgi sevkiyat ya da satış. İçi boş halka: o yıl kapsam değişti. */
dash.draw("ureticiler", (el) => {
  if (!OT.st(el, ["uretici_seri"])) return;
  const hep = dash.data("uretici_seri").data.filter(g => g.seri.some(s => s.adet != null));
  el.replaceChildren();
  if (!hep.length) return;
  const SIRA = ["Toyota", "VW Grubu", "Hyundai-Kia", "GM", "Stellantis", "BYD", "Ford", "Tesla", "Honda", "Nissan", "Suzuki", "Mazda", "Renault Grubu", "BMW Grubu", "Mercedes-Benz", "Geely", "Chery"];
  const sk = g => { const i = SIRA.indexOf(g.grup); return i < 0 ? 99 : i; };
  const son8 = hep.filter(g => g.son != null).sort((a, b) => b.son - a.son).slice(0, 8);
  const GOR = [["buyuk", "En büyük 8 (2025)", () => son8], ["Japonya", "Japonya"], ["Avrupa", "Avrupa"], ["ABD", "ABD"], ["Kore ve Çin", "Kore ve Çin"]]
    .map(([k, ad, f]) => ({k, ad, gs: (f ? f() : hep.filter(g => g.bolge === k)).slice().sort((a, b) => sk(a) - sk(b)).slice(0, 8)})).filter(v => v.gs.length);
  if (!GOR.some(v => v.k === el._ugGor)) el._ugGor = GOR[0].k;
  const nav = document.createElement("div");
  nav.className = "ot-nav ot-gor"; nav.setAttribute("role", "group"); nav.setAttribute("aria-label", "Gösterilen gruplar");
  GOR.forEach(v => {
    const b = document.createElement("button"); b.type = "button"; b.textContent = v.ad;
    b.setAttribute("aria-pressed", v.k === el._ugGor ? "true" : "false"); if (v.k === el._ugGor) b.className = "ev";
    b.addEventListener("click", () => { if (el._ugGor === v.k) return; el._ugGor = v.k; el._ugSel = null; ciz(); });
    nav.appendChild(b);
  });
  el.appendChild(nav);
  const kutu = document.createElement("div"); kutu.style.position = "relative"; el.appendChild(kutu);
  function ciz(){
    nav.querySelectorAll("button").forEach((b, i) => { const on = GOR[i].k === el._ugGor; b.setAttribute("aria-pressed", on ? "true" : "false"); b.className = on ? "ev" : ""; });
    kutu.replaceChildren();
    const gs = GOR.find(v => v.k === el._ugGor).gs;
    const col = g => { const i = gs.indexOf(g); return i >= 0 && i < dash.colors.length ? dash.colors[i] : "var(--cds-chart-muted)"; };
    const W = Math.max(280, el.clientWidth), dar = W < 520, H = dar ? 320 : 380, N = OT.L.format(",.0f"), M1 = OT.L.format(",.0f");
    const yrs = hep[0].seri.map(s => s.yil), sonY = yrs[yrs.length - 1];
    const svg = OT.svg(kutu, W, H, gs.length + " üretici grubunun " + yrs[0] + "-" + sonY + " yıllık dünya adedi, çizgi grafik");
    const etk = g => dar ? g.grup : g.grup + "  " + (g.son != null ? OT.mk(g.son) : "");
    const tmp = svg.append("text").attr("class", "lab");
    const rw = d3.max(gs, g => { tmp.text(etk(g)); return tmp.node().getComputedTextLength(); }) + 16;
    tmp.remove();
    const m = {l: 46, r: rw, t: 14, b: 26};
    const x = d3.scalePoint().domain(yrs).range([m.l + 8, W - m.r]);
    const y = d3.scaleLinear().domain([0, d3.max(gs, g => d3.max(g.seri, s => s.adet || 0)) * 1.04]).range([H - m.b, m.t]);
    svg.append("g").attr("class", "grid").attr("transform", "translate(" + m.l + ",0)")
      .call(d3.axisLeft(y).ticks(5).tickSize(-(W - m.l - m.r + 8)).tickFormat(v => v === 0 ? "0" : M1(v / 1e6) + " mn")).select(".domain").remove();
    const adim = W < 700 ? 2 : 1;
    svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")")
      .call(d3.axisBottom(x).tickValues(yrs.filter((d, i) => (yrs.length - 1 - i) % adim === 0)).tickFormat(d => dar ? "'" + String(d).slice(2) : d).tickSizeOuter(0));

    const line = d3.line().defined(s => s.adet != null).x(s => x(s.yil)).y(s => y(s.adet));
    const grp = svg.selectAll("g.ug").data(gs).join("g").attr("class", "ug").style("transition", "opacity .15s");
    grp.append("path").attr("fill", "none").attr("stroke-width", 2).attr("stroke-linejoin", "round").attr("stroke-linecap", "round")
      .style("stroke", col).attr("stroke-dasharray", g => g.uretim ? null : "5 4").attr("d", g => line(g.seri));
    grp.filter(g => g.son != null).append("circle").attr("r", 3.5).attr("cx", x(sonY)).attr("cy", g => y(g.son)).style("fill", col);
    grp.selectAll("circle.kr").data(g => g.seri.filter(s => s.kirilma && s.adet != null).map(s => ({g, s}))).join("circle").attr("class", "kr")
      .attr("r", 4).attr("cx", d => x(d.s.yil)).attr("cy", d => y(d.s.adet)).style("fill", "var(--color-panel)").style("stroke", d => col(d.g)).attr("stroke-width", 1.5);

    /* Sağ uç etiketleri: en az 14 piksel aralık, kayan etikete ince bağlantı çizgisi */
    const GAP = 14, lo = m.t + 4, hi = H - m.b - 2;
    const lab = gs.filter(g => g.son != null).map(g => ({g, y0: y(g.son), y: y(g.son)})).sort((a, b) => a.y0 - b.y0);
    lab.forEach((l, i) => { l.y = Math.max(l.y, lo, i ? lab[i - 1].y + GAP : lo); });
    for (let i = lab.length - 1; i >= 0; i--) { const cap = i === lab.length - 1 ? hi : lab[i + 1].y - GAP; if (lab[i].y > cap) lab[i].y = cap; }
    const lx = x(sonY) + 10;
    const lg = svg.selectAll("g.ul").data(lab).join("g").attr("class", "ul").style("cursor", "pointer").style("transition", "opacity .15s");
    lg.append("path").attr("fill", "none").attr("stroke-width", 1).style("stroke", l => col(l.g))
      .attr("d", l => "M" + (x(sonY) + 4) + "," + l.y0 + "L" + (lx - 3) + "," + l.y);
    lg.append("text").attr("class", "lab").attr("x", lx).attr("y", l => l.y).attr("dy", "0.35em").style("fill", "var(--color-fg)").text(l => etk(l.g));

    const vurgu = () => {
      const s = el._ugSel;
      grp.style("opacity", g => !s || g.grup === s ? 1 : 0.15);
      lg.style("opacity", l => !s || l.g.grup === s ? 1 : 0.3);
    };
    const sec = (ad) => { el._ugSel = el._ugSel === ad ? null : ad; vurgu(); };
    lg.on("click", (ev, l) => sec(l.g.grup));
    vurgu();

    /* Yıl çizgisi ve açılır kutu: o yılın grupları büyükten küçüğe; kapsamı değişenler işaretli */
    const tip = OT.tip(kutu);
    const ch = svg.append("g").style("pointer-events", "none").attr("visibility", "hidden");
    ch.append("line").attr("y1", m.t).attr("y2", H - m.b).style("stroke", "var(--cds-chart-axis)").attr("stroke-width", 1);
    const dots = ch.selectAll("circle").data(gs).join("circle").attr("r", 4.5).style("fill", col).style("stroke", "var(--color-panel)").attr("stroke-width", 2);
    const yakin = (px) => yrs.reduce((a, b) => Math.abs(x(b) - px) < Math.abs(x(a) - px) ? b : a);
    const nok = (g, yl) => g.seri.find(z => z.yil === yl) || {};
    const deg = (g, yl) => { const v = nok(g, yl).adet; return v == null ? null : v; };
    const goster = (ev) => {
      const [px] = d3.pointer(ev, svg.node()), yl = yakin(px);
      ch.attr("visibility", "visible").select("line").attr("x1", x(yl)).attr("x2", x(yl));
      dots.attr("cx", x(yl)).attr("cy", g => deg(g, yl) == null ? -99 : y(deg(g, yl))).style("opacity", g => !el._ugSel || g.grup === el._ugSel ? 1 : 0.25);
      const rs = gs.filter(g => deg(g, yl) != null).sort((a, b) => deg(b, yl) - deg(a, yl));
      const yok = gs.filter(g => deg(g, yl) == null).map(g => g.grup);
      tip.show(ev, String(yl), rs.map((g, i) => (i + 1) + ". " + g.grup + ": " + N(deg(g, yl)) + (g.uretim ? "" : " (" + g.olcu.toLowerCase() + ")") + (nok(g, yl).kirilma ? ", kapsam değişti" : ""))
        .concat(yok.length ? ["Resmi veri yok: " + yok.join(", ")] : []));
    };
    svg.append("rect").attr("x", m.l).attr("y", m.t).attr("width", Math.max(0, x(sonY) + 6 - m.l)).attr("height", H - m.b - m.t)
      .style("fill", "transparent").style("cursor", "crosshair")
      .on("pointermove", goster).on("pointerdown", goster)
      .on("pointerleave", () => { tip.hide(); ch.attr("visibility", "hidden"); })
      .on("click", (ev) => {
        const [px, py] = d3.pointer(ev, svg.node()), yl = yakin(px);
        const en = gs.filter(g => deg(g, yl) != null).map(g => ({g, d: Math.abs(y(deg(g, yl)) - py)})).sort((a, b) => a.d - b.d)[0];
        if (en && en.d <= 14) sec(en.g.grup); else if (el._ugSel) { el._ugSel = null; vurgu(); }
      });
  }
  ciz();
});

'''


def A(u, t): return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (u, t)
YENI_LINK = ', '.join([A('https://global.honda/en/newsroom/news/2026/c260129eng.html', 'Honda'), A('https://global.nissannews.com/en/releases/nissan-production-sales-exports-dec-2025', 'Nissan'),
    A('https://www.globalsuzuki.com/globalnews/2026/0129.html', 'Suzuki'), A('https://newsroom.mazda.com/en/publicity/release/2026/202601/260129b.pdf', 'Mazda'),
    A('https://ml-eu.globenewswire.com/Resource/Download/f8e2d3b8-3d64-404d-96fc-eff417f75ef8', 'Renault Grubu'), A('https://newsroom.bmwgroup.com/global/download/cc641b25-0a92-4fca-9f62-787491c63f41/20260723114737100-799.pdf', 'BMW Grubu'),
    A('https://group.mercedes-benz.com/documents/investors/reports/annual-report/mercedes-benz/mercedes-benz-annual-report-2025-incl-combined-management-report-mbg-ag.pdf', 'Mercedes-Benz'),
    A('https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0318/2026031800309.pdf', 'Geely (HKEX)'), A('https://www.cheryholding.com/article/1085.html', 'Chery Holding')])
SV = '<svg width="22" height="8" aria-hidden="true" style="vertical-align:middle;margin-right:6px">%s</svg>'
LEG3 = '<li>' + (SV % '<circle cx="11" cy="4" r="3.2" fill="none" stroke="currentColor" stroke-width="1.5"/>') + 'Kapsam değişti</li></ul>'
INDEX = [
    ('Şirketlerin kendi yıllık açıklamaları, 2021-2025. Her şirket üretim yayımlamıyor: Toyota, VW Grubu, BYD ve Tesla üretim; Stellantis sevkiyat; GM, Ford ve Hyundai-Kia bayiye satış veriyor.',
     'Şirketlerin kendi yıllık açıklamaları, 2015-2025, 17 grup. Her şirket üretim yayımlamıyor: Toyota, Honda, Nissan, Suzuki, Mazda, VW Grubu, BMW Grubu, BYD ve Tesla üretim; Stellantis sevkiyat; GM, Ford ve Hyundai-Kia bayiye satış; Renault Grubu, Mercedes-Benz, Geely ve Chery satış veriyor. Kaynağı olmayan yıllar boş bırakıldı.'),
    ('<h3>Yıllara göre, 2021-2025</h3>', '<h3>Yıllara göre, 2015-2025</h3>'),
    ('<p class="sub">Milyon araç, tüm gruplar aynı eksende. Bir yılın üzerine gelince o yılın sekiz değeri sıralı görünür; bir çizgiye ya da ada tıklayınca o grup öne çıkar.</p>',
     '<p class="sub">Milyon araç. Düğmeyle görünüm seçilir, her görünümde en fazla sekiz grup. Bir yılın üzerine gelince o yılın değerleri sıralı görünür; bir çizgiye ya da ada tıklayınca o grup öne çıkar.</p>'),
    ('stroke-dasharray="5 4"/></svg>Sevkiyat ya da bayiye satış</li></ul>',
     'stroke-dasharray="5 4"/></svg>Sevkiyat ya da satış</li>' + LEG3),
    ('aria-label="Sekiz üretici grubunun 2021-2025 yıllık dünya adedi, çizgi grafik"',
     'aria-label="Üretici gruplarının 2015-2025 yıllık dünya adedi, görünüm düğmeli çizgi grafik"'),
    ('<tr><td>Üretici grupları</td><td>Şirketlerin yıllık raporları ve açıklamaları, Kaynaklar 8</td><td>2021-2025</td>',
     '<tr><td>Üretici grupları</td><td>Şirketlerin yıllık raporları ve açıklamaları, Kaynaklar 8</td><td>2015-2025</td>'),
    ('>Kia</a>.</p>', '>Kia</a>, ' + YENI_LINK + '. Her değerin belge bağlantısı veri dosyasının url sütununda.</p>'),
    ('<dt>Ölçü</dt><dd>Üretim: Toyota (Toyota ve Lexus), VW Grubu, BYD, Tesla. Sevkiyat: Stellantis. Bayiye satış: GM, Ford, Hyundai-Kia (Kore\'de perakende).</dd><dt>Kapsam</dt><dd>Çin ortaklıkları VW, Toyota, GM, Ford ve Hyundai-Kia rakamlarında dahil. Toyota\'ya Daihatsu ve Hino dahil değil. Hyundai-Kia iki şirketin toplamıdır.</dd>',
     '<dt>Ölçü</dt><dd>Üretim: Toyota (Toyota ve Lexus), Honda, Nissan, Suzuki, Mazda, VW Grubu, BMW Grubu, BYD, Tesla. Sevkiyat: Stellantis (2015-2020 FCA sevkiyatı ile Groupe PSA satışının toplamı). Bayiye satış: GM, Ford, Hyundai-Kia (Kore\'de perakende). Satış: Renault Grubu, Mercedes-Benz (Cars ve Vans), Geely Auto, Chery Holding.</dd><dt>Kapsam</dt><dd>Çin ortaklıkları VW, Toyota, Honda, Nissan, GM, Ford, BMW, Mercedes-Benz ve Hyundai-Kia rakamlarında dahil. VW rakamı MAN ve Scania kamyon ve otobüslerini de içerir. Toyota\'ya Daihatsu ve Hino dahil değil. Hyundai-Kia iki şirketin toplamıdır. Kapsamın değiştiği yıl grafikte içi boş halkayla işaretli ve açılır kutuda yazar.</dd>'),
    ('<li>Hyundai ve Kia bazı yılları sonraki açıklamalarda küçük farklarla revize etti; farklar 2 bin adedin altında.</li>',
     '<li>Hyundai ve Kia bazı yılları sonraki açıklamalarda küçük farklarla revize etti. Kia 2016 ve 2017 yalnız bin adede yuvarlanmış yayımlandı; Kia 2019 sonrası CKD dahil yeni seridir. Kia 2015 resmi toplamı olmadığı için Hyundai-Kia 2015 boş.</li>'
     '<li>Boş yıllar: BYD 2015-2019 (üretim yayımlanmadı), Chery 2015-2017 (resmi yıllık açıklama yok), Renault 2015 (Lada hariç, sonraki yıllarla karşılaştırılamaz).</li>'
     '<li>Nissan 2017-2021, GM, Mercedes-Benz ve Tesla\'nın bazı yılları şirketin kendi resmi alt kalemlerinin toplamıdır (aylık ya da çeyreklik rakamlar, segmentler). GM 2015-2017 Opel hariç yeniden düzenlenmiş rakamdır. Suzuki rakamları ön değerdir. VW 2017 raporda bin adede yuvarlanmış yayımlandı.</li>'
     '<li>Kapsam kırılmaları: Stellantis 2017 (Opel) ve 2021 (birleşme); Renault 2018, 2021, 2022 (Rusya çıkışı); Geely 2017, 2021, 2024; Nissan 2022 ve 2025; Mazda 2021; VW 2017 (Crafter); Kia 2019 (CKD).</li>'),
    ('.ot-nav button.ev{font-weight:var(--cds-font-weight-medium);border-color:var(--cds-chart-axis)}',
     '.ot-nav button.ev{font-weight:var(--cds-font-weight-medium);border-color:var(--cds-chart-axis)}\n.ot-gor{padding:0 0 var(--cds-pad-sm)}\n.ot-gor button[aria-pressed="true"]{border-color:var(--color-fg)}'),
]

def edits():
    t = io.open('sayfa/ot-temel.js', encoding='utf-8').read()
    c = io.open('sayfa/ot-cizim.js', encoding='utf-8').read()
    return {
        'ot-temel.js': [(blok(t, 'dash.calc("uretici_seri", {', 'dash.calc("ev_ozet", {'), YENI_CALC)],
        'index.html': INDEX,
        'ot-cizim.js': [(blok(c, '/* Üreticiler: yıllara göre çok çizgili grafik, ortak eksen.', '/* Üreticiler: 2025 sıralaması */'), YENI_CIZIM),
            (r"""tip: r => [r.olcu + ": " + N(r.son), r.ilk_yil + "'e göre: " + (r.degisim == null ? "yok" : OT.pctc(r.degisim)), r.kapsam],""",
             r"""tip: r => [r.olcu + ": " + N(r.son), "2021'e göre: " + (r.degisim == null ? "yok" : OT.pctc(r.degisim))].concat(r.ilk_yil && r.ilk_yil !== 2021 && r.degisim_ilk != null ? [r.ilk_yil + "'e göre: " + OT.pctc(r.degisim_ilk)] : [], [r.kapsam]),""")],
    }

if __name__ == '__main__':
    P = edits()
    if sys.argv[1:] == ['json']:
        sys.stdout.reconfigure(encoding='utf-8'); print(json.dumps(P, ensure_ascii=False)); sys.exit()
    for fn, eds in P.items():
        p = 'sayfa/' + fn; s = io.open(p, encoding='utf-8').read()
        for a, b in eds:
            if s.count(a) != 1: sys.exit('capa %d: %s %s' % (s.count(a), fn, a[:60]))
            s = s.replace(a, b)
        io.open(p, 'w', encoding='utf-8', newline='\r\n').write(s)
    print('ok')
