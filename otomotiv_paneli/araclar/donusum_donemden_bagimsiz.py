# Otomotiv Paneli: sayfayi ay adindan bagimsiz yapar ve uc dosyaya boler (5 Ara 2026).
# Girdi: arsiv/index_v18.html (canli sayfanin 5 Ara kopyasi), arsiv/*.csv
# Cikti: sayfa/index.html, sayfa/ot-temel.js, sayfa/ot-cizim.js, veri/*.csv
# Neden: sayfada ~150 yerde "Ocak-Ekim", "ekim_2026" gibi ay adlari sabitti; aylik otomatik
# guncelleme her ay sayfayi da degistirmek zorunda kalirdi. Artik donem CSV'deki "donem" ve
# "bulten" sutunlarindan okunur, sayfa her ay ayni kalir.
import csv, os, re, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(KOK, "arsiv", "index_v18.html"), encoding="utf-8").read()
s = src

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        raise SystemExit("ESLESME %d (beklenen %d): %r" % (c, n, old[:100]))
    s = s.replace(old, new)

def dn(src_, f):
    return ('<span data-draw="v" data-k="dn_%s.%s.t" data-source="dn_%s" data-field="%s" data-row="0"></span>'
            % (src_, f, src_, f))

# 1) Sutun adlari: donemden bagimsiz
for old, new in [("ocak_ekim_2026", "yi_bu"), ("ocak_ekim_2025", "yi_gecen"),
                 ("ocak_kasim_2026", "yi_bu"), ("ocak_kasim_2025", "yi_gecen"),
                 ("ekim_2026", "ay_bu"), ("ekim_2025", "ay_gecen"), ("kasim_2026", "ay_bu"),
                 ("uretim_yil_2025", "uretim_gecen_yil"), ("kapasite_yil_2025", "kapasite_gecen_yil")]:
    s = s.replace(old, new)

# 2) HTML metinleri: donem verinin icinden
rep("Avrupa satışları: ACEA, Ocak-Ekim 2026 (24 Kasım 2026 bülteni). Türkiye fabrikaları: OSD Üretim Bülteni, Ocak-Ekim 2026. Elektrikli: IEA Global EV Outlook verisi (2025 yılı) ve ODMD Kasım 2026 bülteni.",
    "Avrupa satışları: ACEA, " + dn("acea", "yiy") + " (" + dn("acea", "bulten") + " bülteni). Türkiye fabrikaları: OSD Üretim Bülteni, " + dn("osd", "yiy") + ". Elektrikli: IEA Global EV Outlook verisi (2025 yılı) ve ODMD " + dn("odmd", "ayy") + " bülteni.")
rep('<span class="s">Ocak-Ekim 2026, AB+EFTA+BK; bir yıl önce ', '<span class="s">' + dn("acea", "yiy") + ', AB+EFTA+BK; bir yıl önce ')
rep('<span class="s">Ocak-Ekim 2026; bir yıl önce ', '<span class="s">' + dn("acea", "yiy") + '; bir yıl önce ')
rep("<h3>Üretici gruplarının satışı, Ocak-Ekim 2026</h3>", "<h3>Üretici gruplarının satışı, " + dn("acea", "yiy") + "</h3>")
rep("aria-label=\"Avrupa'da üretici gruplarının Ocak-Ekim 2026 satışları\"", "aria-label=\"Avrupa'da üretici gruplarının yıl başından bu yana satışları\"")
rep('<p class="sub">Ocak-Ekim, AB+EFTA+BK. Hibrit, hafif hibriti de içerir.</p>', '<p class="sub">' + dn("acea", "yi") + ', AB+EFTA+BK. Hibrit, hafif hibriti de içerir.</p>')
rep('<li><i data-draw="sw" data-i="4"></i>2025</li><li><i data-draw="sw" data-i="0"></i>2026</li></ul>\n        <div class="ot-chart" data-draw="guc"',
    '<li><i data-draw="sw" data-i="4"></i>' + dn("acea", "gy") + '</li><li><i data-draw="sw" data-i="0"></i>' + dn("acea", "yil") + '</li></ul>\n        <div class="ot-chart" data-draw="guc"')
