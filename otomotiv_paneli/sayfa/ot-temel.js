(function(){
  var L = d3.formatLocale({decimal:",",thousands:".",grouping:[3],currency:["","₺"]});
  var f0 = L.format(",.0f"), f1 = L.format(",.1f"), f2 = L.format(",.2f");
  window.OT = {
    L: L,
    n: function(x){ return f0(x); },
    m: function(x){ return f1(x/1e6) + " milyon"; },
    m2: function(x){ return f2(x/1e6) + " milyon"; },
    mk: function(x){ return x>=1e6 ? f1(x/1e6)+" mn" : f0(x/1e3)+" bin"; },
    p0: function(x){ return "%" + f0(x); },
    p1: function(x){ return "%" + f1(x); },
    pct: function(x){ return (x>=0?"%":"-%") + f1(Math.abs(x)) + (x>=0?" artış":" düşüş"); },
    pctc: function(x){ return (x>=0?"+":"-") + "%" + f1(Math.abs(x)); },
    rank: function(x){ return f0(x) + "."; },
    st: function(el, ids){
      var bad = null, loading = false;
      ids.forEach(function(id){ var s = dash.data(id).status; if (s==="loading") loading = true; else if (s!=="ok" && s!=="connect" && s!=="declined") bad = s; });
      if (loading){ el.replaceChildren(); el.classList.add("dash-skeleton"); return false; }
      el.classList.remove("dash-skeleton");
      if (bad || ids.some(function(id){ return dash.data(id).status!=="ok"; })){
        var d = document.createElement("div"); d.className="ot-err"; d.textContent="Bu grafiğin verisi yüklenemedi."; el.replaceChildren(d); return false;
      }
      return true;
    },
    tip: function(box){
      var t = document.createElement("div"); t.className="ot-tip"; t.hidden=true; box.appendChild(t);
      return {
        show: function(ev, title, lines){
          t.replaceChildren(); var b=document.createElement("b"); b.textContent=title; t.appendChild(b);
          lines.forEach(function(l){ var s=document.createElement("span"); s.textContent=l; t.appendChild(s); t.appendChild(document.createElement("br")); });
          t.hidden=false;
          var r = box.getBoundingClientRect(), x = ev.clientX - r.left + 12, y = ev.clientY - r.top + 12;
          var w = t.offsetWidth, h = t.offsetHeight;
          if (x + w > box.clientWidth) x = Math.max(0, ev.clientX - r.left - w - 12);
          if (y + h > box.clientHeight) y = Math.max(0, ev.clientY - r.top - h - 12);
          t.style.left = x+"px"; t.style.top = y+"px";
        },
        hide: function(){ t.hidden=true; }
      };
    },
    svg: function(el, w, h, label){
      var s = d3.select(el).append("svg").attr("viewBox","0 0 "+w+" "+h).attr("height",h).attr("role","img");
      if (label) s.attr("aria-label", label);
      return s;
    },
    regionColor: { "Asya-Okyanusya":0, "Avrupa":1, "Amerika":2, "Afrika":3 },
    t: function(x){ return String(x); },
    AYLAR: ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"],
    /* Donem: aylik CSV'lerin "donem" (YYYY-AA) ve "bulten" sutunlarindan etiketler */
    dn: function(rows){
      var r = (rows && rows[0]) || {}, p = String(r.donem || "").split("-"), y = +p[0], m = +p[1];
      if (!y || !m || m < 1 || m > 12) return [{ay: "?", yil: "?", gy: "?", yi: "?", yiy: "?", ayy: "?", bulten: r.bulten || "?"}];
      var A = window.OT.AYLAR, yi = m === 1 ? "Ocak" : "Ocak-" + A[m - 1];
      return [{ay: A[m - 1], yil: String(y), gy: String(y - 1), yi: yi, yiy: yi + " " + y, ayy: A[m - 1] + " " + y, bulten: r.bulten || "?"}];
    },
    /* Ipucu metinleri icin donem etiketi (cizim aninda okunur) */
    dl: function(src, k){ var d = dash.data("dn_" + src); return d && d.status === "ok" && d.data && d.data[0] ? d.data[0][k] : ""; }
  };
})();

