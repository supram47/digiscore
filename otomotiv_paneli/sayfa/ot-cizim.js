/* Tek değerler ve lejant renkleri */
dash.draw("v", (el) => {
  const k = (el.getAttribute("data-k") || "").split(".");
  const d = dash.data(k[0]);
  if (d.status !== "ok" || !d.data || !d.data[0]) { el.textContent = d.status === "loading" ? "" : "?"; el.classList.toggle("dash-skeleton", d.status === "loading"); return; }
  el.classList.remove("dash-skeleton");
  const x = d.data[0][k[1]];
  el.textContent = x == null ? "?" : OT[k[2]](x);
  if (k[2] === "pctc") el.className = x >= 0 ? "ot-up" : "ot-down";
});
dash.draw("degisim", (ol) => {
  const d = dash.data("degisim");
  if (d.status !== "ok" || !d.data) { ol.replaceChildren(); ol.classList.toggle("dash-skeleton", d.status === "loading"); if (d.status !== "loading") { const li = document.createElement("li"); li.textContent = "Bu ayın verisi yüklenemedi."; ol.appendChild(li); } return; }
  ol.classList.remove("dash-skeleton");
  ol.replaceChildren(...d.data.map((r, i) => {
    const li = document.createElement("li"), b = document.createElement("b"), pc = document.createElement("span"), kn = document.createElement("span");
    b.textContent = r.konu;
    pc.className = "pc " + (r.degisim_pct >= 0 ? "ot-up" : "ot-down"); pc.textContent = OT.pctc(r.degisim_pct);
    pc.setAttribute("data-source", "degisim"); pc.setAttribute("data-field", "degisim_pct"); pc.setAttribute("data-row", String(i));
    const v = document.createElement("span"); v.textContent = OT.n(r.deger);
    v.setAttribute("data-source", "degisim"); v.setAttribute("data-field", "deger"); v.setAttribute("data-row", String(i));
    kn.className = "kn"; kn.textContent = " geçen yıl " + OT.n(r.onceki) + " · " + r.kaynak;
    li.append(b, ", " + r.donem + ": ", v, " adet ", pc, kn);
    return li;
  }));
});
dash.draw("sw", (el) => {
  const i = +el.getAttribute("data-i");
  el.style.background = i === 4 ? "var(--cds-chart-muted)" : dash.colors[i];
});

/* İlk 15 ülke */
dash.draw("ilk15", (el) => {
  if (!OT.st(el, ["ulke25"])) return;
  const rows = dash.data("ulke25").data.slice(0, 15);
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), bh = 24, H = rows.length * bh + 24;
  const svg = OT.svg(el, W, H, "En çok üreten 15 ülke, 2025");
  const tmp = svg.append("text").attr("class", "lab");
  const lw = d3.max(rows, r => { tmp.text(r.ulke); return tmp.node().getComputedTextLength(); }) + 10;
  tmp.remove();
  const valw = 118, x = d3.scaleLinear().domain([0, d3.max(rows, r => r.adet_2025)]).range([lw, W - valw]);
  const y = d3.scaleBand().domain(rows.map(r => r.ulke)).range([4, H - 20]).padding(0.22);
  const tip = OT.tip(el);
  const g = svg.selectAll("g.r").data(rows).join("g").attr("class", "r");
  g.append("text").attr("class", "lab").attr("x", lw - 8).attr("y", r => y(r.ulke) + y.bandwidth() / 2).attr("dy", "0.35em").attr("text-anchor", "end").text(r => r.ulke);
  g.append("rect").attr("x", lw).attr("y", r => y(r.ulke)).attr("height", y.bandwidth()).attr("rx", 2)
    .attr("width", r => Math.max(1, x(r.adet_2025) - lw))
    .style("fill", r => r.ulke === "Türkiye" ? dash.colors[1] : dash.colors[0])
    .on("pointermove", (ev, r) => tip.show(ev, r.sira + ". " + r.ulke, [OT.n(r.adet_2025) + " araç (2025)", "2024: " + OT.n(r.adet_2024), "Değişim: " + OT.pctc(r.degisim_24_pct), "Dünya payı: " + OT.p1(r.pay_pct), "Kapsam: " + r.kapsam]))
    .on("pointerleave", tip.hide);
  g.append("text").attr("class", "val").attr("x", r => x(r.adet_2025) + 6).attr("y", r => y(r.ulke) + y.bandwidth() / 2).attr("dy", "0.35em")
    .text(r => OT.mk(r.adet_2025) + "  " + OT.pctc(r.degisim_24_pct));
  svg.append("g").attr("transform", "translate(0," + (H - 20) + ")").call(d3.axisBottom(x).ticks(Math.max(2, Math.floor((W - lw - valw) / 90))).tickFormat(v => v === 0 ? "0" : OT.L.format(",.0f")(v / 1e6) + " mn").tickSizeOuter(0));
});

/* Sıralama yarışı */
dash.draw("sira", (el) => {
  if (!OT.st(el, ["sira_seri"])) return;
  const rows = dash.data("sira_seri").data;
  el.replaceChildren();
  const yrs = [...new Set(rows.map(r => r.yil))].sort();
  const names = [...new Set(rows.map(r => r.ulke))];
  const maxR = d3.max(rows, r => r.sira);
  const W = Math.max(280, el.clientWidth), H = 420;
  const svg = OT.svg(el, W, H, "Sıralama yarışı");
  const tmp = svg.append("text").attr("class", "lab");
  const lab = (u) => { const r = rows.find(z => z.ulke === u && z.yil === yrs[yrs.length - 1]); return r.sira + ". " + u; };
  const rw = d3.max(names, u => { tmp.text(lab(u)); return tmp.node().getComputedTextLength(); }) + 12;
  tmp.text("14"); const lw2 = tmp.node().getComputedTextLength() + 10; tmp.remove();
  const x = d3.scalePoint().domain(yrs).range([lw2, W - rw]);
  const y = d3.scaleLinear().domain([1, maxR]).range([10, H - 26]);
  svg.append("g").attr("transform", "translate(0," + (H - 22) + ")").call(d3.axisBottom(x).tickFormat(d => d).tickSizeOuter(0)).select(".domain").remove();
  svg.append("g").attr("transform", "translate(" + (lw2 - 6) + ",0)").call(d3.axisLeft(y).ticks(maxR).tickFormat(d3.format("d")).tickSize(0)).select(".domain").remove();
  const col = (u) => u === "Türkiye" ? dash.colors[1] : u === "Çin" ? dash.colors[0] : "var(--cds-chart-muted)";
  const tip = OT.tip(el);
  const line = d3.line().defined(d => d.sira != null).x(d => x(d.yil)).y(d => y(d.sira));
  const grp = svg.selectAll("g.s").data(names).join("g").attr("class", "s");
  grp.append("path").attr("fill", "none").attr("stroke-width", u => u === "Türkiye" || u === "Çin" ? 3 : 2).style("stroke", col)
    .attr("d", u => line(rows.filter(r => r.ulke === u)));
  grp.selectAll("circle").data(u => rows.filter(r => r.ulke === u)).join("circle")
    .attr("cx", d => x(d.yil)).attr("cy", d => y(d.sira)).attr("r", 4).style("fill", d => col(d.ulke))
    .on("pointermove", (ev, d) => tip.show(ev, d.ulke + ", " + d.yil, [d.sira + ". sıra", OT.n(d.adet) + " araç"]))
    .on("pointerleave", tip.hide);
  grp.append("text").attr("class", "lab").attr("x", W - rw + 8).attr("y", u => y(rows.find(z => z.ulke === u && z.yil === yrs[yrs.length - 1]).sira)).attr("dy", "0.35em")
    .style("fill", u => u === "Türkiye" || u === "Çin" ? "var(--color-fg)" : null).text(lab);
  grp.on("pointerenter", function () { grp.style("opacity", 0.25); d3.select(this).style("opacity", 1); })
     .on("pointerleave", () => grp.style("opacity", 1));
});