rep('aria-label="Güç kaynağına göre 2025 ve 2026 pazar payı"', 'aria-label="Güç kaynağına göre bu yıl ve geçen yıl pazar payı"')
rep('<span class="k">Üretim, Ocak-Ekim 2026</span>', '<span class="k">Üretim, ' + dn("osd", "yiy") + '</span>')
rep('</span> adet, Ocak-Ekim</span>', '</span> adet, ' + dn("osd", "yi") + '</span>')
rep('<span class="s">Ocak-Ekim 2026; 2025 yılı ', '<span class="s">' + dn("osd", "yiy") + '; ' + dn("osd", "gy") + ' yılı ')
rep('<span class="s">Ocak-Ekim 2026, otomobil üretiminin ', '<span class="s">' + dn("osd", "yiy") + ', otomobil üretiminin ')
rep("<h3>Üreticiler, Ocak-Ekim 2026</h3>", "<h3>Üreticiler, " + dn("osd", "yiy") + "</h3>")
rep('aria-label="OSD üyesi üreticilerin Ocak-Ekim 2026 üretimi"', 'aria-label="OSD üyesi üreticilerin yıl başından bu yana üretimi"')
rep("<h3>Aylık üretim, 2024-2026</h3>", "<h3>Aylık üretim, " + dn("osd", "y0") + "-" + dn("osd", "y2") + "</h3>")
rep('<li><i data-draw="sw" data-i="4"></i>2024</li><li><i data-draw="sw" data-i="1"></i>2025</li><li><i data-draw="sw" data-i="0"></i>2026</li>',
    '<li><i data-draw="sw" data-i="4"></i>' + dn("osd", "y0") + '</li><li><i data-draw="sw" data-i="1"></i>' + dn("osd", "y1") + '</li><li><i data-draw="sw" data-i="0"></i>' + dn("osd", "y2") + '</li>')
rep('aria-label="Türkiye aylık araç üretimi, 2024-2026"', 'aria-label="Türkiye aylık araç üretimi, son üç yıl"')
rep("<h3>İllere göre üretim, Ocak-Ekim 2026</h3>", "<h3>İllere göre üretim, " + dn("osd", "yiy") + "</h3>")
rep('<p class="sub">Ocak-Ekim 2026, geçen yılın aynı dönemine göre. Etiket: 2026 adedi.</p>',
    '<p class="sub">' + dn("osd", "yiy") + ', geçen yılın aynı dönemine göre.</p>')
rep("Türkiye 2026: ODMD satış bülteni, Ocak-Kasım.</p>", "Türkiye " + dn("odmd", "yil") + ": ODMD satış bülteni, " + dn("odmd", "yi") + ".</p>")
rep('<span class="k">Türkiye, Ocak-Kasım 2026 (ODMD)</span>', '<span class="k">Türkiye, ' + dn("odmd", "yiy") + ' (ODMD)</span>')
rep("<p class=\"sub\">2015-2025 IEA. Son çubuk 2026 Ocak-Kasım, ODMD (tam elektrikli + şarjlı hibrit).</p>",
    "<p class=\"sub\">2015-2025 IEA. Son çubuk " + dn("odmd", "yiy") + ", ODMD (tam elektrikli + şarjlı hibrit).</p>")
rep('<li><i data-draw="sw" data-i="1"></i>ODMD 2026</li>', '<li><i data-draw="sw" data-i="1"></i>ODMD ' + dn("odmd", "yil") + '</li>')
rep('<p class="sub">Ocak-Kasım, ODMD. Etiket: 2026 pazar payı ve geçen yıla göre değişim.</p>\n        <ul class="ot-legend"><li><i data-draw="sw" data-i="4"></i>2025</li><li><i data-draw="sw" data-i="0"></i>2026</li></ul>',
    '<p class="sub">' + dn("odmd", "yi") + ', ODMD. Etiket: bu yılki pazar payı ve geçen yıla göre değişim.</p>\n        <ul class="ot-legend"><li><i data-draw="sw" data-i="4"></i>' + dn("odmd", "gy") + '</li><li><i data-draw="sw" data-i="0"></i>' + dn("odmd", "yil") + '</li></ul>')
