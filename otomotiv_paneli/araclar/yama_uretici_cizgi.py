# 8 Aralik 2026: Ureticiler "Yillara gore" karti kucuk cubuk grafiklerden tek cok cizgili grafige cevrildi.
# Neden: sekiz grubun degisimi ayni eksende, ayni anda gorunsun (kim kimi gecti). Ayni capalar canli DB'de
# db_str_replace ile uygulanir: python araclar/yama_uretici_cizgi.py json
import json, sys, io

ESKI_BAS = '/* Üreticiler: yıllara göre küçük grafikler, ortak ölçek */\n'
ESKI_SON = '/* Üreticiler: 2025 sıralaması */'

YENI_CIZIM = r'''/* Üreticiler: yıllara göre çok çizgili grafik, ortak eksen.
   Renk gruba sabit (sıraya bağlı değil, yıl değişince boyanmaz). Düz çizgi üretim, kesikli çizgi sevkiyat ya da bayiye satış. */
dash.draw("ureticiler", (el) => {
  if (!OT.st(el, ["uretici_seri"])) return;
  const gs = dash.data("uretici_seri").data.filter(g => g.seri.some(s => s.adet != null));
  el.replaceChildren();
  if (!gs.length) return;
  const RENK = ["Toyota", "VW Grubu", "Hyundai-Kia", "GM", "Stellantis", "BYD", "Ford", "Tesla"];
  const col = g => { const i = RENK.indexOf(g.grup); return i >= 0 && i < dash.colors.length ? dash.colors[i] : "var(--cds-chart-muted)"; };
  const W = Math.max(280, el.clientWidth), dar = W < 520, H = dar ? 320 : 380, N = OT.L.format(",.0f"), M1 = OT.L.format(",.0f");
  const yrs = gs[0].seri.map(s => s.yil), sonY = yrs[yrs.length - 1];
  const svg = OT.svg(el, W, H, "Sekiz üretici grubunun 2021-2025 yıllık dünya adedi, çizgi grafik");
  const etk = g => dar ? g.grup : g.grup + "  " + (g.son != null ? OT.mk(g.son) : "");
  const tmp = svg.append("text").attr("class", "lab");
  const rw = d3.max(gs, g => { tmp.text(etk(g)); return tmp.node().getComputedTextLength(); }) + 16;
  tmp.remove();
  const m = {l: 46, r: rw, t: 14, b: 26};
  const x = d3.scalePoint().domain(yrs).range([m.l + 8, W - m.r]);
  const y = d3.scaleLinear().domain([0, d3.max(gs, g => d3.max(g.seri, s => s.adet || 0)) * 1.04]).range([H - m.b, m.t]);
  svg.append("g").attr("class", "grid").attr("transform", "translate(" + m.l + ",0)")
    .call(d3.axisLeft(y).ticks(5).tickSize(-(W - m.l - m.r + 8)).tickFormat(v => v === 0 ? "0" : M1(v / 1e6) + " mn")).select(".domain").remove();
  svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")").call(d3.axisBottom(x).tickFormat(d => dar ? "'" + String(d).slice(2) : d).tickSizeOuter(0));

  const line = d3.line().defined(s => s.adet != null).x(s => x(s.yil)).y(s => y(s.adet));
  const grp = svg.selectAll("g.ug").data(gs).join("g").attr("class", "ug").style("transition", "opacity .15s");
  grp.append("path").attr("fill", "none").attr("stroke-width", 2).attr("stroke-linejoin", "round").attr("stroke-linecap", "round")
    .style("stroke", col).attr("stroke-dasharray", g => g.uretim ? null : "5 4").attr("d", g => line(g.seri));
  grp.filter(g => g.son != null).append("circle").attr("r", 3.5).attr("cx", x(sonY)).attr("cy", g => y(g.son)).style("fill", col);

  /* Sağ uç etiketleri: birbirine binmesin diye en az 14 piksel aralıkla kaydırılır, kayan etikete ince bağlantı çizgisi */
  const GAP = 14, lo = m.t + 4, hi = H - m.b - 2;
  const lab = gs.filter(g => g.son != null).map(g => ({g, y0: y(g.son), y: y(g.son)})).sort((a, b) => a.y0 - b.y0);
  lab.forEach((l, i) => { l.y = Math.max(l.y, lo, i ? lab[i - 1].y + GAP : lo); });
  for (let i = lab.length - 1; i >= 0; i--) l2(i);
  function l2(i){ const cap = i === lab.length - 1 ? hi : lab[i + 1].y - GAP; if (lab[i].y > cap) lab[i].y = cap; }
  const lx = x(sonY) + 10;
  const lg = svg.selectAll("g.ul").data(lab).join("g").attr("class", "ul").style("cursor", "pointer").style("transition", "opacity .15s");
  lg.append("path").attr("fill", "none").attr("stroke-width", 1).style("stroke", l => col(l.g))
    .attr("d", l => "M" + (x(sonY) + 4) + "," + l.y0 + "L" + (lx - 3) + "," + l.y);
  lg.append("text").attr("class", "lab").attr("x", lx).attr("y", l => l.y).attr("dy", "0.35em").style("fill", "var(--color-fg)").text(l => etk(l.g));

  /* Öne çıkarma: çizgiye ya da ada tıklayınca o grup kalır, diğerleri soluklaşır; ikinci tıklama kaldırır */
  const vurgu = () => {
    const s = el._ugSel;
    grp.style("opacity", g => !s || g.grup === s ? 1 : 0.15);
    lg.style("opacity", l => !s || l.g.grup === s ? 1 : 0.3);
  };
  const sec = (ad) => { el._ugSel = el._ugSel === ad ? null : ad; vurgu(); };
  lg.on("click", (ev, l) => sec(l.g.grup));
  vurgu();

  /* Yıl çizgisi ve açılır kutu: o yılın tüm grupları büyükten küçüğe */
  const tip = OT.tip(el);
  const ch = svg.append("g").style("pointer-events", "none").attr("visibility", "hidden");
  ch.append("line").attr("y1", m.t).attr("y2", H - m.b).style("stroke", "var(--cds-chart-axis)").attr("stroke-width", 1);
  const dots = ch.selectAll("circle").data(gs).join("circle").attr("r", 4.5).style("fill", col).style("stroke", "var(--color-panel)").attr("stroke-width", 2);
  const yakin = (px) => yrs.reduce((a, b) => Math.abs(x(b) - px) < Math.abs(x(a) - px) ? b : a);
  const deg = (g, yl) => { const s = g.seri.find(z => z.yil === yl); return s ? s.adet : null; };
  const goster = (ev) => {
    const [px] = d3.pointer(ev, svg.node()), yl = yakin(px);
    ch.attr("visibility", "visible").select("line").attr("x1", x(yl)).attr("x2", x(yl));
    dots.attr("cx", x(yl)).attr("cy", g => deg(g, yl) == null ? -99 : y(deg(g, yl))).style("opacity", g => !el._ugSel || g.grup === el._ugSel ? 1 : 0.25);
    const rs = gs.filter(g => deg(g, yl) != null).sort((a, b) => deg(b, yl) - deg(a, yl));
    tip.show(ev, String(yl), rs.map((g, i) => (i + 1) + ". " + g.grup + ": " + N(deg(g, yl)) + (g.uretim ? "" : " (" + g.olcu.toLowerCase() + ")")));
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
});

'''