/* Çin ve dünyanın geri kalanı */
dash.draw("cin", (el) => {
  if (!OT.st(el, ["cin_seri"])) return;
  const rows = dash.data("cin_seri").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), H = 300, m = {l: 40, r: 70, t: 12, b: 26};
  const svg = OT.svg(el, W, H, "Çin ve dünyanın geri kalanı");
  const x = d3.scalePoint().domain(rows.map(r => r.yil)).range([m.l, W - m.r]);
  const y = d3.scaleLinear().domain([0, d3.max(rows, r => Math.max(r.cin, r.dunya_diger)) * 1.08]).nice().range([H - m.b, m.t]);
  svg.append("g").attr("class", "grid").attr("transform", "translate(" + m.l + ",0)").call(d3.axisLeft(y).ticks(5).tickSize(-(W - m.l - m.r)).tickFormat(v => OT.L.format(",.0f")(v / 1e6))).select(".domain").remove();
  svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")").call(d3.axisBottom(x).tickFormat(d => d).tickSizeOuter(0));
  const tip = OT.tip(el);
  [["cin", 0, "Çin"], ["dunya_diger", 1, "Geri kalan"]].forEach(([k, i, nm]) => {
    svg.append("path").attr("fill", "none").attr("stroke-width", 2.5).style("stroke", dash.colors[i]).attr("d", d3.line().x(r => x(r.yil)).y(r => y(r[k]))(rows));
    svg.selectAll("circle.c" + i).data(rows).join("circle").attr("class", "c" + i).attr("cx", r => x(r.yil)).attr("cy", r => y(r[k])).attr("r", 4).style("fill", dash.colors[i])
      .on("pointermove", (ev, r) => tip.show(ev, r.yil + "", ["Çin: " + OT.m2(r.cin), "Geri kalan: " + OT.m2(r.dunya_diger), "Çin payı: " + OT.p1(r.cin / (r.cin + r.dunya_diger) * 100)]))
      .on("pointerleave", tip.hide);
    const last = rows[rows.length - 1];
    svg.append("text").attr("class", "val").attr("x", x(last.yil) + 8).attr("y", y(last[k])).attr("dy", "0.35em").text(OT.L.format(",.1f")(last[k] / 1e6) + " mn");
  });
});

/* Bölge payları */
dash.draw("bolge", (el) => {
  if (!OT.st(el, ["bolge_seri"])) return;
  const rows = dash.data("bolge_seri").data;
  el.replaceChildren();
  const order = ["Asya-Okyanusya", "Avrupa", "Amerika", "Afrika"];
  const yrs = [...new Set(rows.map(r => r.yil))].sort();
  const W = Math.max(280, el.clientWidth), H = 300, m = {l: 40, r: 8, t: 8, b: 26};
  const svg = OT.svg(el, W, H, "Bölge payları");
  const x = d3.scaleBand().domain(yrs).range([m.l, W - m.r]).padding(0.25);
  const y = d3.scaleLinear().domain([0, 100]).range([H - m.b, m.t]);
  svg.append("g").attr("transform", "translate(" + m.l + ",0)").call(d3.axisLeft(y).ticks(5).tickFormat(v => "%" + v)).select(".domain").remove();
  svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")").call(d3.axisBottom(x).tickSizeOuter(0));
  const tip = OT.tip(el);
  yrs.forEach(yr => {
    let acc = 0;
    order.forEach((b, i) => {
      const r = rows.find(z => z.yil === yr && z.bolge === b);
      const y0 = acc; acc += r.pay_pct;
      svg.append("rect").attr("x", x(yr)).attr("width", x.bandwidth()).attr("y", y(acc)).attr("height", Math.max(0, y(y0) - y(acc)))
        .style("fill", dash.colors[i]).style("stroke", "var(--color-panel)")
        .on("pointermove", ev => tip.show(ev, b + ", " + yr, [OT.p1(r.pay_pct) + " pay", OT.m2(r.adet) + " araç"]))
        .on("pointerleave", tip.hide);
      if (r.pay_pct > 8 && x.bandwidth() > 34) svg.append("text").attr("class", "val").style("fill", "var(--color-bg)").attr("text-anchor", "middle")
        .attr("x", x(yr) + x.bandwidth() / 2).attr("y", (y(acc) + y(y0)) / 2).attr("dy", "0.35em").text(OT.L.format(",.0f")(r.pay_pct));
    });
  });
});

/* Avrupa'da üretici grupları */
dash.draw("gruplar", (el) => {
  if (!OT.st(el, ["gruplar"])) return;
  const rows = dash.data("gruplar").data;
  el.replaceChildren();
  const ci = (o) => o === "AB" ? 0 : o === "Çin" ? 1 : (o === "Japonya" || o === "Kore") ? 2 : 3;
  const W = Math.max(280, el.clientWidth), bh = 22, H = rows.length * bh + 24;
  const svg = OT.svg(el, W, H, "Avrupa'da üretici grupları");
  const tmp = svg.append("text").attr("class", "lab");
  const lw = d3.max(rows, r => { tmp.text(r.uretici); return tmp.node().getComputedTextLength(); }) + 10;
  tmp.remove();
  const valw = 118, x = d3.scaleLinear().domain([0, d3.max(rows, r => r.yi_bu)]).range([lw, W - valw]);
  const y = d3.scaleBand().domain(rows.map(r => r.uretici)).range([4, H - 20]).padding(0.2);
  const tip = OT.tip(el);
  const g = svg.selectAll("g.r").data(rows).join("g");
  g.append("text").attr("class", "lab").attr("x", lw - 8).attr("y", r => y(r.uretici) + y.bandwidth() / 2).attr("dy", "0.35em").attr("text-anchor", "end").text(r => r.uretici);
  g.append("rect").attr("x", lw).attr("y", r => y(r.uretici)).attr("height", y.bandwidth()).attr("rx", 2).attr("width", r => Math.max(1, x(r.yi_bu) - lw)).style("fill", r => dash.colors[ci(r.mensei)])
    .on("pointermove", (ev, r) => tip.show(ev, r.uretici, [OT.n(r.yi_bu) + " adet (" + OT.dl("acea", "yiy") + ")", "Geçen yıl: " + OT.n(r.yi_gecen), "Değişim: " + OT.pctc(r.degisim_pct), "Pazar payı: " + OT.p1(r.pay_pct)]))
    .on("pointerleave", tip.hide);
  g.append("text").attr("class", "val").attr("x", r => x(r.yi_bu) + 6).attr("y", r => y(r.uretici) + y.bandwidth() / 2).attr("dy", "0.35em").text(r => OT.mk(r.yi_bu) + "  " + OT.pctc(r.degisim_pct));
  svg.append("g").attr("transform", "translate(0," + (H - 20) + ")").call(d3.axisBottom(x).ticks(Math.max(2, Math.floor((W - lw - valw) / 90))).tickFormat(v => v === 0 ? "0" : OT.mk(v)).tickSizeOuter(0));
});