rep('<p class="sub">Ocak-Kasım 2026. ODMD elektrikliyi markaya bölmüyor;', '<p class="sub">' + dn("odmd", "yiy") + '. ODMD elektrikliyi markaya bölmüyor;')
rep("yeni otomobil tescilleri</td><td>Ocak-Ekim 2026</td>", "yeni otomobil tescilleri</td><td>" + dn("acea", "yiy") + "</td>")
rep("Otomotiv Sanayii Üretim Bülteni</td><td>Ocak-Ekim 2026</td>", "Otomotiv Sanayii Üretim Bülteni</td><td>" + dn("osd", "yiy") + "</td>")
rep("pazar bülteni</td><td>Ocak-Kasım 2026</td>", "pazar bülteni</td><td>" + dn("odmd", "yiy") + "</td>")
rep("Her grafiğin verisi aşağıdaki kaynaklardan elle güncellenir;", "Aylık kaynaklar (ACEA, OSD, ODMD) ayda üç kez otomatik kontrol edilip güncellenir, yıllık kaynaklar elle;")
rep("ACEA, yeni otomobil tescilleri basın bülteni (24 Kasım 2026).", "ACEA, yeni otomobil tescilleri basın bülteni (" + dn("acea", "bulten") + ").")
rep("Paylar ACEA pazar toplamına göre (11.682.800).",
    'Paylar ACEA pazar toplamına göre (<span data-draw="v" data-k="avrupa.toplam.n" data-source="avrupa" data-field="toplam" data-row="0"></span>).')
rep("OSD, Otomotiv Sanayii Üretim Bülteni (Ekim 2026 ve Aralık 2025).", "OSD, Otomotiv Sanayii Üretim Bülteni (" + dn("osd", "ayy") + " ve geçen yılın aynı ay bülteni).")
rep("<dd>Ocak-Ekim 2025 firma rakamları, 2025 yıllık bültenindeki aylık satırlardan Kasım ve Aralık çıkarılarak bulundu; toplam OSD'nin Ocak-Ekim 2025 toplamıyla (1.187.015) birebir tutar.</dd>",
    "<dd>Geçen yılın aynı dönemine ait firma rakamları, geçen yılın aynı ay bülteninden alınır; firma toplamı OSD'nin bültendeki geçen yıl toplamıyla karşılaştırılarak doğrulanır.</dd>")
rep("ODMD pazar bülteni (2 Aralık 2026);", "ODMD pazar bülteni (" + dn("odmd", "bulten") + ");")

# 3) Bu ay ne degisti kutusu (mini seridin gozlemledigi #kartlar'dan once)
KUTU = '''  <section class="ot-buay" id="bu-ay" aria-labelledby="bu-ay-baslik">
    <h2 id="bu-ay-baslik">Bu ay ne değişti</h2>
    <p class="ot-buay-alt">Aylık kaynakların son ayında, geçen yılın aynı ayına göre en büyük üç değişim.</p>
    <ol class="ot-buay-liste" data-draw="degisim" data-source="degisim"></ol>
  </section>

  <section class="ot-tiles" id="kartlar">'''
rep('  <section class="ot-tiles" id="kartlar">', KUTU)
CSS = '''.ot-buay{background:var(--color-panel);border:1px solid var(--color-border-line);border-left:3px solid var(--cds-chart-axis);border-radius:var(--cds-radius);padding:var(--cds-pad-md) var(--cds-pad-lg);display:flex;flex-direction:column;gap:var(--cds-gap-xs);min-width:0}
.ot-buay h2{font-size:var(--cds-font-size-body);font-weight:var(--cds-font-weight-medium);margin:0}
.ot-buay-alt{margin:0;font-size:var(--cds-font-size-caption);color:var(--color-fg-muted)}
.ot-buay-liste{margin:var(--cds-gap-xs) 0 0;padding-left:20px;display:flex;flex-direction:column;gap:6px;font-size:var(--cds-font-size-body);line-height:1.45}
.ot-buay-liste li{min-width:0}
.ot-buay-liste .pc{font-weight:var(--cds-font-weight-medium);font-variant-numeric:tabular-nums}
.ot-buay-liste .kn{color:var(--color-fg-muted);font-size:var(--cds-font-size-caption)}
</style>'''
rep("</style>", CSS)

# 4) Betikler: yardimcilar
rep('    regionColor: { "Asya-Okyanusya":0, "Avrupa":1, "Amerika":2, "Afrika":3 }\n  };',
'''    regionColor: { "Asya-Okyanusya":0, "Avrupa":1, "Amerika":2, "Afrika":3 },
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
  };''')

