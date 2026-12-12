# 8 Aralik 2026: Uretici gruplari bolumu (dunya yillik adet, 2021-2025). Ayni capalar canli DB'de db_str_replace ile uygulanir.
import json, sys
P = {}
LEG = '<ul class="ot-legend"><li><i data-draw="sw" data-i="0"></i>Üretim</li><li><i data-draw="sw" data-i="0" style="opacity:.38"></i>Sevkiyat ya da bayiye satış</li></ul>'
P['index.html'] = [
('    <button type="button" data-hedef="avrupa">Avrupa pazarı</button>',
 '    <button type="button" data-hedef="ureticiler">Üreticiler</button>\n    <button type="button" data-hedef="avrupa">Avrupa pazarı</button>'),
('  <section class="ot-sec" id="avrupa">',
 '''  <section class="ot-sec" id="ureticiler">
    <h2>Üretici grupları: dünya genelinde yıllık adet</h2>
    <p class="ot-note">Şirketlerin kendi yıllık açıklamaları, 2021-2025. Her şirket üretim yayımlamıyor: Toyota, VW Grubu, BYD ve Tesla üretim; Stellantis sevkiyat; GM, Ford ve Hyundai-Kia bayiye satış veriyor. Açık renkli çubuklar üretim değildir, üretimle birebir karşılaştırılmamalı. Kapsam farkları Kaynaklar 8'de.</p>
    <div class="ot-grid">
      <div class="ot-card" id="grafik-uretici-yil" style="grid-column:1/-1">
        <h3>Yıllara göre, 2021-2025</h3>
        <p class="sub">Tüm gruplar aynı ölçekte. Üstteki sayı 2025 adedi; çubuğun üstüne gelince yıl, ölçü ve kapsam görünür.</p>
        ''' + LEG + '''
        <div class="ot-chart" data-draw="ureticiler" data-source="uretici_seri" role="img" aria-label="Sekiz üretici grubunun 2021-2025 yıllık dünya adedi, küçük çubuk grafikler"></div>
      </div>
      <div class="ot-card" id="grafik-uretici-25">
        <h3>2025 sıralaması</h3>
        <p class="sub">Milyon araç. Etiket: 2025 adedi ve 2021'e göre değişim.</p>
        ''' + LEG + '''
        <div class="ot-chart" data-draw="uret25" data-source="uretici_seri" role="img" aria-label="Üretici gruplarının 2025 yıllık dünya adedi ve 2021'e göre değişim"></div>
      </div>
    </div>
  </section>

  <section class="ot-sec" id="avrupa">'''),
('<tr><td>En çok satan modeller</td>',
 '<tr><td>Üretici grupları</td><td>Şirketlerin yıllık raporları ve açıklamaları, Kaynaklar 8</td><td>2021-2025</td><td>Yıllık, Ocak-Şubat</td></tr><tr><td>En çok satan modeller</td>'),
('<li>2025 adedi yazılmadı. 2024 ilk 10 listesinde 5-10. sıraların adedi kaynakta açıklanmamıştır; motor tipleri genel bilgidir.</li></ul></dd></dl>\n      </article>',
 '''<li>2025 adedi yazılmadı. 2024 ilk 10 listesinde 5-10. sıraların adedi kaynakta açıklanmamıştır; motor tipleri genel bilgidir.</li></ul></dd></dl>
      </article>
      <article class="ot-ref">
        <h3>8. Üretici grupları</h3>
        <p class="src">Şirketlerin yıllık açıklamaları: <a href="https://global.toyota/en/company/profile/production-sales-figures/" target="_blank" rel="noopener">Toyota</a>, <a href="https://annualreport2025.volkswagen-group.com/group-management-report/business-development/production.html" target="_blank" rel="noopener">Volkswagen Grubu</a>, <a href="https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0101/2026010100423.pdf" target="_blank" rel="noopener">BYD (HKEX)</a>, <a href="https://ir.tesla.com/press-release/tesla-fourth-quarter-2025-production-deliveries-deployments" target="_blank" rel="noopener">Tesla</a>, <a href="https://fcagroup.gcs-web.com/static-files/ee20bd23-e651-4970-be28-ab849682a61f" target="_blank" rel="noopener">Stellantis</a>, <a href="https://www.sec.gov/Archives/edgar/data/1467858/000146785826000013/gm-20251231.htm" target="_blank" rel="noopener">GM 10-K</a>, <a href="https://s205.q4cdn.com/882619693/files/doc_financials/2025/q4/Ford-Q4-2025-Earnings-Press-Release.pdf" target="_blank" rel="noopener">Ford</a>, <a href="https://www.hyundai.com/worldwide/en/newsroom/detail/hyundai-motor-announces-2025-annual-and-q4-business-results-0000001116" target="_blank" rel="noopener">Hyundai</a>, <a href="https://www.kianewscenter.com/" target="_blank" rel="noopener">Kia</a>.</p>
        <dl><dt>Ölçü</dt><dd>Üretim: Toyota (Toyota ve Lexus), VW Grubu, BYD, Tesla. Sevkiyat: Stellantis. Bayiye satış: GM, Ford, Hyundai-Kia (Kore'de perakende).</dd><dt>Kapsam</dt><dd>Çin ortaklıkları VW, Toyota, GM, Ford ve Hyundai-Kia rakamlarında dahil. Toyota'ya Daihatsu ve Hino dahil değil. Hyundai-Kia iki şirketin toplamıdır.</dd><dt>Dikkat</dt><dd><ul><li>Ölçüler farklı olduğu için açık renkli çubuklar üretimle birebir karşılaştırılmaz. OICA şirket bazlı dünya üretim sıralamasını artık yayımlamıyor.</li><li>Stellantis 2021-2023 rakamı resmi bölge satırlarının toplamıdır, 2021 proformadır. BYD 2021-2022 içten yanmalı araçları da içerir; BYD rakamları denetlenmemiş aylık duyurulardır.</li><li>Hyundai ve Kia bazı yılları sonraki açıklamalarda küçük farklarla revize etti; farklar 2 bin adedin altında.</li></ul></dd></dl>
      </article>'''),
]
P['ot-temel.js'] = [
('dash.calc("ev_ozet", {',
 '''dash.calc("uretici_seri", {
  inputs: ["uretici_dunya"],
  title: "Üretici grupları, yıllık dünya adedi",
  description: "Şirketlerin resmi yıllık açıklamaları; grup başına yıl toplamı (Hyundai ve Kia toplanır), ölçü (üretim, sevkiyat ya da bayiye satış) ve ilk yıla göre değişim.",
  fn: (u) => {
    const yrs = [...new Set(u.map(r => +r.yil))].sort((a, b) => a - b);
    return d3.groups(u, r => r.grup).map(([grup, rs]) => {
      const seri = yrs.map(y => { const ys = rs.filter(r => +r.yil === y && r.adet !== "" && r.adet != null); return {yil: y, adet: ys.length ? d3.sum(ys, r => +r.adet) : null}; });
      const ilk = seri.find(s => s.adet != null), son = seri[seri.length - 1];
      return {grup, olcu: rs[0].olcu, uretim: rs[0].olcu === "Üretim", kapsam: rs[0].kapsam, sirketler: [...new Set(rs.map(r => r.sirket))].join(" + "), seri,
        son: son.adet, ilk_yil: ilk ? ilk.yil : null, degisim: ilk && son.adet != null && ilk.yil !== son.yil ? (son.adet / ilk.adet - 1) * 100 : null};
    }).sort((a, b) => (b.son == null ? -1 : b.son) - (a.son == null ? -1 : a.son));
  }
});
dash.calc("ev_ozet", {'''),
]
P['ot-cizim.js'] = [
('/* Elektrikli: batarya payı yıllara göre */',
 '''/* Üreticiler: yıllara göre küçük grafikler, ortak ölçek */
dash.draw("ureticiler", (el) => {
  if (!OT.st(el, ["uretici_seri"])) return;
  const gs = dash.data("uretici_seri").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), cols = W < 520 ? 2 : 4, fw = W / cols, fh = 150, H = Math.ceil(gs.length / cols) * fh;
  const svg = OT.svg(el, W, H, "Üretici gruplarının yıllık dünya adedi, 2021-2025");
  const max = d3.max(gs, g => d3.max(g.seri, s => s.adet || 0)), yrs = gs[0].seri.map(s => s.yil), tip = OT.tip(el);
  const C = dash.colors[0], Cl = "color-mix(in srgb, " + C + " 38%, transparent)", N = OT.L.format(",.0f");
  gs.forEach((g, i) => {
    const ox = (i % cols) * fw, oy = Math.floor(i / cols) * fh, m = {l: 4, r: 14, t: 40, b: 18};
    const x = d3.scaleBand().domain(yrs).range([ox + m.l, ox + fw - m.r]).padding(0.2);
    const y = d3.scaleLinear().domain([0, max]).range([oy + fh - m.b, oy + m.t]);
    const f = svg.append("g");
    f.append("text").attr("class", "lab").attr("x", ox + m.l).attr("y", oy + 12).style("font-weight", 600).style("fill", "var(--color-fg)").text(g.grup);
    f.append("text").attr("class", "val").attr("x", ox + m.l).attr("y", oy + 28).text(g.son != null ? OT.mk(g.son) + (g.uretim ? "" : ", " + g.olcu.toLowerCase()) : "");
    f.append("line").attr("x1", ox + m.l).attr("x2", ox + fw - m.r).attr("y1", y(0)).attr("y2", y(0)).style("stroke", "var(--cds-chart-axis)");
    f.selectAll("rect").data(g.seri.filter(s => s.adet != null)).join("rect")
      .attr("x", s => x(s.yil)).attr("width", x.bandwidth()).attr("y", s => y(s.adet)).attr("height", s => Math.max(1, y(0) - y(s.adet))).attr("rx", 2)
      .style("fill", g.uretim ? C : Cl)
      .on("pointermove", (ev, s) => tip.show(ev, g.grup + ", " + s.yil, [g.olcu + ": " + N(s.adet)].concat(g.sirketler !== g.grup ? [g.sirketler] : [], [g.kapsam])))
      .on("pointerleave", tip.hide);
    f.selectAll("text.yr").data([yrs[0], yrs[yrs.length - 1]]).join("text").attr("class", "lab yr").attr("text-anchor", "middle")
      .attr("x", yl => x(yl) + x.bandwidth() / 2).attr("y", oy + fh - 4).style("font-size", "10px").text(yl => yl);
  });
});

/* Üreticiler: 2025 sıralaması */
dash.draw("uret25", (el) => {
  if (!OT.st(el, ["uretici_seri"])) return;
  const rows = dash.data("uretici_seri").data.filter(g => g.son != null), C = dash.colors[0], N = OT.L.format(",.0f");
  OT.hbar(el, rows, {label: "Üretici grupları, 2025", bh: 28, name: r => r.grup, valw: 118,
    parts: [{v: r => r.son, c: r => r.uretim ? C : "color-mix(in srgb, " + C + " 38%, transparent)"}],
    tip: r => [r.olcu + ": " + N(r.son), r.ilk_yil + "'e göre: " + (r.degisim == null ? "yok" : OT.pctc(r.degisim)), r.kapsam],
    val: r => OT.mk(r.son) + (r.degisim == null ? "" : "  " + OT.pctc(r.degisim)), axis: v => N(v / 1e6)});
});

/* Elektrikli: batarya payı yıllara göre */'''),
]
if __name__ == '__main__':
    if sys.argv[1:] == ['json']:
        print(json.dumps(P, ensure_ascii=False)); sys.exit()
    for fn, eds in P.items():
        p = 'sayfa/' + fn; s = open(p, encoding='utf-8').read()
        for a, b in eds:
            if s.count(a) != 1: sys.exit('capa %d: %s %s' % (s.count(a), fn, a[:50]))
            s = s.replace(a, b)
        open(p, 'w', encoding='utf-8').write(s)
    print('ok')