/* Güç kaynağı */
dash.draw("guc", (el) => {
  if (!OT.st(el, ["guc_pay"])) return;
  const rows = dash.data("guc_pay").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), gh = 44, H = rows.length * gh + 24;
  const svg = OT.svg(el, W, H, "Güç kaynağı payları");
  const tmp = svg.append("text").attr("class", "lab");
  const lw = Math.min(W * 0.42, d3.max(rows, r => { tmp.text(r.guc_kaynagi); return tmp.node().getComputedTextLength(); }) + 10);
  tmp.remove();
  const x = d3.scaleLinear().domain([0, d3.max(rows, r => Math.max(r.pay_2026, r.pay_2025))]).range([lw, W - 54]);
  const y = d3.scaleBand().domain(rows.map(r => r.guc_kaynagi)).range([4, H - 20]).padding(0.18);
  const tip = OT.tip(el);
  rows.forEach(r => {
    const y0 = y(r.guc_kaynagi), b = y.bandwidth() / 2;
    svg.append("text").attr("class", "lab").attr("x", lw - 8).attr("y", y0 + b).attr("dy", "0.35em").attr("text-anchor", "end").text(r.guc_kaynagi);
    [["pay_2025", "var(--cds-chart-muted)", 0], ["pay_2026", dash.colors[0], 1]].forEach(([k, c, j]) => {
      svg.append("rect").attr("x", lw).attr("y", y0 + j * b).attr("height", b - 2).attr("rx", 2).attr("width", Math.max(1, x(r[k]) - lw)).style("fill", c)
        .on("pointermove", ev => tip.show(ev, r.guc_kaynagi, [OT.dl("acea", "yil") + ": " + OT.p1(r.pay_2026), OT.dl("acea", "gy") + ": " + OT.p1(r.pay_2025), OT.n(r.adet_2026) + " adet (" + OT.dl("acea", "yiy") + ")"]))
        .on("pointerleave", tip.hide);
      svg.append("text").attr("class", "val").attr("x", x(r[k]) + 5).attr("y", y0 + j * b + (b - 2) / 2).attr("dy", "0.35em").text(OT.p1(r[k]));
    });
  });
  svg.append("g").attr("transform", "translate(0," + (H - 20) + ")").call(d3.axisBottom(x).ticks(4).tickFormat(v => "%" + v).tickSizeOuter(0));
});

/* OSD: üreticiler */
dash.draw("osdfirma", (el) => {
  if (!OT.st(el, ["osd_firma"])) return;
  const rows = dash.data("osd_firma").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), bh = 26, H = rows.length * bh + 24;
  const svg = OT.svg(el, W, H, "OSD üreticileri");
  const tmp = svg.append("text").attr("class", "lab");
  const lw = d3.max(rows, r => { tmp.text(r.firma); return tmp.node().getComputedTextLength(); }) + 10;
  tmp.remove();
  const valw = 118, x = d3.scaleLinear().domain([0, d3.max(rows, r => r.yi_bu)]).range([lw, W - valw]);
  const y = d3.scaleBand().domain(rows.map(r => r.firma)).range([4, H - 20]).padding(0.2);
  const tip = OT.tip(el);
  const g = svg.selectAll("g.r").data(rows).join("g");
  g.append("text").attr("class", "lab").attr("x", lw - 8).attr("y", r => y(r.firma) + y.bandwidth() / 2).attr("dy", "0.35em").attr("text-anchor", "end").text(r => r.firma);
  g.append("rect").attr("x", lw).attr("y", r => y(r.firma)).attr("height", y.bandwidth()).attr("rx", 2).attr("width", r => Math.max(1, x(r.yi_bu) - lw)).style("fill", r => dash.colors[OSD_GRUP[r.grup]])
    .on("pointermove", (ev, r) => tip.show(ev, r.firma, [OT.n(r.yi_bu) + " adet (" + OT.dl("osd", "yiy") + ")", "Geçen yıl: " + OT.n(r.yi_gecen), "Değişim: " + OT.pctc(r.degisim_pct), "Türkiye payı: " + OT.p1(r.pay_pct), OT.dl("osd", "ay") + ": " + OT.n(r.ay_bu) + " (geçen yıl " + OT.n(r.ay_gecen) + ")", r.tesisler]))
    .on("pointerleave", tip.hide);
  g.append("text").attr("class", "val").attr("x", r => x(r.yi_bu) + 6).attr("y", r => y(r.firma) + y.bandwidth() / 2).attr("dy", "0.35em").text(r => OT.mk(r.yi_bu) + "  " + OT.pctc(r.degisim_pct));
  svg.append("g").attr("transform", "translate(0," + (H - 20) + ")").call(d3.axisBottom(x).ticks(Math.max(2, Math.floor((W - lw - valw) / 90))).tickFormat(v => v === 0 ? "0" : OT.mk(v)).tickSizeOuter(0));
});

/* OSD: aylık üretim */
dash.draw("osdaylik", (el) => {
  if (!OT.st(el, ["osd_aylik"])) return;
  const rows = dash.data("osd_aylik").data.map(r => ({yil: +r.yil, ay: +r.ay, toplam: +r.toplam}));
  el.replaceChildren();
  const AY = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"];
  const W = Math.max(280, el.clientWidth), H = 300, m = {l: 40, r: 44, t: 12, b: 26};
  const svg = OT.svg(el, W, H, "Aylık üretim");
  const x = d3.scalePoint().domain(d3.range(1, 13)).range([m.l, W - m.r]);
  const y = d3.scaleLinear().domain([0, d3.max(rows, r => r.toplam) * 1.08]).nice().range([H - m.b, m.t]);
  svg.append("g").attr("class", "grid").attr("transform", "translate(" + m.l + ",0)").call(d3.axisLeft(y).ticks(5).tickSize(-(W - m.l - m.r)).tickFormat(v => OT.L.format(",.0f")(v / 1e3))).select(".domain").remove();
  svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")").call(d3.axisBottom(x).tickFormat(d => W < 420 && d % 2 === 0 ? "" : AY[d - 1]).tickSizeOuter(0));
  const tip = OT.tip(el);
  const ys = [...new Set(rows.map(r => r.yil))].sort().slice(-3), YC = [["var(--cds-chart-muted)", 2], [dash.colors[1], 2], [dash.colors[0], 3]].slice(3 - ys.length);
  const labs = [];
  ys.map((yr, i) => [yr, YC[i][0], YC[i][1]]).forEach(([yr, c, sw], i) => {
    const d = rows.filter(r => r.yil === yr);
    svg.append("path").attr("fill", "none").attr("stroke-width", sw).style("stroke", c).attr("d", d3.line().x(r => x(r.ay)).y(r => y(r.toplam))(d));
    svg.selectAll("circle.y" + yr).data(d).join("circle").attr("class", "y" + yr).attr("cx", r => x(r.ay)).attr("cy", r => y(r.toplam)).attr("r", 3.5).style("fill", c)
      .on("pointermove", (ev, r) => { const p = rows.find(z => z.yil === r.yil - 1 && z.ay === r.ay); tip.show(ev, AY[r.ay - 1] + " " + r.yil, [OT.n(r.toplam) + " adet"].concat(p ? ["Bir yıl önce: " + OT.n(p.toplam) + " (" + OT.pctc((r.toplam / p.toplam - 1) * 100) + ")"] : [])); })
      .on("pointerleave", tip.hide);
    const last = d[d.length - 1];
    labs.push({x: x(last.ay) + 6, y: y(last.toplam), t: yr});
  });
  labs.sort((a, b) => a.y - b.y).forEach((l, i, a) => { const p = a[i - 1]; if (p && Math.abs(p.x - l.x) < 40 && l.y - p.y < 14) l.y = p.y + 14; });
  labs.forEach(l => svg.append("text").attr("class", "val").attr("x", l.x).attr("y", l.y).attr("dy", "0.35em").text(l.t));
});