# 5) Donem hesaplari ve "bu ay" hesabi (ACEA hesaplarindan once)
rep('/* Hesaplar: ACEA */\n', '''/* Hesaplar: donem etiketleri (her kaynak kendi CSV'sinden) */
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
''')

# 6) Hesap aciklamalari ve donem metinleri
rep('description: "Her güç kaynağının Ocak-Ekim pazar toplamındaki payı.",', 'description: "Her güç kaynağının yıl başından bu yana pazar toplamındaki payı.",')
rep('description: "Batarya elektriklilerin payı ve Çinli grupların toplam payı, Ocak-Ekim.",', 'description: "Batarya elektriklilerin payı, Çinli grupların toplam payı ve pazar toplamı, yıl başından bu yana.",')
rep("      cin_marka_pay_2025: d3.sum(cn, r => +r.yi_gecen) / t25 * 100\n    }];",
    "      cin_marka_pay_2025: d3.sum(cn, r => +r.yi_gecen) / t25 * 100,\n      toplam: t26\n    }];")
rep('description: "Fabrika satırları firma bazında toplanır; değişim Ocak-Ekim 2025\'e göre, pay Ocak-Ekim 2026 toplamına göre.",',
    'description: "Fabrika satırları firma bazında toplanır; değişim geçen yılın aynı dönemine göre, pay bu yılki toplama göre.",')
rep('description: "OSD araç tipi toplamları, Ocak-Ekim 2026 ile 2025.",', 'description: "OSD araç tipi toplamları, yıl başından bu yana, bu yıl ve geçen yıl.",')
rep('description: "OSD Ocak-Ekim toplamları, kapasite kullanımı ve elektrikli otomobil.",', 'description: "OSD yıl başından bu yana toplamları, kapasite kullanımı ve elektrikli otomobil.",')
rep('description: "IEA 2015-2025; 2026 Ocak-Kasım ODMD (tam elektrikli + menzil uzatıcılı + şarjlı hibrit) / otomobil pazarı.",',
    'description: "IEA 2015-2025; son çubuk ODMD yıl başından bu yana (tam elektrikli + menzil uzatıcılı + şarjlı hibrit) / otomobil pazarı.",')
rep('rows.push({etiket: "2026*", pay_pct: ev / top * 100, adet: ev, kaynak: "ODMD, Ocak-Kasım"});',
    'const dm = OT.dn(m)[0];\n    rows.push({etiket: dm.yil + "*", pay_pct: ev / top * 100, adet: ev, kaynak: "ODMD, " + dm.yi});')
rep('description: "ODMD otomobil satışı, motor grubu toplamları; Ocak-Kasım 2026 ve 2025.",', 'description: "ODMD otomobil satışı, motor grubu toplamları; yıl başından bu yana, bu yıl ve geçen yıl.",')
rep('alt: rs.length > 1 ? rs.map(r => r.motor_tipi + ": " + OT.n(+r.yi_bu) + " (2025: " + OT.n(+r.yi_gecen) + ")") : []}; });',
    'alt: rs.length > 1 ? rs.map(r => r.motor_tipi + ": " + OT.n(+r.yi_bu) + " (geçen yıl: " + OT.n(+r.yi_gecen) + ")") : []}; });')
rep('description: "IEA 2025 dünya, Çin ve Türkiye; ODMD Ocak-Kasım 2026 Türkiye.",', 'description: "IEA 2025 dünya, Çin ve Türkiye; ODMD yıl başından bu yana Türkiye.",')

# 7) Cizimlerde ipucu metinleri
rep('[OT.n(r.yi_bu) + " adet (Ocak-Ekim 2026)", "Geçen yıl: " + OT.n(r.yi_gecen), "Değişim: " + OT.pctc(r.degisim_pct), "Pazar payı: "',
    '[OT.n(r.yi_bu) + " adet (" + OT.dl("acea", "yiy") + ")", "Geçen yıl: " + OT.n(r.yi_gecen), "Değişim: " + OT.pctc(r.degisim_pct), "Pazar payı: "')
