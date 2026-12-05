import json, csv, collections
d = json.load(open("ev_dl/iea_all.json", encoding="utf-8"))
AGG = {"World","Europe","European Union","Asia Pacific","Latin America","Middle East and Caspian","Africa","Southeast Asia","Advanced Economies","Developing Economies excl. China"}
TR = {"World":"Dünya","Europe":"Avrupa","European Union":"Avrupa Birliği","China":"Çin","USA":"ABD","Turkiye":"Türkiye","Germany":"Almanya","France":"Fransa","United Kingdom":"Birleşik Krallık","Norway":"Norveç","Japan":"Japonya","Korea":"Güney Kore","India":"Hindistan","Netherlands":"Hollanda","Sweden":"İsveç","Belgium":"Belçika","Italy":"İtalya","Spain":"İspanya","Denmark":"Danimarka","Canada":"Kanada","Brazil":"Brezilya","Thailand":"Tayland","Viet Nam":"Vietnam","Indonesia":"Endonezya","Australia":"Avustralya","Switzerland":"İsviçre","Austria":"Avusturya","Finland":"Finlandiya","Poland":"Polonya","Portugal":"Portekiz","Mexico":"Meksika","Israel":"İsrail","New Zealand":"Yeni Zelanda","Iceland":"İzlanda","Ireland":"İrlanda","Greece":"Yunanistan","Czech Republic":"Çekya","Hungary":"Macaristan","Romania":"Romanya","Malaysia":"Malezya","Singapore":"Singapur","South Africa":"Güney Afrika","Chile":"Şili","Colombia":"Kolombiya","Russia":"Rusya","United Arab Emirates":"BAE","Asia Pacific":"Asya-Pasifik","Latin America":"Latin Amerika","Middle East and Caspian":"Orta Doğu ve Hazar","Africa":"Afrika","Southeast Asia":"Güneydoğu Asya","Advanced Economies":"Gelişmiş ekonomiler","Developing Economies excl. China":"Gelişmekte olanlar (Çin hariç)","Uzbekistan":"Özbekistan","Ukraine":"Ukrayna","Jordan":"Ürdün","Nepal":"Nepal","Philippines":"Filipinler","Cambodia":"Kamboçya","Lao PDR":"Laos","Argentina":"Arjantin","Uruguay":"Uruguay","Costa Rica":"Kosta Rika","Seychelles":"Seyşeller","Bulgaria":"Bulgaristan","Croatia":"Hırvatistan","Cyprus":"Kıbrıs","Estonia":"Estonya","Latvia":"Letonya","Lithuania":"Litvanya","Luxembourg":"Lüksemburg","Slovakia":"Slovakya","Slovenia":"Slovenya"}
rows = collections.defaultdict(dict)
for r in d:
    if r["year"] < 2015: continue
    k = (r["region"], r["year"]); p, m, pt, v = r["parameter"], r["mode"], r["powertrain"], r["value"]
    if m == "Cars" and p == "EV sales" and pt in ("BEV","PHEV","EV"): rows[k]["satis_" + pt.lower()] = v
    elif m == "Cars" and p == "EV sales share" and pt == "EV": rows[k]["satis_payi_pct"] = v
    elif m == "Cars" and p == "EV stock" and pt == "EV": rows[k]["stok_ev"] = v
    elif m == "Cars" and p == "EV stock share" and pt == "EV": rows[k]["stok_payi_pct"] = v
    elif p == "EV charging points":
        key = "sarj_yavas" if "slow" in pt else "sarj_hizli" if "ultra" not in pt else "sarj_ultra"
        rows[k][key] = v
cols = ["bolge","bolge_en","duzey","yil","satis_bev","satis_phev","satis_ev","satis_payi_pct","stok_ev","stok_payi_pct","sarj_yavas","sarj_hizli","sarj_ultra"]
miss = set()
with open("oto/ev_ulke.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(cols)
    for (reg, y), v in sorted(rows.items()):
        if reg not in TR: miss.add(reg)
        w.writerow([TR.get(reg, reg), reg, "toplam" if reg in AGG else "ulke", y] + [v.get(c, "") for c in cols[4:]])
print("missing tr names:", miss)
w25 = rows[("World", 2025)]; print("World 2025", w25)
c = sum(v.get("satis_ev", 0) for (reg, y), v in rows.items() if y == 2025 and reg not in AGG)
print("country sum 2025", c, "vs world", w25["satis_ev"])
top = sorted([(v.get("satis_payi_pct", 0), reg) for (reg, y), v in rows.items() if y == 2025 and reg not in AGG], reverse=True)[:12]; print(top)
print("TR", {y: rows[("Turkiye", y)].get("satis_payi_pct") for y in range(2019, 2026)})