/* OSD: iller */
dash.draw("osdil", (el) => {
  if (!OT.st(el, ["osd_il"])) return;
  const rows = dash.data("osd_il").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), bh = 26, H = rows.length * bh + 24;
  const svg = OT.svg(el, W, H, "İllere göre üretim");
  const tmp = svg.append("text").attr("class", "lab");
  const lw = d3.max(rows, r => { tmp.text(r.il); return tmp.node().getComputedTextLength(); }) + 10;
  tmp.remove();
  const valw = 118, x = d3.scaleLinear().domain([0, d3.max(rows, r => r.yi_bu)]).range([lw, W - valw]);
  const y = d3.scaleBand().domain(rows.map(r => r.il)).range([4, H - 20]).padding(0.2);
  const tip = OT.tip(el);
  const g = svg.selectAll("g.r").data(rows).join("g");
  g.append("text").attr("class", "lab").attr("x", lw - 8).attr("y", r => y(r.il) + y.bandwidth() / 2).attr("dy", "0.35em").attr("text-anchor", "end").text(r => r.il);
  g.append("rect").attr("x", lw).attr("y", r => y(r.il)).attr("height", y.bandwidth()).attr("rx", 2).attr("width", r => Math.max(1, x(r.yi_bu) - lw)).style("fill", dash.colors[0])
    .on("pointermove", (ev, r) => tip.show(ev, r.il, [OT.n(r.yi_bu) + " adet (" + OT.dl("osd", "yiy") + ")", "Türkiye payı: " + OT.p1(r.pay_pct), "Değişim: " + OT.pctc(r.degisim_pct), r.firmalar]))
    .on("pointerleave", tip.hide);
  g.append("text").attr("class", "val").attr("x", r => x(r.yi_bu) + 6).attr("y", r => y(r.il) + y.bandwidth() / 2).attr("dy", "0.35em").text(r => OT.mk(r.yi_bu) + "  " + OT.p0(r.pay_pct));
  svg.append("g").attr("transform", "translate(0," + (H - 20) + ")").call(d3.axisBottom(x).ticks(Math.max(2, Math.floor((W - lw - valw) / 90))).tickFormat(v => v === 0 ? "0" : OT.mk(v)).tickSizeOuter(0));
});

/* OSD: araç tipi değişimi */
dash.draw("osdtip", (el) => {
  if (!OT.st(el, ["osd_tip_d"])) return;
  const rows = dash.data("osd_tip_d").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), bh = 30, H = rows.length * bh + 24;
  const svg = OT.svg(el, W, H, "Araç tipine göre değişim");
  const tmp = svg.append("text").attr("class", "lab");
  const lw = d3.max(rows, r => { tmp.text(r.arac_tipi); return tmp.node().getComputedTextLength(); }) + 10;
  tmp.remove();
  const ext = d3.max(rows, r => Math.abs(r.degisim_pct)) * 1.1;
  const x = d3.scaleLinear().domain([-ext, ext]).range([lw + 50, W - 50]);
  const y = d3.scaleBand().domain(rows.map(r => r.arac_tipi)).range([4, H - 20]).padding(0.22);
  const tip = OT.tip(el);
  svg.append("line").attr("x1", x(0)).attr("x2", x(0)).attr("y1", 0).attr("y2", H - 20).style("stroke", "var(--cds-chart-axis)");
  const g = svg.selectAll("g.r").data(rows).join("g");
  g.append("text").attr("class", "lab").attr("x", lw - 8).attr("y", r => y(r.arac_tipi) + y.bandwidth() / 2).attr("dy", "0.35em").attr("text-anchor", "end").text(r => r.arac_tipi);
  g.append("rect").attr("x", r => Math.min(x(0), x(r.degisim_pct))).attr("y", r => y(r.arac_tipi)).attr("height", y.bandwidth()).attr("rx", 2)
    .attr("width", r => Math.max(1, Math.abs(x(r.degisim_pct) - x(0)))).style("fill", r => r.degisim_pct >= 0 ? "var(--color-ok)" : "var(--color-bad)")
    .on("pointermove", (ev, r) => tip.show(ev, r.arac_tipi, [OT.n(r.yi_bu) + " adet (" + OT.dl("osd", "yil") + ")", "Geçen yıl: " + OT.n(r.yi_gecen), "Değişim: " + OT.pctc(r.degisim_pct)]))
    .on("pointerleave", tip.hide);
  g.append("text").attr("class", "val").attr("text-anchor", r => r.degisim_pct >= 0 ? "start" : "end")
    .attr("x", r => x(r.degisim_pct) + (r.degisim_pct >= 0 ? 5 : -5)).attr("y", r => y(r.arac_tipi) + y.bandwidth() / 2).attr("dy", "0.35em").text(r => OT.pctc(r.degisim_pct));
  svg.append("g").attr("transform", "translate(0," + (H - 20) + ")").call(d3.axisBottom(x).ticks(5).tickFormat(v => (v < 0 ? "-%" : "%") + Math.abs(v)).tickSizeOuter(0));
});

/* Elektrikli: ortak yatay çubuk */
OT.hbar = function (el, rows, o) {
  el.replaceChildren();
  const top = o.ref != null ? 18 : 0;
  const W = Math.max(280, el.clientWidth), bh = o.bh || 24, H = rows.length * bh + 24 + top;
  const svg = OT.svg(el, W, H, o.label);
  const tmp = svg.append("text").attr("class", "lab");
  const lw = d3.max(rows, r => { tmp.text(o.name(r)); return tmp.node().getComputedTextLength(); }) + 10;
  tmp.remove();
  const valw = o.valw || 70, tot = r => d3.sum(o.parts, p => p.v(r));
  const sw = o.side && W >= (o.side.min || 760) ? Math.round(W * o.side.f) : 0;
  const x = d3.scaleLinear().domain([0, o.max || d3.max(rows, tot)]).range([lw, W - valw - sw]);
  const y = d3.scaleBand().domain(rows.map(o.name)).range([4 + top, H - 20]).padding(0.2);
  const tip = OT.tip(el);
  const g = svg.selectAll("g.r").data(rows).join("g");
  g.append("text").attr("class", "lab").attr("x", lw - 8).attr("y", r => y(o.name(r)) + y.bandwidth() / 2).attr("dy", "0.35em").attr("text-anchor", "end")
    .style("font-weight", r => o.hl && o.hl(r) ? 600 : null).text(o.name);
  o.parts.forEach((p, i) => {
    g.append("rect").attr("x", r => x(d3.sum(o.parts.slice(0, i), q => q.v(r)))).attr("y", r => y(o.name(r))).attr("height", y.bandwidth()).attr("rx", 2)
      .attr("width", r => Math.max(p.v(r) > 0 ? 1 : 0, x(p.v(r)) - lw)).style("fill", r => p.c(r))
      .on("pointermove", (ev, r) => tip.show(ev, o.name(r), o.tip(r))).on("pointerleave", tip.hide);
  });
  g.append("text").attr("class", "val").attr("x", r => x(tot(r)) + 6).attr("y", r => y(o.name(r)) + y.bandwidth() / 2).attr("dy", "0.35em").text(o.val);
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
  }
  if (o.ref != null) {
    svg.append("line").attr("x1", x(o.ref)).attr("x2", x(o.ref)).attr("y1", top - 2).attr("y2", H - 20).style("stroke", "var(--cds-chart-axis)").attr("stroke-dasharray", "4 3");
    svg.append("text").attr("class", "val").attr("text-anchor", "middle").attr("x", x(o.ref)).attr("y", 6).attr("dy", "0.35em").text(o.refLab);
  }
  svg.append("g").attr("transform", "translate(0," + (H - 20) + ")").call(d3.axisBottom(x).ticks(Math.max(2, Math.floor((W - lw - valw) / 80))).tickFormat(o.axis).tickSizeOuter(0));
};

