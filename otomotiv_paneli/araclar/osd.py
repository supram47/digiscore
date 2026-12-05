import csv
F=[# firma,tesis,il,grup,ekim26,ekim25,oe26,oe25,yil25,elek26
("Anadolu Isuzu","Çayırova","Kocaeli","Ticari",416,585,4714,4240,5276,0),
("Ford Otosan","Gölcük ve Yeniköy","Kocaeli","Ticari",35675+8086,31243+10384,295399+78913,(337124-31189-28527)+(104473-9912-8509),337124+104473,0),
("Ford Otosan","Eskişehir","Eskişehir","Ticari",681,969,7526,10249-915-893,10249,0),
("Hattat Traktör","Çerkezköy","Tekirdağ","Traktör",72,72,584,624-40-33,624,0),
("Hyundai Motor Türkiye","İzmit","Kocaeli","Otomobil",13500,15800,139380,197000-14300-8000,197000,16442),
("Karsan","Bursa","Bursa","Ticari",43,88,530,781-134-123,781,0),
("Mercedes-Benz Türk","Aksaray","Aksaray","Ticari",2079,1768,17775,18943-1955-1488,18943,0),
("Mercedes-Benz Türk","Hoşdere","İstanbul","Ticari",416,406,3700,4460-373-319,4460,0),
("MAN Türkiye","Akyurt","Ankara","Ticari",331,381,3430,4025-438-322,4025,0),
("Otokar","Arifiye","Sakarya","Ticari",466,517,4471,5660-641-497,5660,0),
("Oyak Renault","Bursa","Bursa","Otomobil",33921,35815,264966,387113-35814-37702,387113,0),
("Temsa","Adana","Adana","Ticari",255,360,2744,3030-259-310,3030,0),
("Tofaş","Bursa","Bursa","Otomobil ve ticari",9115,12977,108817,131666-13737-15563,131666,0),
("Toyota","Arifiye","Sakarya","Otomobil",16376,20557,160154,209664-21433-21650,209664,0),
("Türk Traktör","Ankara ve Erenler","Ankara/Sakarya","Traktör",1720,1795,16633,25833-1458-1336,25833,0)]
s=lambda i:sum(r[i] for r in F)
print("ekim26",s(4),"=123152","ekim25",s(5),"=133717","oe26",s(6),"=1109736","oe25",s(7),"=1187015","yil25",s(8),"=1445921")
with open("oto/osd_fabrika.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f);w.writerow(["firma","tesis","il","urun_grubu","ekim_2026","ekim_2025","ocak_ekim_2026","ocak_ekim_2025","yil_2025","elektrikli_ocak_ekim_2026"]);w.writerows(F)
A={2024:[112719,136765,141441,101548,136976,104110,120185,55575,127213,125745,122489,126168],
   2025:[107268,118115,126925,122922,137121,110071,131073,74601,125202,133717,133104,125802],
   2026:[100891,117843,108313,128484,91589,126498,105724,75523,131719,123152]}
O={2024:[67059,83955,87260,61835,91823,68811,81434,29398,85573,85155,80058,82152],
   2025:[67043,74461,79423,74450,79806,63918,82346,43032,72991,79851,78955,76262],
   2026:[55504,65319,60541,68912,51091,67113,56186,33503,70197,63797]}
print("tot",{y:sum(v) for y,v in A.items()},"oto",{y:sum(v) for y,v in O.items()})
with open("oto/osd_aylik.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f);w.writerow(["yil","ay","toplam","otomobil"])
    for y in A:
        for i,v in enumerate(A[y]): w.writerow([y,i+1,v,O[y][i]])
T=[("Otomobil",717321,592163),("Kamyonet",317805,376987),("Minibüs",86227,79000),("Ağır kamyon",23941,25301),("Traktör",23590,17217),("Otobüs",10037,10408),("Hafif kamyon",4111,4427),("Midibüs",3983,4233)]
print("tip",sum(t[1] for t in T),sum(t[2] for t in T))
K=[("Hafif araç",1674440,1048150,2012699,1368033),("Kamyon",49830,29728,59800,34206),("Otobüs",14860,10408,16942,12425),("Midibüs",7050,4233,8460,4800),("Traktör",62500,17217,75000,26457)]
print("kap",[sum(k[i] for k in K) for i in (1,2,3,4)],"=1808680,1109736,2172901,1445921")
with open("oto/osd_tip.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f);w.writerow(["arac_tipi","ocak_ekim_2025","ocak_ekim_2026","kapasite_ocak_ekim_2026","kapasite_yil_2025","uretim_yil_2025"])
    kk={"Hafif araç":K[0]}
    for t in T: w.writerow(list(t)+["","",""])
    for k in K: w.writerow(["KAPASITE "+k[0],"",k[2],k[1],k[3],k[4]])
