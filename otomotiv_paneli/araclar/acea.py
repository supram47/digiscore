import csv,sys,os
o=sys.argv[1]
G="""Volkswagen Group|1|AB|286,055 309,595 2,953,969 2,964,109
Volkswagen|0|AB|117,464 122,751 1,167,495 1,209,279
Skoda|0|AB|71,110 78,759 737,926 698,872
Audi|0|AB|51,560 57,883 550,803 541,927
Cupra|0|AB|26,355 25,103 251,336 247,195
Seat|0|AB|11,883 16,899 168,495 180,942
Porsche|0|AB|6,979 7,586 69,944 77,888
Stellantis|1|AB|144,786 157,415 1,678,352 1,621,899
Peugeot|0|AB|46,989 51,731 530,503 552,060
Opel/Vauxhall|0|AB|28,428 35,403 351,874 340,369
Citroen|0|AB|31,201 30,577 329,584 296,687
Fiat|0|AB|23,439 21,776 292,196 232,424
Jeep|0|AB|9,269 9,385 103,821 110,231
Alfa Romeo|0|AB|3,028 4,945 37,699 51,031
Renault Group|1|AB|102,070 113,153 1,074,675 1,115,821
Renault|0|AB|59,037 62,743 613,797 608,974
Dacia|0|AB|41,858 49,474 447,920 498,761
Hyundai Group|1|Kore|80,005 81,358 850,830 879,276
Kia|0|Kore|46,760 40,418 468,627 436,252
Hyundai|0|Kore|33,245 40,940 382,203 443,024
BMW Group|1|AB|86,043 82,260 830,699 800,159
Toyota Group|1|Japonya|77,059 74,660 781,846 776,219
Mercedes-Benz|1|AB|56,496 56,005 576,126 556,907
Geely Group|1|Çin|41,564 36,008 385,515 336,292
BYD|1|Çin|38,755 17,703 322,818 138,736
SAIC Motor|1|Çin|32,592 23,931 304,613 250,324
Ford|1|ABD|26,661 33,388 303,930 360,413
Chery Automobile|1|Çin|34,499 13,754 295,969 86,991
Tesla|1|ABD|12,116 6,859 272,846 180,578
Nissan|1|Japonya|19,180 19,873 224,784 249,275
Suzuki|1|Japonya|13,135 13,843 146,214 147,094
Mazda|1|Japonya|12,987 11,613 145,079 127,416
Jaguar Land Rover Group|1|Hindistan|8,692 7,845 107,808 107,315
Leapmotor|1|Çin|14,056 4,058 102,156 20,830
Honda|1|Japonya|6,253 5,101 65,214 61,944
XPeng|1|Çin|5,793 2,184 40,439 14,881
Mitsubishi|1|Japonya|2,128 2,189 25,829 38,158"""
grp=None;rows=[]
for l in G.splitlines():
    n,g,k,v=l.split("|"); a=[int(x.replace(",","")) for x in v.split()]
    if g=="1": grp=n
    rows.append(dict(uretici=n,grup=grp,grup_satiri=int(g),mensei=k,ekim_2026=a[0],ekim_2025=a[1],ocak_ekim_2026=a[2],ocak_ekim_2025=a[3]))
with open(os.path.join(o,"acea_uretici.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
P=[("Hibrit (HEV)",4165606,3826495),("Batarya elektrikli (BEV)",2901643,2022591),("Benzin",2402042,2960574),("Şarj edilebilir hibrit (PHEV)",1255901,1038894),("Dizel",696959,879567),("Diğer",260649,291320)]
assert sum(p[1] for p in P)==11682800 and sum(p[2] for p in P)==11019441
with open(os.path.join(o,"acea_guc.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["guc_kaynagi","ocak_ekim_2026","ocak_ekim_2025"]); w.writerows(P)
print(len(rows), sum(r["ocak_ekim_2026"] for r in rows if r["grup_satiri"]))