SVL = '<svg width="22" height="8" aria-hidden="true" style="vertical-align:middle;margin-right:6px"><line x1="1" y1="4" x2="21" y2="4" stroke="currentColor" stroke-width="2"%s/></svg>'
LEG_ESKI = '<ul class="ot-legend"><li><i data-draw="sw" data-i="0"></i>Üretim</li><li><i data-draw="sw" data-i="0" style="opacity:.38"></i>Sevkiyat ya da bayiye satış</li></ul>'
LEG_YENI = '<ul class="ot-legend"><li>' + (SVL % '') + 'Üretim</li><li>' + (SVL % ' stroke-dasharray="5 4"') + 'Sevkiyat ya da bayiye satış</li></ul>'

def edits():
    s = io.open('sayfa/ot-cizim.js', encoding='utf-8').read()
    a = s.find(ESKI_BAS); b = s.find(ESKI_SON)
    if a < 0 or b < 0 or b < a: sys.exit('ot-cizim capasi yok')
    return {
        'ot-cizim.js': [(s[a:b], YENI_CIZIM)],
        'index.html': [
            ('Açık renkli çubuklar üretim değildir, üretimle birebir karşılaştırılmamalı.',
             'Kesikli çizgiler ve açık renkli çubuklar üretim değildir, üretimle birebir karşılaştırılmamalı.'),
            ('<p class="sub">Tüm gruplar aynı ölçekte. Üstteki sayı 2025 adedi; çubuğun üstüne gelince yıl, ölçü ve kapsam görünür.</p>\n        ' + LEG_ESKI,
             '<p class="sub">Milyon araç, tüm gruplar aynı eksende. Bir yılın üzerine gelince o yılın sekiz değeri sıralı görünür; bir çizgiye ya da ada tıklayınca o grup öne çıkar.</p>\n        ' + LEG_YENI),
            ('aria-label="Sekiz üretici grubunun 2021-2025 yıllık dünya adedi, küçük çubuk grafikler"',
             'aria-label="Sekiz üretici grubunun 2021-2025 yıllık dünya adedi, çizgi grafik"'),
            ('Ölçüler farklı olduğu için açık renkli çubuklar üretimle birebir karşılaştırılmaz.',
             'Ölçüler farklı olduğu için kesikli çizgiler ve açık renkli çubuklar üretimle birebir karşılaştırılmaz.'),
        ],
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
        io.open(p, 'w', encoding='utf-8', newline='
').write(s)  # dosyalar CRLF
    print('ok')