/* Elektrikli: ülke payı */
dash.draw("evpay", (el) => {
  if (!OT.st(el, ["ev_ulke25", "ev_ozet"])) return;
  const rows = dash.data("ev_ulke25").data, w = dash.data("ev_ozet").data[0];
  OT.hbar(el, rows, {label: "Ülkelerin elektrikli satış payı", bh: 22, max: 100, name: r => r.ulke, hl: r => r.ulke === "Türkiye",
    parts: [{v: r => r.pay_pct, c: r => r.ulke === "Türkiye" ? dash.colors[1] : dash.colors[0]}],
    tip: r => ["Satış payı: " + OT.p0(r.pay_pct), OT.n(r.satis_ev) + " elektrikli satış", "Tam elektrikli: " + OT.n(r.bev) + ", şarjlı hibrit: " + OT.n(r.phev), "Yoldaki elektrikli: " + OT.mk(r.stok)],
    val: r => OT.p0(r.pay_pct), axis: v => "%" + v, ref: w.dunya_pay, refLab: "Dünya " + OT.p0(w.dunya_pay), valw: 44});
});

/* Elektrikli: dünya markaları */
const EV_MENSE = {"Çin": 0, "ABD": 2, "Almanya": 1};
dash.draw("evmarkad", (el) => {
  if (!OT.st(el, ["ev_marka_d"])) return;
  const rows = dash.data("ev_marka_d").data;
  OT.hbar(el, rows, {label: "Dünyada en çok elektrikli satan markalar", name: r => r.marka, valw: 104,
    parts: [{v: r => r.satis, c: r => dash.colors[EV_MENSE[r.mense] != null ? EV_MENSE[r.mense] : 3]}],
    tip: r => [OT.n(r.satis) + " adet (2025)", "Dünya payı: " + OT.p1(r.pay_pct), "2024'e göre: " + OT.pctc(r.degisim_pct), "Menşe: " + r.mense].concat(r.bev_pay != null ? ["Tam elektrikli oranı: " + OT.p1(r.bev_pay)] : []).concat(r.not ? [r.not] : []),
    val: r => OT.p1(r.pay_pct) + "  " + OT.pctc(r.degisim_pct), axis: v => v === 0 ? "0" : OT.mk(v)});
});

/* Elektrikli: batarya kimyası yıllara göre */
dash.draw("kimyayil", (el) => {
  if (!OT.st(el, ["kimya_yil"])) return;
  const rows = dash.data("kimya_yil").data;
  const K = [["lfp", dash.colors[0], 1], ["yuksek", dash.colors[2], 1], ["dusuk", dash.colors[2], 0.45], ["bilinmeyen", "var(--cds-chart-muted)", 1]];
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), H = 320, m = {l: 34, r: 8, t: 22, b: 26};
  const svg = OT.svg(el, W, H, "Batarya kimyası payları");
  const x = d3.scaleBand().domain(rows.map(r => r.yil)).range([m.l, W - m.r]).padding(0.2);
  const y = d3.scaleLinear().domain([0, 100]).range([H - m.b, m.t]);
  svg.append("g").attr("class", "grid").attr("transform", "translate(" + m.l + ",0)").call(d3.axisLeft(y).ticks(5).tickSize(-(W - m.l - m.r)).tickFormat(v => "%" + v)).select(".domain").remove();
  svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")").call(d3.axisBottom(x).tickFormat(d => W < 460 ? "'" + String(d).slice(2) : d).tickSizeOuter(0));
  const tip = OT.tip(el);
  const show = (ev, d) => tip.show(ev, String(d.yil), (d.eksik ? ["LFP: %55'in üzerinde (IEA metni)", "Nikelli pay yayımlanmadı"] : ["LFP: " + OT.p0(d.lfp), "Yüksek nikel: " + OT.p0(d.yuksek), "Düşük nikel: " + OT.p0(d.dusuk)].concat(d.diger ? ["Diğer: " + OT.p0(d.diger)] : [])).concat(["Kaynak: " + d.kaynak]).concat(d.not ? [d.not] : []));
  const st = d3.stack().keys(K.map(k => k[0])).value((d, k) => d[k] || 0)(rows);
  st.forEach((s, i) => svg.append("g").selectAll("rect").data(s).join("rect").attr("x", d => x(d.data.yil)).attr("width", x.bandwidth())
    .attr("y", d => y(Math.min(100, d[1]))).attr("height", d => Math.max(0, y(d[0]) - y(Math.min(100, d[1])))).style("fill", K[i][1]).style("fill-opacity", d => K[i][0] === "lfp" && d.data.eksik ? 0.6 : K[i][2])
    .on("pointermove", (ev, d) => show(ev, d.data)).on("pointerleave", tip.hide));
  const xb = (x(2021) + x.bandwidth() + x(2022)) / 2;
  svg.append("line").attr("x1", xb).attr("x2", xb).attr("y1", m.t - 4).attr("y2", H - m.b).style("stroke", "var(--cds-chart-axis)").attr("stroke-dasharray", "4 3");
  svg.selectAll("text.lf").data(rows).join("text").attr("class", "val").attr("text-anchor", "middle").attr("x", r => x(r.yil) + x.bandwidth() / 2).attr("y", m.t - 6)
    .text(r => (r.eksik ? ">" : "") + OT.p0(r.lfp));
});

/* Elektrikli: batarya kimyası bölgeler */
dash.draw("kimyabolge", (el) => {
  if (!OT.st(el, ["kimya_bolge"])) return;
  const rows = dash.data("kimya_bolge").data;
  OT.hbar(el, rows, {label: "2025 bölgelere göre batarya kimyası", bh: 30, max: 100, name: r => r.bolge, valw: 72,
    parts: [{v: r => r.lfp, c: () => dash.colors[0]}, {v: r => r.yuksek, c: () => dash.colors[2]}, {v: r => r.dusuk, c: () => "color-mix(in srgb, " + dash.colors[2] + " 45%, transparent)"}],
    tip: r => ["LFP: " + OT.p1(r.lfp), "Yüksek nikel: " + OT.p1(r.yuksek), "Düşük nikel: " + OT.p1(r.dusuk)],
    val: r => "LFP " + OT.p0(r.lfp), axis: v => "%" + v});
});