/* Hesaplar: OICA üretim tablosundan */
dash.calc("ulke25", {
  inputs: ["uretim"],
  title: "Ülkeler, 2025 sıralaması",
  description: "OICA ülke satırları; dünya payı OICA dünya toplamına göre, değişim 2024'e göre.",
  fn: (uretim) => {
    const by = {}; let world = 0;
    uretim.forEach(r => {
      const y = +r.yil, a = +r.adet;
      if (r.duzey === "world" && y === 2025) world = a;
      if (r.duzey !== "country" || r.ulke === "Diğer Asya-Okyanusya") return;
      (by[r.ulke] = by[r.ulke] || {ulke: r.ulke, bolge: r.bolge, kapsam: r.kapsam || "tüm araçlar"})["adet_" + y] = a;
    });
    const rows = Object.values(by).sort((a, b) => b.adet_2025 - a.adet_2025);
    return rows.map((r, i) => ({
      sira: i + 1, ulke: r.ulke, bolge: r.bolge, kapsam: r.kapsam,
      adet_2019: r.adet_2019, adet_2021: r.adet_2021, adet_2022: r.adet_2022, adet_2023: r.adet_2023, adet_2024: r.adet_2024, adet_2025: r.adet_2025,
      degisim_24_pct: r.adet_2024 ? (r.adet_2025 / r.adet_2024 - 1) * 100 : null,
      pay_pct: r.adet_2025 / world * 100
    }));
  }
});

dash.calc("ozet", {
  inputs: ["uretim"],
  title: "Özet rakamlar",
  description: "Dünya toplamı, Çin'in payı ve artıştaki katkısı, Türkiye'nin sırası.",
  fn: (uretim) => {
    const g = (n, y) => { const r = uretim.find(x => x.ulke === n && +x.yil === y); return r ? +r.adet : null; };
    const w25 = g("Dünya", 2025), w24 = g("Dünya", 2024), c25 = g("Çin", 2025), c24 = g("Çin", 2024);
    const ranks = uretim.filter(x => x.duzey === "country" && x.ulke !== "Diğer Asya-Okyanusya" && +x.yil === 2025).sort((a, b) => +b.adet - +a.adet);
    const tr = g("Türkiye", 2025), tr24 = g("Türkiye", 2024);
    return [{
      dunya_2025: w25, dunya_2024: w24, dunya_degisim_pct: (w25 / w24 - 1) * 100,
      cin_2025: c25, cin_pay_pct: c25 / w25 * 100, cin_pay_2019_pct: g("Çin", 2019) / g("Dünya", 2019) * 100,
      cin_artis_payi_pct: (c25 - c24) / (w25 - w24) * 100,
      tr_2025: tr, tr_degisim_pct: (tr / tr24 - 1) * 100, tr_sira: ranks.findIndex(x => x.ulke === "Türkiye") + 1
    }];
  }
});

dash.calc("cin_seri", {
  inputs: ["uretim"],
  title: "Çin ve dünyanın geri kalanı",
  description: "Her yıl Çin üretimi ve dünya toplamından Çin çıkarıldığında kalan.",
  fn: (uretim) => {
    const yrs = [...new Set(uretim.map(r => +r.yil))].sort();
    return yrs.map(y => {
      const w = +uretim.find(r => r.duzey === "world" && +r.yil === y).adet;
      const c = +uretim.find(r => r.ulke === "Çin" && +r.yil === y).adet;
      return {yil: y, cin: c, dunya_diger: w - c};
    });
  }
});

dash.calc("bolge_seri", {
  inputs: ["uretim"],
  title: "Bölge payları",
  description: "OICA bölge toplamlarının dünya toplamına oranı.",
  fn: (uretim) => {
    const out = [];
    uretim.filter(r => r.duzey === "region").forEach(r => {
      const w = +uretim.find(x => x.duzey === "world" && x.yil === r.yil).adet;
      out.push({yil: +r.yil, bolge: r.ulke, adet: +r.adet, pay_pct: +r.adet / w * 100});
    });
    return out;
  }
});