rep('tip.show(ev, r.guc_kaynagi, ["2026: " + OT.p1(r.pay_2026), "2025: " + OT.p1(r.pay_2025), OT.n(r.adet_2026) + " adet (2026)"])',
    'tip.show(ev, r.guc_kaynagi, [OT.dl("acea", "yil") + ": " + OT.p1(r.pay_2026), OT.dl("acea", "gy") + ": " + OT.p1(r.pay_2025), OT.n(r.adet_2026) + " adet (" + OT.dl("acea", "yiy") + ")"])')
rep('[OT.n(r.yi_bu) + " adet (Ocak-Ekim 2026)", "Geçen yıl: " + OT.n(r.yi_gecen), "Değişim: " + OT.pctc(r.degisim_pct), "Türkiye payı: " + OT.p1(r.pay_pct), "Ekim: " + OT.n(r.ay_bu)',
    '[OT.n(r.yi_bu) + " adet (" + OT.dl("osd", "yiy") + ")", "Geçen yıl: " + OT.n(r.yi_gecen), "Değişim: " + OT.pctc(r.degisim_pct), "Türkiye payı: " + OT.p1(r.pay_pct), OT.dl("osd", "ay") + ": " + OT.n(r.ay_bu)')
rep('[OT.n(r.yi_bu) + " adet (Ocak-Ekim 2026)", "Türkiye payı: "', '[OT.n(r.yi_bu) + " adet (" + OT.dl("osd", "yiy") + ")", "Türkiye payı: "')
rep('[OT.n(r.yi_bu) + " adet (2026)", "Geçen yıl: "', '[OT.n(r.yi_bu) + " adet (" + OT.dl("osd", "yil") + ")", "Geçen yıl: "')
rep('''  [[2024, "var(--cds-chart-muted)", 2], [2025, dash.colors[1], 2], [2026, dash.colors[0], 3]].forEach(([yr, c, sw]) => {''',
    '''  const ys = [...new Set(rows.map(r => r.yil))].sort().slice(-3), YC = [["var(--cds-chart-muted)", 2], [dash.colors[1], 2], [dash.colors[0], 3]].slice(3 - ys.length);
  ys.map((yr, i) => [yr, YC[i][0], YC[i][1]]).forEach(([yr, c, sw], i) => {''')
rep('''.attr("y", y(last.toplam) + (yr === 2024 ? 10 : yr === 2025 ? -6 : 0))''',
    '''.attr("y", y(last.toplam) + (i === ys.length - 3 ? 10 : i === ys.length - 2 ? -6 : 0))''')
rep('''.tickFormat(d => d.length === 4 ? "'" + d.slice(2) : "'26*")''', '''.tickFormat(d => d.length === 4 ? "'" + d.slice(2) : "'" + d.slice(2, 4) + "*")''')
rep('''tip.show(ev, r.etiket === "2026*" ? "2026 Ocak-Kasım" : r.etiket,''', '''tip.show(ev, r.etiket.endsWith("*") ? OT.dl("odmd", "yiy") : r.etiket,''')
rep('''tip.show(ev, r.grup, ["2026: " + OT.n(r.yi_bu) + " (" + OT.p1(r.pay_2026) + ")", "2025: " + OT.n(r.yi_gecen)''',
    '''tip.show(ev, r.grup, [OT.dl("odmd", "yil") + ": " + OT.n(r.yi_bu) + " (" + OT.p1(r.pay_2026) + ")", OT.dl("odmd", "gy") + ": " + OT.n(r.yi_gecen)''')
rep('''tip: r => [OT.n(r.adet) + " adet, Ocak-Kasım 2026", "Tam elektrikli pazar payı: " + OT.p1(r.pay_pct)].concat(r.kasim != null ? ["Kasım: " + OT.n(r.kasim)] : [])''',
    '''tip: r => [OT.n(r.adet) + " adet, " + OT.dl("odmd", "yiy"), "Tam elektrikli pazar payı: " + OT.p1(r.pay_pct)].concat(r.kasim != null ? [OT.dl("odmd", "ay") + ": " + OT.n(r.kasim)] : [])''')

# 8) "Bu ay" cizimi (tek degerler betiginin sonuna)
rep('''dash.draw("sw", (el) => {''', '''dash.draw("degisim", (ol) => {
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
dash.draw("sw", (el) => {''')

# Kalan ay adi var mi?
kalan = [m.group(0) for m in re.finditer(r"(Ocak-Ekim|Ocak-Kasım|ekim_20|kasim_20|ocak_ekim|ocak_kasim|24 Kasım 2026|2 Aralık 2026)", s)]
if kalan:
    raise SystemExit("KALAN AY ADI: %r" % kalan)