/* Üreticiler: yıllara göre çok çizgili grafik, ortak eksen, görünüm düğmeleri.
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

/* Üreticiler: 2025 sıralaması, sağda rakama giren markalar.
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

/* Elektrikli: batarya payı yıllara göre */
dash.draw("batyil", (el) => {
  if (!OT.st(el, ["batarya_yil"])) return;
  const rows = dash.data("batarya_yil").data;
  const K = [["CATL", dash.colors[0], 1], ["BYD", dash.colors[1], 1], ["Diğer Çinli", dash.colors[0], 0.45], ["Kore", dash.colors[2], 1], ["Japonya", dash.colors[3], 1], ["Diğer", "var(--cds-chart-muted)", 1]];
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), H = 320, m = {l: 34, r: 8, t: 22, b: 26};
  const svg = OT.svg(el, W, H, "Batarya üretici payları");
  const x = d3.scaleBand().domain(rows.map(r => r.yil)).range([m.l, W - m.r]).padding(0.2);
  const y = d3.scaleLinear().domain([0, 100]).range([H - m.b, m.t]);
  svg.append("g").attr("class", "grid").attr("transform", "translate(" + m.l + ",0)").call(d3.axisLeft(y).ticks(5).tickSize(-(W - m.l - m.r)).tickFormat(v => "%" + v)).select(".domain").remove();
  svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")").call(d3.axisBottom(x).tickFormat(d => W < 460 ? "'" + String(d).slice(2) : d).tickSizeOuter(0));
  const tip = OT.tip(el);
  const show = (ev, d) => tip.show(ev, String(d.yil), ["CATL + BYD: " + (d.byd_var ? OT.p1(d.catl_byd) : "BYD payı doğrulanamadı")].concat(d.detay.map(t => t.ad + ": " + OT.p1(t.pay) + (t.gwh != null ? " (" + OT.L.format(",.1f")(t.gwh) + " GWh)" : ""))));
  const st = d3.stack().keys(K.map(k => k[0]))(rows);
  st.forEach((s, i) => svg.append("g").selectAll("rect").data(s).join("rect").attr("x", d => x(d.data.yil)).attr("width", x.bandwidth())
    .attr("y", d => y(d[1])).attr("height", d => Math.max(0, y(d[0]) - y(d[1]))).style("fill", K[i][1]).style("fill-opacity", K[i][2])
    .on("pointermove", (ev, d) => show(ev, d.data)).on("pointerleave", tip.hide));
  svg.selectAll("text.cb").data(rows).join("text").attr("class", "val").attr("text-anchor", "middle").attr("x", r => x(r.yil) + x.bandwidth() / 2).attr("y", m.t - 6)
    .text(r => r.byd_var ? OT.p0(r.catl_byd) : "?");
});

/* Elektrikli: 2025 batarya üreticileri */
dash.draw("bat25", (el) => {
  if (!OT.st(el, ["batarya_25"])) return;
  const rows = dash.data("batarya_25").data, U = {"Çin": 0, "Kore": 2, "Japonya": 3};
  OT.hbar(el, rows, {label: "2025 batarya üreticileri", bh: 24, name: r => r.ad, valw: 112,
    parts: [{v: r => r.pay, c: r => U[r.ulke] != null ? dash.colors[U[r.ulke]] : "var(--cds-chart-muted)"}],
    tip: r => [OT.p1(r.pay) + " pay", OT.L.format(",.1f")(r.gwh) + " GWh"].concat(r.ulke ? ["Ülke: " + r.ulke] : ["İlk 10 dışındaki tüm üreticiler"]),
    val: r => OT.p1(r.pay) + "  " + OT.L.format(",.0f")(r.gwh) + " GWh", axis: v => "%" + v});
});

/* Elektrikli: yıllık satış */
dash.draw("evyil", (el) => {
  if (!OT.st(el, ["ev_bolge_yil"])) return;
  const rows = dash.data("ev_bolge_yil").data, keys = [["cin", "Çin"], ["avrupa", "Avrupa"], ["abd", "ABD"], ["diger", "Diğer"]];
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), H = 300, m = {l: 36, r: 12, t: 12, b: 26};
  const svg = OT.svg(el, W, H, "Bölgelere göre elektrikli satış");
  const x = d3.scaleBand().domain(rows.map(r => r.yil)).range([m.l, W - m.r]).padding(0.2);
  const y = d3.scaleLinear().domain([0, d3.max(rows, r => r.dunya) * 1.05]).nice().range([H - m.b, m.t]);
  svg.append("g").attr("class", "grid").attr("transform", "translate(" + m.l + ",0)").call(d3.axisLeft(y).ticks(5).tickSize(-(W - m.l - m.r)).tickFormat(v => OT.L.format(",.0f")(v / 1e6))).select(".domain").remove();
  svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")").call(d3.axisBottom(x).tickFormat(d => W < 460 ? "'" + String(d).slice(2) : d).tickSizeOuter(0));
  const st = d3.stack().keys(keys.map(k => k[0]))(rows), tip = OT.tip(el);
  st.forEach((s, i) => svg.append("g").selectAll("rect").data(s).join("rect").attr("x", d => x(d.data.yil)).attr("width", x.bandwidth())
    .attr("y", d => y(d[1])).attr("height", d => Math.max(0, y(d[0]) - y(d[1]))).style("fill", dash.colors[i])
    .on("pointermove", (ev, d) => tip.show(ev, String(d.data.yil), ["Dünya: " + OT.m(d.data.dunya)].concat(keys.map(k => k[1] + ": " + OT.mk(d.data[k[0]]) + " (" + OT.p0(d.data[k[0]] / d.data.dunya * 100) + ")"))))
    .on("pointerleave", tip.hide));
  const last = rows[rows.length - 1];
  svg.append("text").attr("class", "val").attr("text-anchor", "end").attr("x", x(last.yil) + x.bandwidth()).attr("y", y(last.dunya) - 5).text(OT.L.format(",.0f")(last.dunya / 1e6) + " mn");
});

/* Elektrikli: BEV ve PHEV */
dash.draw("evtip", (el) => {
  if (!OT.st(el, ["ev_buyuk"])) return;
  const rows = dash.data("ev_buyuk").data;
  OT.hbar(el, rows, {label: "Tam elektrikli ve şarjlı hibrit", name: r => r.ulke, hl: r => r.ulke === "Türkiye", valw: 92,
    parts: [{v: r => r.bev, c: () => dash.colors[0]}, {v: r => r.phev, c: () => dash.colors[2]}],
    tip: r => [OT.n(r.toplam) + " elektrikli (dünyada " + OT.rank(r.sira) + ")", "Tam elektrikli: " + OT.n(r.bev), "Şarjlı hibrit: " + OT.n(r.phev)],
    val: r => OT.mk(r.toplam) + "  " + OT.p0(r.bev_pay), axis: v => v === 0 ? "0" : OT.mk(v)});
});