dash.calc("sira_seri", {
  inputs: ["uretim"],
  title: "Yıllara göre sıralama",
  description: "Her yıl ülkelerin üretime göre sırası; 2025'in ilk 12 ülkesi ve Türkiye.",
  fn: (uretim) => {
    const c = uretim.filter(r => r.duzey === "country" && r.ulke !== "Diğer Asya-Okyanusya");
    const yrs = [...new Set(c.map(r => +r.yil))].sort();
    const rank = {};
    yrs.forEach(y => c.filter(r => +r.yil === y).sort((a, b) => +b.adet - +a.adet).forEach((r, i) => { rank[r.ulke + "|" + y] = i + 1; }));
    const keep = c.filter(r => +r.yil === 2025).sort((a, b) => +b.adet - +a.adet).slice(0, 12).map(r => r.ulke);
    if (!keep.includes("Türkiye")) keep.push("Türkiye");
    const out = [];
    keep.forEach(u => yrs.forEach(y => {
      const r = c.find(x => x.ulke === u && +x.yil === y);
      out.push({ulke: u, yil: y, sira: rank[u + "|" + y], adet: r ? +r.adet : null});
    }));
    return out;
  }
});

/* Hesaplar: donem etiketleri (her kaynak kendi CSV'sinden) */
dash.calc("dn_acea", {
  inputs: ["uretici"],
  title: "ACEA dönemi",
  description: "ACEA CSV'sindeki donem ve bulten sütunlarından ay ve yıl etiketleri.",
  fn: (uretici) => OT.dn(uretici)
});
dash.calc("dn_osd", {
  inputs: ["osd_tip", "osd_aylik"],
  title: "OSD dönemi",
  description: "OSD CSV'sindeki donem ve bulten sütunlarından etiketler; aylık grafikte son üç yıl.",
  fn: (osd_tip, osd_aylik) => {
    const d = OT.dn(osd_tip), y = d3.max(osd_aylik, r => +r.yil);
    return [Object.assign(d[0], {y0: String(y - 2), y1: String(y - 1), y2: String(y)})];
  }
});
dash.calc("dn_odmd", {
  inputs: ["ev_tr_motor"],
  title: "ODMD dönemi",
  description: "ODMD CSV'sindeki donem ve bulten sütunlarından ay ve yıl etiketleri.",
  fn: (ev_tr_motor) => OT.dn(ev_tr_motor)
});
dash.calc("degisim", {
  inputs: ["osd_aylik", "uretici", "ev_tr_motor"],
  title: "Bu ay ne değişti",
  description: "Her aylık kaynağın son ayı, geçen yılın aynı ayıyla: OSD toplam ve otomobil üretimi, ACEA Çinli markalar, ODMD otomobil ve elektrikli otomobil satışı. Mutlak yüzde değişimi en büyük üçü.",
  fn: (osd_aylik, uretici, ev_tr_motor) => {
    const out = [], A = OT.AYLAR;
    const a = osd_aylik.map(r => ({y: +r.yil, m: +r.ay, t: +r.toplam, o: +r.otomobil}));
    const son = a.reduce((p, c) => (c.y * 12 + c.m > p.y * 12 + p.m ? c : p), a[0]);
    const once = son && a.find(r => r.y === son.y - 1 && r.m === son.m);
    if (once) {
      out.push({konu: "Türkiye araç üretimi", donem: A[son.m - 1] + " " + son.y, deger: son.t, onceki: once.t, degisim_pct: (son.t / once.t - 1) * 100, kaynak: "OSD"});
      out.push({konu: "Türkiye otomobil üretimi", donem: A[son.m - 1] + " " + son.y, deger: son.o, onceki: once.o, degisim_pct: (son.o / once.o - 1) * 100, kaynak: "OSD"});
    }
    const da = OT.dn(uretici)[0], cn = uretici.filter(r => +r.grup_satiri === 1 && r.mensei === "Çin");
    const cb = d3.sum(cn, r => +r.ay_bu), cg = d3.sum(cn, r => +r.ay_gecen);
    out.push({konu: "Avrupa'da Çinli markaların satışı", donem: da.ayy, deger: cb, onceki: cg, degisim_pct: (cb / cg - 1) * 100, kaynak: "ACEA"});
    const dm = OT.dn(ev_tr_motor)[0], oto = ev_tr_motor.filter(r => r.arac === "Otomobil"), el = oto.filter(r => r.grup === "Elektrik");
    const ob = d3.sum(oto, r => +r.ay_bu), og = d3.sum(oto, r => +r.ay_gecen), eb = d3.sum(el, r => +r.ay_bu), eg = d3.sum(el, r => +r.ay_gecen);
    out.push({konu: "Türkiye otomobil satışı", donem: dm.ayy, deger: ob, onceki: og, degisim_pct: (ob / og - 1) * 100, kaynak: "ODMD"});
    out.push({konu: "Türkiye elektrikli otomobil satışı", donem: dm.ayy, deger: eb, onceki: eg, degisim_pct: (eb / eg - 1) * 100, kaynak: "ODMD"});
    return out.filter(r => isFinite(r.degisim_pct)).sort((x, y) => Math.abs(y.degisim_pct) - Math.abs(x.degisim_pct)).slice(0, 3);
  }
});

