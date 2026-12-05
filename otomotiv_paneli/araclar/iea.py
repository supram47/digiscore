import json, urllib.request, urllib.parse, sys, time
out = sys.argv[1]
regs = [r for r in json.load(open(out + "/regions.json", encoding="utf-8")) if r]
allr = []
for r in regs:
    u = "https://api.iea.org/electric-vehicles?" + urllib.parse.urlencode({"region": r, "category": "Historical"})
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=60))
    except Exception as e:
        print("ERR", r, e); continue
    allr += d
json.dump(allr, open(out + "/iea_all.json", "w", encoding="utf-8"))
print(len(allr))
print(sorted({(x["parameter"], x["mode"]) for x in allr}))
print(sorted({x["year"] for x in allr})[-3:])