/* Elektrikli: Türkiye payı */
dash.draw("evtr", (el) => {
  if (!OT.st(el, ["ev_tr_yil"])) return;
  const rows = dash.data("ev_tr_yil").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), H = 300, m = {l: 36, r: 8, t: 18, b: 26};
  const svg = OT.svg(el, W, H, "Türkiye elektrikli payı");
  const x = d3.scaleBand().domain(rows.map(r => r.etiket)).range([m.l, W - m.r]).padding(0.2);
  const y = d3.scaleLinear().domain([0, d3.max(rows, r => r.pay_pct) * 1.12]).nice().range([H - m.b, m.t]);
  svg.append("g").attr("class", "grid").attr("transform", "translate(" + m.l + ",0)").call(d3.axisLeft(y).ticks(5).tickSize(-(W - m.l - m.r)).tickFormat(v => "%" + v)).select(".domain").remove();
  svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")").call(d3.axisBottom(x).tickFormat(d => d.length === 4 ? "'" + d.slice(2) : "'" + d.slice(2, 4) + "*").tickSizeOuter(0));
  const tip = OT.tip(el);
  svg.selectAll("rect.b").data(rows).join("rect").attr("class", "b").attr("x", r => x(r.etiket)).attr("width", x.bandwidth()).attr("rx", 2)
    .attr("y", r => y(r.pay_pct)).attr("height", r => y(0) - y(r.pay_pct)).style("fill", r => r.kaynak === "IEA" ? dash.colors[0] : dash.colors[1])
    .on("pointermove", (ev, r) => tip.show(ev, r.etiket.endsWith("*") ? OT.dl("odmd", "yiy") : r.etiket, ["Satış payı: " + OT.p1(r.pay_pct), OT.n(r.adet) + " adet", "Kaynak: " + r.kaynak]))
    .on("pointerleave", tip.hide);
  svg.selectAll("text.v").data(rows.filter(r => r.pay_pct >= 1)).join("text").attr("class", "val").attr("text-anchor", "middle")
    .attr("x", r => x(r.etiket) + x.bandwidth() / 2).attr("y", r => y(r.pay_pct) - 5).text(r => OT.p0(r.pay_pct));
});

/* Elektrikli: Türkiye motor tipi */
dash.draw("evmotor", (el) => {
  if (!OT.st(el, ["ev_motor"])) return;
  const rows = dash.data("ev_motor").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), bh = 44, H = rows.length * bh + 24;
  const svg = OT.svg(el, W, H, "Motor tipine göre otomobil satışı");
  const lw = 72, valw = 112, x = d3.scaleLinear().domain([0, d3.max(rows, r => Math.max(r.yi_gecen, r.yi_bu))]).range([lw, W - valw]);
  const y = d3.scaleBand().domain(rows.map(r => r.grup)).range([4, H - 20]).padding(0.18), h = y.bandwidth() / 2;
  const tip = OT.tip(el), show = (ev, r) => tip.show(ev, r.grup, [OT.dl("odmd", "yil") + ": " + OT.n(r.yi_bu) + " (" + OT.p1(r.pay_2026) + ")", OT.dl("odmd", "gy") + ": " + OT.n(r.yi_gecen) + " (" + OT.p1(r.pay_2025) + ")", "Değişim: " + OT.pctc(r.degisim_pct)].concat(r.alt));
  const g = svg.selectAll("g.r").data(rows).join("g");
  g.append("text").attr("class", "lab").attr("x", lw - 8).attr("y", r => y(r.grup) + h).attr("dy", "0.35em").attr("text-anchor", "end").text(r => r.grup);
  g.append("rect").attr("x", lw).attr("y", r => y(r.grup)).attr("height", h - 1).attr("rx", 2).attr("width", r => Math.max(1, x(r.yi_gecen) - lw)).style("fill", "var(--cds-chart-muted)").on("pointermove", show).on("pointerleave", tip.hide);
  g.append("rect").attr("x", lw).attr("y", r => y(r.grup) + h).attr("height", h - 1).attr("rx", 2).attr("width", r => Math.max(1, x(r.yi_bu) - lw)).style("fill", dash.colors[0]).on("pointermove", show).on("pointerleave", tip.hide);
  g.append("text").attr("class", "val").attr("x", r => x(Math.max(r.yi_gecen, r.yi_bu)) + 6).attr("y", r => y(r.grup) + h).attr("dy", "0.35em").text(r => OT.p1(r.pay_2026) + "  " + OT.pctc(r.degisim_pct));
  svg.append("g").attr("transform", "translate(0," + (H - 20) + ")").call(d3.axisBottom(x).ticks(Math.max(2, Math.floor((W - lw - valw) / 80))).tickFormat(v => v === 0 ? "0" : OT.mk(v)).tickSizeOuter(0));
});

/* Elektrikli: şarj noktası */
dash.draw("evsarj", (el) => {
  if (!OT.st(el, ["ev_sarj"])) return;
  const rows = dash.data("ev_sarj").data;
  OT.hbar(el, rows, {label: "Halka açık şarj noktası", name: r => r.ulke, hl: r => r.ulke === "Türkiye", valw: 60,
    parts: [{v: r => r.yavas, c: () => "var(--cds-chart-muted)"}, {v: r => r.hizli, c: () => dash.colors[0]}, {v: r => r.ultra, c: () => dash.colors[1]}],
    tip: r => [OT.n(r.toplam) + " şarj noktası (dünyada " + OT.rank(r.sira) + ")", "Yavaş: " + OT.n(r.yavas), "Hızlı: " + OT.n(r.hizli), "Ultra hızlı: " + OT.n(r.ultra)],
    val: r => OT.mk(r.toplam), axis: v => v === 0 ? "0" : OT.mk(v)});
});

/* Elektrikli: Türkiye marka */
dash.draw("evmarka", (el) => {
  if (!OT.st(el, ["ev_marka"])) return;
  const rows = dash.data("ev_marka").data;
  OT.hbar(el, rows, {label: "Tamamen elektrikli markalar", bh: 30, name: r => r.marka, valw: 100,
    parts: [{v: r => r.adet, c: r => r.marka === "Diğer markalar" ? "var(--cds-chart-muted)" : dash.colors[0]}],
    tip: r => [OT.n(r.adet) + " adet, " + OT.dl("odmd", "yiy"), "Tam elektrikli pazar payı: " + OT.p1(r.pay_pct)].concat(r.kasim != null ? [OT.dl("odmd", "ay") + ": " + OT.n(r.kasim)] : []).concat(r.uretim ? [r.uretim + " üretim"] : []).concat(r.not ? [r.not] : []),
    val: r => OT.mk(r.adet) + "  " + OT.p0(r.pay_pct), axis: v => v === 0 ? "0" : OT.mk(v)});
});