/* Hesaplar: ACEA */
dash.calc("gruplar", {
  inputs: ["uretici", "guc"],
  title: "Üretici grupları, Avrupa",
  description: "ACEA grup satırları; pay, güç kaynağı tablosundaki pazar toplamına göre.",
  fn: (uretici, guc) => {
    const tot26 = d3.sum(guc, r => +r.yi_bu);
    return uretici.filter(r => +r.grup_satiri === 1).map(r => ({
      uretici: r.uretici, mensei: r.mensei,
      yi_bu: +r.yi_bu, yi_gecen: +r.yi_gecen,
      degisim_pct: (+r.yi_bu / +r.yi_gecen - 1) * 100,
      pay_pct: +r.yi_bu / tot26 * 100
    })).sort((a, b) => b.yi_bu - a.yi_bu);
  }
});

dash.calc("guc_pay", {
  inputs: ["guc"],
  title: "Güç kaynağı payları",
  description: "Her güç kaynağının yıl başından bu yana pazar toplamındaki payı.",
  fn: (guc) => {
    const t26 = d3.sum(guc, r => +r.yi_bu), t25 = d3.sum(guc, r => +r.yi_gecen);
    return guc.map(r => ({guc_kaynagi: r.guc_kaynagi, adet_2026: +r.yi_bu, pay_2026: +r.yi_bu / t26 * 100, pay_2025: +r.yi_gecen / t25 * 100}));
  }
});