# 9) Uc dosyaya bol: isaretleme + iki betik dosyasi
bloklar = list(re.finditer(r"<script>\n?(.*?)</script>\n*", s, re.S))
html = s[:bloklar[0].start()].rstrip() + "\n\n"
ara = s[bloklar[0].start():]
kalan_html = re.sub(r"<script>.*?</script>", "", ara, flags=re.S).strip()
if kalan_html:
    raise SystemExit("Betikler arasinda HTML var: %r" % kalan_html[:200])
temel, cizim = [], []
for b in bloklar:
    kod = b.group(1).strip("\n")
    (temel if ("window.OT = {" in kod or "dash.calc(" in kod) else cizim).append(kod)
html += '<script src="ot-temel.js"></script>\n<script src="ot-cizim.js"></script>\n'
out = os.path.join(KOK, "sayfa")
open(os.path.join(out, "index.html"), "w", encoding="utf-8", newline="\n").write(html)
open(os.path.join(out, "ot-temel.js"), "w", encoding="utf-8", newline="\n").write("\n\n".join(temel) + "\n")
open(os.path.join(out, "ot-cizim.js"), "w", encoding="utf-8", newline="\n").write("\n\n".join(cizim) + "\n")
for f in ["index.html", "ot-temel.js", "ot-cizim.js"]:
    print(f, len(open(os.path.join(out, f), encoding="utf-8").read().encode("utf-8")), "bayt")
print("temel blok", len(temel), "cizim blok", len(cizim))

# 10) CSV'ler: donemden bagimsiz sutunlar + donem + bulten
CSV = {
    "acea_uretici.csv": ({"ekim_2026": "ay_bu", "ekim_2025": "ay_gecen", "ocak_ekim_2026": "yi_bu", "ocak_ekim_2025": "yi_gecen"}, "2026-10", "24 Kasım 2026"),
    "acea_guc.csv": ({"ocak_ekim_2026": "yi_bu", "ocak_ekim_2025": "yi_gecen"}, "2026-10", "24 Kasım 2026"),
    "osd_fabrika.csv": ({"ekim_2026": "ay_bu", "ekim_2025": "ay_gecen", "ocak_ekim_2026": "yi_bu", "ocak_ekim_2025": "yi_gecen", "yil_2025": "gecen_yil", "elektrikli_ocak_ekim_2026": "elektrikli_yi_bu"}, "2026-10", "16 Kasım 2026"),
    "osd_kapasite.csv": ({"kapasite_ocak_ekim_2026": "kapasite_yi_bu", "uretim_ocak_ekim_2026": "uretim_yi_bu", "kapasite_yil_2025": "kapasite_gecen_yil", "uretim_yil_2025": "uretim_gecen_yil"}, "2026-10", "16 Kasım 2026"),
    "osd_tip.csv": ({"ocak_ekim_2025": "yi_gecen", "ocak_ekim_2026": "yi_bu"}, "2026-10", "16 Kasım 2026"),
    "ev_tr_motor.csv": ({"kasim_2025": "ay_gecen", "kasim_2026": "ay_bu", "ocak_kasim_2025": "yi_gecen", "ocak_kasim_2026": "yi_bu"}, "2026-11", "2 Aralık 2026"),
    "ev_tr_marka.csv": ({"kasim_2026": "ay_bu", "ocak_kasim_2026": "yi_bu"}, "2026-11", "2 Aralık 2026"),
    "osd_aylik.csv": ({}, None, None),
}
for f, (ren, donem, bulten) in CSV.items():
    rows = list(csv.reader(open(os.path.join(KOK, "arsiv", f), encoding="utf-8")))
    hdr = [ren.get(h, h) for h in rows[0]]
    eksik = [k for k in ren if k not in rows[0]]
    if eksik: raise SystemExit("%s sutun yok: %s" % (f, eksik))
    if donem:
        hdr += ["donem", "bulten"]
        body = [r + [donem, bulten] for r in rows[1:]]
    else:
        body = rows[1:]
    with open(os.path.join(KOK, "veri", f), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh); w.writerow(hdr); w.writerows(body)
    print(f, hdr)