/* Modeller: yılın 1 numarası */
const MODEL_RENK = {"Ford F-Serisi": 3, "Toyota Corolla": 1, "Toyota RAV4": 0, "Tesla Model Y": 2};
dash.draw("modellider", (el) => {
  if (!OT.st(el, ["model_lider"])) return;
  const rows = dash.data("model_lider").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), H = 320, m = {l: 40, r: 8, t: 26, b: 26};
  const svg = OT.svg(el, W, H, "Yılın 1 numarası");
  const x = d3.scaleBand().domain(rows.map(r => r.yil)).range([m.l, W - m.r]).padding(0.22);
  const y = d3.scaleLinear().domain([0, d3.max(rows, r => r.adet || 0) * 1.12]).nice().range([H - m.b, m.t]);
  svg.append("g").attr("class", "grid").attr("transform", "translate(" + m.l + ",0)").call(d3.axisLeft(y).ticks(5).tickSize(-(W - m.l - m.r)).tickFormat(v => v === 0 ? "0" : OT.L.format(",.1f")(v / 1e6))).select(".domain").remove();
  svg.append("g").attr("transform", "translate(0," + (H - m.b) + ")").call(d3.axisBottom(x).tickFormat(d => W < 480 ? "'" + String(d).slice(2) : d).tickSizeOuter(0));
  const tip = OT.tip(el), c = r => dash.colors[MODEL_RENK[r.model] != null ? MODEL_RENK[r.model] : 4];
  const show = (ev, r) => tip.show(ev, r.yil + ": " + r.model + (r.tartismali ? " *" : ""), [r.adet != null ? OT.n(r.adet) + " adet" : "Kesin rakam yok", "Kaynak: " + r.kaynak,
    "İkinci: " + r.ikinci + (r.ikinci_adet != null ? " (" + OT.n(r.ikinci_adet) + ")" : "")].concat(r.not ? [r.not] : []));
  const g = svg.selectAll("g.b").data(rows).join("g");
  g.filter(r => r.adet != null).append("rect").attr("x", r => x(r.yil)).attr("width", x.bandwidth()).attr("rx", 2).attr("y", r => y(r.adet)).attr("height", r => y(0) - y(r.adet))
    .style("fill", c).on("pointermove", show).on("pointerleave", tip.hide);
  g.filter(r => r.adet == null).append("rect").attr("x", r => x(r.yil)).attr("width", x.bandwidth()).attr("rx", 2).attr("y", y(1e6)).attr("height", y(0) - y(1e6))
    .style("fill", "none").style("stroke", c).attr("stroke-dasharray", "4 3").attr("stroke-width", 1.5).on("pointermove", show).on("pointerleave", tip.hide);
  g.append("text").attr("class", "val").attr("text-anchor", "middle").attr("x", r => x(r.yil) + x.bandwidth() / 2).attr("y", r => y(r.adet != null ? r.adet : 1e6) - 6)
    .text(r => (r.adet != null ? OT.L.format(",.2f")(r.adet / 1e6) : "?") + (r.tartismali ? "*" : ""));
});

/* Modeller: 2024 ilk 10 */
dash.draw("model24", (el) => {
  if (!OT.st(el, ["model_2024_d"])) return;
  const rows = dash.data("model_2024_d").data;
  el.replaceChildren();
  const W = Math.max(280, el.clientWidth), bh = 28, H = rows.length * bh + 8;
  const svg = OT.svg(el, W, H, "2024 ilk 10 model");
  const ad = r => r.sira + ". " + r.model;
  const tmp = svg.append("text").attr("class", "lab");
  const lw = d3.max(rows, r => { tmp.text(ad(r)); return tmp.node().getComputedTextLength(); }) + 10;
  tmp.remove();
  const mc = r => /^Elektrikli/.test(r.motor) ? dash.colors[0] : /Şarjlı/.test(r.motor) ? dash.colors[2] : "var(--cds-chart-muted)";
  const x = d3.scaleLinear().domain([0, d3.max(rows, r => r.adet || 0)]).range([lw, Math.max(lw + 60, W * 0.62)]);
  const y = d3.scaleBand().domain(rows.map(ad)).range([4, H - 4]).padding(0.22);
  const tip = OT.tip(el);
  const g = svg.selectAll("g.r").data(rows).join("g").on("pointermove", (ev, r) => tip.show(ev, ad(r), [r.adet != null ? OT.n(r.adet) + " adet" : "Adet kaynakta açıklanmadı", "Motor: " + r.motor])).on("pointerleave", tip.hide);
  g.append("text").attr("class", "lab").attr("x", lw - 8).attr("y", r => y(ad(r)) + y.bandwidth() / 2).attr("dy", "0.35em").attr("text-anchor", "end").text(ad);
  g.filter(r => r.adet != null).append("rect").attr("x", lw).attr("y", r => y(ad(r))).attr("height", y.bandwidth()).attr("rx", 2).attr("width", r => x(r.adet) - lw).style("fill", mc);
  g.filter(r => r.adet == null).append("rect").attr("x", lw).attr("y", r => y(ad(r)) + y.bandwidth() / 2 - 5).attr("width", 10).attr("height", 10).attr("rx", 2).style("fill", mc);
  g.append("text").attr("class", "val").attr("x", r => r.adet != null ? x(r.adet) + 6 : lw + 16).attr("y", r => y(ad(r)) + y.bandwidth() / 2).attr("dy", "0.35em")
    .text(r => (r.adet != null ? OT.mk(r.adet) + "  " : "") + r.motor);
});

/* Mini özet şeridi: büyük kartlar sabit çubuğun altına girince görünür */
(function () {
  const k = document.getElementById("kartlar"), mini = document.getElementById("ot-mini"), bar = document.getElementById("ust");
  if (!k || !mini || !bar || !("IntersectionObserver" in window)) return;
  const io = new IntersectionObserver(es => { const e = es[es.length - 1]; mini.hidden = e.isIntersecting || e.boundingClientRect.top > 0; },
    {rootMargin: "-" + Math.round(bar.offsetHeight || 56) + "px 0px 0px 0px", threshold: 0});
  io.observe(k);
})();
/* Bölüm menüsü */
document.querySelectorAll("#bolumler button").forEach(b => b.addEventListener("click", () => {
  const h = document.getElementById(b.dataset.hedef); if (h) h.scrollIntoView({behavior: "smooth", block: "start"});
}));
/* Tablo ve bölge filtresi */
(function () {
  window.OT_BOLGE = "";
  document.querySelectorAll("#ot-bolge").forEach(s => s.addEventListener("change", () => { window.OT_BOLGE = s.value; dash.draw("tablo"); }));
})();
dash.draw("tablo", (tb) => {
  const d = dash.data("ulke25");
  if (d.status !== "ok") { tb.replaceChildren(); const tr = document.createElement("tr"), td = document.createElement("td"); td.colSpan = 9; td.textContent = d.status === "loading" ? "Yükleniyor" : "Tablo yüklenemedi."; tr.appendChild(td); tb.appendChild(tr); return; }
  const rows = d.data.filter(r => !window.OT_BOLGE || r.bolge === window.OT_BOLGE);
  tb.replaceChildren(...rows.map(r => {
    const tr = document.createElement("tr"); if (r.ulke === "Türkiye") tr.className = "tr-hl";
    const cells = [r.sira, r.ulke, OT.n(r.adet_2019), OT.n(r.adet_2023), OT.n(r.adet_2024), OT.n(r.adet_2025), r.degisim_24_pct == null ? "" : r.adet_2025 === 0 ? "üretim yok" : OT.pctc(r.degisim_24_pct), OT.p1(r.pay_pct), r.kapsam];
    cells.forEach((c, i) => { const td = document.createElement("td"); td.textContent = c; if (i === 6 && r.degisim_24_pct != null && r.adet_2025 !== 0) td.className = r.degisim_24_pct >= 0 ? "ot-up" : "ot-down"; tr.appendChild(td); });
    return tr;
  }));
});