dash.calc("avrupa", {
  inputs: ["uretici", "guc"],
  title: "Avrupa özeti",
  description: "Batarya elektriklilerin payı, Çinli grupların toplam payı ve pazar toplamı, yıl başından bu yana.",
  fn: (uretici, guc) => {
    const t26 = d3.sum(guc, r => +r.yi_bu), t25 = d3.sum(guc, r => +r.yi_gecen);
    const bev = guc.find(r => r.guc_kaynagi.startsWith("Batarya"));
    const cn = uretici.filter(r => +r.grup_satiri === 1 && r.mensei === "Çin");
    return [{
      bev_pay_2026: +bev.yi_bu / t26 * 100, bev_pay_2025: +bev.yi_gecen / t25 * 100,
      cin_marka_pay_2026: d3.sum(cn, r => +r.yi_bu) / t26 * 100,
      cin_marka_pay_2025: d3.sum(cn, r => +r.yi_gecen) / t25 * 100,
      toplam: t26
    }];
  }
});
/* Hesaplar: OSD */
window.OSD_GRUP = {"Otomobil": 0, "Otomobil ve ticari": 2, "Ticari": 1, "Traktör": 3};
dash.calc("osd_firma", {
  inputs: ["osd_fabrika"],
  title: "OSD üreticileri",
  description: "Fabrika satırları firma bazında toplanır; değişim geçen yılın aynı dönemine göre, pay bu yılki toplama göre.",
  fn: (fb) => {
    const tot = d3.sum(fb, r => +r.yi_bu), by = {};
    fb.forEach(r => { const f = by[r.firma] = by[r.firma] || {firma: r.firma, grup: r.urun_grubu, iller: [], oe26: 0, oe25: 0, ekim26: 0, ekim25: 0};
      f.oe26 += +r.yi_bu; f.oe25 += +r.yi_gecen; f.ekim26 += +r.ay_bu; f.ekim25 += +r.ay_gecen; f.iller.push(r.tesis + " (" + r.il + ")"); });
    return Object.values(by).map(f => ({firma: f.firma, grup: f.grup, tesisler: f.iller.join(", "), yi_bu: f.oe26, yi_gecen: f.oe25, ay_bu: f.ekim26, ay_gecen: f.ekim25,
      degisim_pct: (f.oe26 / f.oe25 - 1) * 100, pay_pct: f.oe26 / tot * 100})).sort((a, b) => b.yi_bu - a.yi_bu);
  }
});
dash.calc("osd_il", {
  inputs: ["osd_fabrika"],
  title: "İllere göre üretim",
  description: "Fabrika satırları il bazında toplanır.",
  fn: (fb) => {
    const tot = d3.sum(fb, r => +r.yi_bu), by = {};
    fb.forEach(r => { const g = by[r.il] = by[r.il] || {il: r.il, oe26: 0, oe25: 0, firmalar: []}; g.oe26 += +r.yi_bu; g.oe25 += +r.yi_gecen; if (!g.firmalar.includes(r.firma)) g.firmalar.push(r.firma); });
    return Object.values(by).map(g => ({il: g.il, yi_bu: g.oe26, yi_gecen: g.oe25, degisim_pct: (g.oe26 / g.oe25 - 1) * 100, pay_pct: g.oe26 / tot * 100, firmalar: g.firmalar.join(", ")})).sort((a, b) => b.yi_bu - a.yi_bu);
  }
});
dash.calc("osd_tip_d", {
  inputs: ["osd_tip"],
  title: "Araç tipine göre değişim",
  description: "OSD araç tipi toplamları, yıl başından bu yana, bu yıl ve geçen yıl.",
  fn: (t) => t.map(r => ({arac_tipi: r.arac_tipi, yi_bu: +r.yi_bu, yi_gecen: +r.yi_gecen, degisim_pct: (+r.yi_bu / +r.yi_gecen - 1) * 100})).sort((a, b) => b.degisim_pct - a.degisim_pct)
});
dash.calc("osd_ozet", {
  inputs: ["osd_tip", "osd_kapasite", "osd_fabrika"],
  title: "Türkiye özeti",
  description: "OSD yıl başından bu yana toplamları, kapasite kullanımı ve elektrikli otomobil.",
  fn: (t, k, fb) => {
    const s26 = d3.sum(t, r => +r.yi_bu), s25 = d3.sum(t, r => +r.yi_gecen);
    const oto = t.find(r => r.arac_tipi === "Otomobil"), tic = t.filter(r => r.arac_tipi !== "Otomobil" && r.arac_tipi !== "Traktör");
    const tc26 = d3.sum(tic, r => +r.yi_bu), tc25 = d3.sum(tic, r => +r.yi_gecen);
    const elek = d3.sum(fb, r => +r.elektrikli_yi_bu);
    return [{oe_2026: s26, oe_2025: s25, degisim_pct: (s26 / s25 - 1) * 100,
      oto_2026: +oto.yi_bu, oto_degisim_pct: (+oto.yi_bu / +oto.yi_gecen - 1) * 100,
      ticari_2026: tc26, ticari_degisim_pct: (tc26 / tc25 - 1) * 100,
      kap_2026: d3.sum(k, r => +r.uretim_yi_bu) / d3.sum(k, r => +r.kapasite_yi_bu) * 100,
      kap_2025: d3.sum(k, r => +r.uretim_gecen_yil) / d3.sum(k, r => +r.kapasite_gecen_yil) * 100,
      elek_2026: elek, elek_pay: elek / +oto.yi_bu * 100}];
  }
});
/* Hesaplar: elektrikli */
const EV_GRUP_SIRA = ["Benzin", "Hibrit", "Elektrik", "Dizel", "Otogaz"];
dash.calc("ev_ulke25", {
  inputs: ["ev_ulke"],
  title: "Ülkelerin elektrikli payı, 2025",
  description: "IEA ülke satırları, 2025; yılda 20 binden fazla elektrikli satılan ülkeler arasında satış payı en yüksek 20 ülke.",
  fn: (u) => u.filter(r => r.duzey === "ulke" && +r.yil === 2025 && +r.satis_ev >= 20000)
    .map(r => ({ulke: r.bolge, satis_ev: +r.satis_ev, bev: +r.satis_bev, phev: +r.satis_phev, pay_pct: +r.satis_payi_pct, stok: +r.stok_ev}))
    .sort((a, b) => b.pay_pct - a.pay_pct).slice(0, 20)
});
dash.calc("ev_bolge_yil", {
  inputs: ["ev_ulke"],
  title: "Bölgelere göre elektrikli satış",
  description: "IEA; Diğer = Dünya eksi Çin, Avrupa ve ABD.",
  fn: (u) => {
    const g = (b, y) => { const r = u.find(z => z.bolge === b && +z.yil === y); return r ? +r.satis_ev : 0; };
    return d3.range(2015, 2026).map(y => { const cin = g("Çin", y), avr = g("Avrupa", y), abd = g("ABD", y), dun = g("Dünya", y);
      return {yil: y, cin: cin, avrupa: avr, abd: abd, diger: Math.max(0, dun - cin - avr - abd), dunya: dun}; });
  }
});
dash.calc("ev_buyuk", {
  inputs: ["ev_ulke"],
  title: "Büyük elektrikli pazarları",
  description: "2025 elektrikli satışında ilk 10 ülke ve Türkiye; tam elektrikli ve şarjlı hibrit ayrımı.",
  fn: (u) => {
    const r25 = u.filter(r => r.duzey === "ulke" && +r.yil === 2025).sort((a, b) => +b.satis_ev - +a.satis_ev);
    const sec = r25.slice(0, 10); if (!sec.some(r => r.bolge === "Türkiye")) { const t = r25.find(r => r.bolge === "Türkiye"); if (t) sec.push(t); }
    return sec.map(r => ({ulke: r.bolge, bev: +r.satis_bev, phev: +r.satis_phev, toplam: +r.satis_bev + +r.satis_phev, bev_pay: +r.satis_bev / (+r.satis_bev + +r.satis_phev) * 100, sira: r25.indexOf(r) + 1}));
  }
});
dash.calc("ev_sarj", {
  inputs: ["ev_ulke"],
  title: "Halka açık şarj noktası",
  description: "IEA 2025; yavaş, hızlı ve ultra hızlı şarj noktası; ilk 10 ülke ve Türkiye.",
  fn: (u) => {
    const r25 = u.filter(r => r.duzey === "ulke" && +r.yil === 2025).map(r => ({ulke: r.bolge, yavas: +r.sarj_yavas || 0, hizli: +r.sarj_hizli || 0, ultra: +r.sarj_ultra || 0}))
      .map(r => Object.assign(r, {toplam: r.yavas + r.hizli + r.ultra})).sort((a, b) => b.toplam - a.toplam);
    const sec = r25.slice(0, 10); if (!sec.some(r => r.ulke === "Türkiye")) { const t = r25.find(r => r.ulke === "Türkiye"); if (t) sec.push(t); }
    return sec.map(r => Object.assign(r, {sira: r25.indexOf(r) + 1}));
  }
});
dash.calc("ev_tr_yil", {
  inputs: ["ev_ulke", "ev_tr_motor"],
  title: "Türkiye elektrikli payı",
  description: "IEA 2015-2025; son çubuk ODMD yıl başından bu yana (tam elektrikli + menzil uzatıcılı + şarjlı hibrit) / otomobil pazarı.",
  fn: (u, m) => {
    const rows = u.filter(r => r.bolge === "Türkiye" && +r.yil >= 2015).map(r => ({etiket: String(r.yil), pay_pct: +r.satis_payi_pct, adet: +r.satis_ev, kaynak: "IEA"})).sort((a, b) => a.etiket.localeCompare(b.etiket));
    const oto = m.filter(r => r.arac === "Otomobil"), top = d3.sum(oto, r => +r.yi_bu);
    const ev = d3.sum(oto.filter(r => r.grup === "Elektrik" || r.motor_tipi === "Plug-in hibrit"), r => +r.yi_bu);
    const dm = OT.dn(m)[0];
    rows.push({etiket: dm.yil + "*", pay_pct: ev / top * 100, adet: ev, kaynak: "ODMD, " + dm.yi});
    return rows;
  }
});
dash.calc("ev_motor", {
  inputs: ["ev_tr_motor"],
  title: "Motor tipine göre otomobil satışı",
  description: "ODMD otomobil satışı, motor grubu toplamları; yıl başından bu yana, bu yıl ve geçen yıl.",
  fn: (m) => {
    const oto = m.filter(r => r.arac === "Otomobil"), t26 = d3.sum(oto, r => +r.yi_bu), t25 = d3.sum(oto, r => +r.yi_gecen);
    return EV_GRUP_SIRA.map(g => { const rs = oto.filter(r => r.grup === g), a = d3.sum(rs, r => +r.yi_bu), b = d3.sum(rs, r => +r.yi_gecen);
      return {grup: g, yi_bu: a, yi_gecen: b, pay_2026: a / t26 * 100, pay_2025: b / t25 * 100, degisim_pct: (a / b - 1) * 100,
        alt: rs.length > 1 ? rs.map(r => r.motor_tipi + ": " + OT.n(+r.yi_bu) + " (geçen yıl: " + OT.n(+r.yi_gecen) + ")") : []}; });
  }
});
dash.calc("ev_marka", {
  inputs: ["ev_tr_marka", "ev_tr_motor"],
  title: "Tamamen elektrikli markalar",
  description: "ODMD marka satışı; pay tam elektrikli otomobil satışına göre.",
  fn: (k, m) => {
    const saf = m.find(r => r.arac === "Otomobil" && r.motor_tipi === "Saf elektrik"), tot = +saf.yi_bu;
    const rows = k.map(r => ({marka: r.marka, adet: +r.yi_bu, kasim: +r.ay_bu, uretim: r.uretim, not: r.not, pay_pct: +r.yi_bu / tot * 100}));
    const kalan = tot - d3.sum(rows, r => r.adet);
    rows.push({marka: "Diğer markalar", adet: kalan, kasim: null, uretim: "", not: "Karışık motorlu markaların elektrikli satışı (ODMD markaya bölmüyor)", pay_pct: kalan / tot * 100});
    return rows;
  }
});
dash.calc("ev_marka_d", {
  inputs: ["ev_marka_dunya"],
  title: "Dünya elektrikli marka sıralaması",
  description: "EV Volumes 2025 marka satışı; pay, EV Volumes dünya toplamı 20.914.871'e göre.",
  fn: (k) => k.map(r => ({marka: r.marka, mense: r.mense, satis: +r.satis_2025, degisim_pct: +r.degisim_pct, bev_pay: r.bev_pay_pct === "" || r.bev_pay_pct == null ? null : +r.bev_pay_pct, not: r.not || "", pay_pct: +r.satis_2025 / 20914871 * 100})).sort((a, b) => b.satis - a.satis)
});
dash.calc("model_lider", {
  inputs: ["dunya_lider"],
  title: "Yılın 1 numarası",
  description: "Her yıl dünyada en çok satan model; adet boşsa kaynakta kesin rakam yok.",
  fn: (l) => l.map(r => ({yil: +r.yil, model: r.model, adet: r.adet === "" || r.adet == null ? null : +r.adet, kaynak: r.kaynak, ikinci: r.ikinci,
    ikinci_adet: r.ikinci_adet === "" || r.ikinci_adet == null ? null : +r.ikinci_adet, tartismali: r.tartismali === "evet", not: r.not || ""})).sort((a, b) => a.yil - b.yil)
});
dash.calc("model_2024_d", {
  inputs: ["model_2024"],
  title: "2024 ilk 10 model",
  description: "JATO 2024 sıralaması; adet yalnız açıklanan modeller için.",
  fn: (m) => m.map(r => ({sira: +r.sira, model: r.model, motor: r.motor_tipi, adet: r.adet === "" || r.adet == null ? null : +r.adet})).sort((a, b) => a.sira - b.sira)
});
dash.calc("kimya_yil", {
  inputs: ["batarya_kimya"],
  title: "Batarya kimyası, dünya",
  description: "IEA dünya EV bataryası kimya payı; 2025 yalnız LFP alt sınırı.",
  fn: (k) => k.filter(r => r.bolge === "Dünya").map(r => {
    const n = v => v === "" || v == null ? null : +v;
    const o = {yil: +r.yil, lfp: +r.lfp, dusuk: n(r.nikel_dusuk), yuksek: n(r.nikel_yuksek), diger: n(r.diger), kaynak: r.kaynak, not: r.not || ""};
    o.eksik = o.yuksek == null;
    o.bilinmeyen = o.eksik ? 100 - o.lfp : (o.diger || 0);
    return o;
  }).sort((a, b) => a.yil - b.yil)
});
dash.calc("kimya_bolge", {
  inputs: ["batarya_kimya"],
  title: "Batarya kimyası, bölgeler 2025",
  description: "IEA 2025 bölge kimya payları.",
  fn: (k) => k.filter(r => r.bolge !== "Dünya" && +r.yil === 2025).map(r => ({bolge: r.bolge, lfp: +r.lfp, dusuk: +r.nikel_dusuk, yuksek: +r.nikel_yuksek})).sort((a, b) => b.lfp - a.lfp)
});
dash.calc("batarya_yil", {
  inputs: ["batarya_pay"],
  title: "Batarya payı, yıllara göre",
  description: "SNE Research yıllık EV bataryası kurulumu; üreticiler CATL, BYD, diğer Çinli, Kore, Japonya ve ayrıştırılmamış olarak toplandı.",
  fn: (b) => {
    const G = ["CATL", "BYD", "Diğer Çinli", "Kore", "Japonya", "Diğer"];
    return d3.groups(b, r => +r.yil).map(([yil, rs]) => {
      const o = {yil, byd_var: rs.some(r => r.grup === "BYD"), detay: rs.map(r => ({ad: r.uretici, pay: +r.pay_pct, gwh: r.gwh === "" || r.gwh == null ? null : +r.gwh})).sort((a, c) => c.pay - a.pay)};
      G.forEach(g => { o[g] = d3.sum(rs.filter(r => r.grup === g), r => +r.pay_pct); });
      o.catl_byd = o.CATL + o.BYD;
      return o;
    }).sort((a, c) => a.yil - c.yil);
  }
});
dash.calc("batarya_25", {
  inputs: ["batarya_pay"],
  title: "2025 batarya üreticileri",
  description: "SNE Research 2025 ilk 10 ve diğerleri.",
  fn: (b) => b.filter(r => +r.yil === 2025).map(r => ({ad: r.uretici, ulke: r.ulke, gwh: +r.gwh, pay: +r.pay_pct, diger: r.grup === "Diğer"})).sort((a, c) => (a.diger - c.diger) || (c.pay - a.pay))
});
dash.calc("batarya_ozet", {
  inputs: ["batarya_pay"],
  title: "Batarya özeti 2025",
  description: "2025 CATL+BYD payı, ülke toplamları ve toplam GWh (satırların toplamı).",
  fn: (b) => {
    const r = b.filter(x => +x.yil === 2025), s = f => d3.sum(r.filter(f), x => +x.pay_pct);
    return [{catl_byd: s(x => x.grup === "CATL" || x.grup === "BYD"), cin: s(x => x.ulke === "Çin"), kore: s(x => x.ulke === "Kore"), japonya: s(x => x.ulke === "Japonya"), toplam: Math.round(d3.sum(r, x => +x.gwh))}];
  }
});
dash.calc("uretici_seri", {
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
dash.calc("ev_ozet", {
  inputs: ["ev_ulke", "ev_tr_motor"],
  title: "Elektrikli özeti",
  description: "IEA 2025 dünya, Çin ve Türkiye; ODMD yıl başından bu yana Türkiye.",
  fn: (u, m) => {
    const f = (b, y) => u.find(r => r.bolge === b && +r.yil === y);
    const w = f("Dünya", 2025), w24 = f("Dünya", 2024), c = f("Çin", 2025), t = f("Türkiye", 2025);
    const sira = u.filter(r => r.duzey === "ulke" && +r.yil === 2025).sort((a, b) => +b.satis_ev - +a.satis_ev).findIndex(r => r.bolge === "Türkiye") + 1;
    const oto = m.filter(r => r.arac === "Otomobil"), el = oto.filter(r => r.grup === "Elektrik");
    const e26 = d3.sum(el, r => +r.yi_bu), e25 = d3.sum(el, r => +r.yi_gecen);
    return [{dunya_ev: +w.satis_ev, dunya_bev: +w.satis_bev, dunya_phev: +w.satis_phev, dunya_pay: +w.satis_payi_pct, dunya_pay_24: +w24.satis_payi_pct,
      cin_pay: +c.satis_payi_pct, cin_dunya_pay: +c.satis_ev / +w.satis_ev * 100,
      tr_pay: +t.satis_payi_pct, tr_ev: +t.satis_ev, tr_sira: sira,
      tr26_elek: e26, tr26_pay: e26 / d3.sum(oto, r => +r.yi_bu) * 100, tr26_degisim: (e26 / e25 - 1) * 100}];
  }
});
