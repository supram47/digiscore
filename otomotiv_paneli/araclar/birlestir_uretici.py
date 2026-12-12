# 8 Aralik 2026: arsiv/uretici_dunya.csv'yi 2015-2025 ve 17 gruba genisletir.
# Girdi: <klasor>/temel_2021_2025.csv (ilk surum, 8 grup) + scratchpad/arastirma/*.csv (ajan arastirmasi, her satir resmi kaynak URL'li).
# Kurallar:
#  - Kucuk duzeltmede son revize deger, kapsami degistiren yeniden duzenlemede ilk yayimlanan deger + kirilma.
#  - Kapsam metni grup icinde tek tip; yalnizca gercek kirilma yilinda degisir (grafik kirilmayi kapsam degisiminden cizer).
#  - Bulunamayan yil bos kalir; grup sirketlerinden biri bossa grup toplami da bos (calc kurali).
# Kullanim: python araclar/birlestir_uretici.py <arastirma_klasoru>
import csv, io, sys, os

AR = sys.argv[1]
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(KOK, 'arsiv', 'uretici_dunya.csv')

def oku(p):
    return list(csv.DictReader(io.open(p, encoding='utf-8-sig')))

eski = oku(os.path.join(AR, 'temel_2021_2025.csv'))  # ilk 8 grup, 2021-2025 (8 Ara 2026 ilk surum); cikti dosyasindan okunmaz
yeni = []
for f in ['japonya.csv', 'avrupa.csv', 'abd_stellantis.csv', 'kore_byd.csv', 'cin.csv']:
    yeni += oku(os.path.join(AR, f))

# Grup adlarini ve sirket adlarini mevcut seriyle esle
GRUP = {'Toyota Motor': 'Toyota', 'Honda Motor': 'Honda', 'Nissan Motor': 'Nissan', 'Suzuki Motor': 'Suzuki', 'Mazda Motor': 'Mazda'}
def grup_adi(r):
    g = r['grup'].strip()
    return GRUP.get(g, g)

ATLA = set()
# Stellantis'in kendi 2020/2021 proforma satirlari: 2020 FCA+PSA ile ayni, 2021 mevcut seride var
for r in yeni:
    if r['grup'] == 'Stellantis' and r['sirket'].startswith('Stellantis'):
        ATLA.add(id(r))
    # Chery: yalniz grup serisi (Chery Holding), listeli sirket ve izahnameden turetilen satirlar kullanilmaz
    if r['grup'] == 'Chery' and not r['sirket'].startswith('Chery Holding'):
        ATLA.add(id(r))

# Son revize deger ya da bilincli bos birakma
DEGER = {
    ('Renault Grubu', 2015): '',          # Lada haric; 2016 ile karsilastirilamaz, sahte sicrama olur
    ('Renault Grubu', 2017): '3762077',   # 2018 bulteninde revize
    ('Renault Grubu', 2018): '3884273',   # sonraki bultende revize
    ('Nissan', 2017): '5769277',          # Nissan IR aylik resmi dosyalarinin toplami (yontem 2022-2023 yayimlanmis toplamlarini birebir veriyor)
    ('Nissan', 2018): '5486913',
    ('Nissan', 2019): '4958200',
    ('Nissan', 2020): '3629672',
    ('Nissan', 2021): '3586953',
    # Hyundai 2016: 4.860.049 korunur (2019 Surdurulebilirlik Raporu, en guncel resmi belge; Aralik 2017 IR'daki 4.815.542 sonra tekrarlanmadi)
}
URL = {  # revize degerin yayimlandigi belge
    ('Renault Grubu', 2017): ('https://media.renaultgroup.com/?p=73558', '2018 yillik satis bulteninde revize deger'),
    ('Renault Grubu', 2018): ('https://media.renaultgroup.com/?p=70810', '2019 yillik satis bulteninde revize deger'),
}
NOT_EK = {('Nissan', y): 'Takvim yili toplami Nissan IR aylik resmi dosyalarindan toplandi.' for y in range(2017, 2022)}

# Tek tip kapsam metinleri (yil araligi -> metin). Kirilma = metnin degistigi yil.
def kapsam(g, s, y):
    if g == 'Toyota': return 'Daihatsu ve Hino hariç, Çin ortaklıkları dahil'
    if g == 'VW Grubu': return ('Kamyon ve otobüs (MAN, Scania) ve Çin ortaklıkları dahil' + ('; Crafter hariç' if y < 2017 else ''))
    if g == 'Honda': return 'Otomobil, Çin ortaklıkları dahil'
    if g == 'Nissan':
        if y < 2022: return 'Çin ortaklığı (Dongfeng hafif ticari dahil) dahil'
        if y < 2025: return 'Çin ortaklığı dahil; Dongfeng hafif ticari Ekim 2022 sonrası hariç'
        return 'Çin ortaklığı dahil; Hindistan tesisinde yalnız Nissan modelleri'
    if g == 'Suzuki': return 'Otomobil, Maruti Suzuki dahil; ön (kesinleşmemiş) değerler'
    if g == 'Mazda': return 'Meksika tesisinde başka marka araçlar dahil' if y <= 2020 else 'Yalnız Mazda tesisleri ve markası'
    if g == 'BMW Grubu': return 'Otomobil (BMW, MINI, Rolls-Royce), BMW Brilliance dahil'
    if g == 'Mercedes-Benz': return 'Mercedes-Benz Cars ve Vans satışı, Beijing Benz dahil, kamyon hariç'
    if g == 'Renault Grubu':
        if y <= 2017: return 'Renault, Dacia, Renault Samsung, Lada dahil'
        if y <= 2020: return 'Lada ve Çin Jinbei-Huasong dahil'
        if y == 2021: return 'Lada dahil, Çin Jinbei-Huasong hariç'
        return 'Rusya (Renault Rusya, Lada) hariç'
    if g == 'GM': return 'Konsolide + Çin ortaklıkları'  # 2015-2017 Opel haric yeniden duzenlenmis: seri tutarli, kirilma degil
    if g == 'Ford': return 'Ford markalı ortaklık araçları ve JMC dahil'
    if g == 'Tesla': return 'Tek şirket'
    if g == 'Stellantis':
        if y <= 2016: return 'FCA sevkiyatı + Groupe PSA satışı; Opel yok'
        if y <= 2020: return 'FCA sevkiyatı + Groupe PSA satışı; Opel Ağustos 2017den dahil'
        return 'Birleşik sevkiyat, konsolide olmayan ortaklıklar dahil; 2021 proforma'
    if g == 'Hyundai-Kia':
        if s == 'Hyundai Motor': return 'Genesis dahil; Kore perakende + yurt dışı bayiye satış, Çin ortaklığı dahil'
        return 'Kore perakende + yurt dışı bayiye satış, Çin ortaklığı dahil' + ('; CKD hariç eski seri' if y <= 2018 else '')
    if g == 'BYD': return 'Konsolide; içten yanmalı üretim Mart 2022de bitti'
    if g == 'Geely':
        if y <= 2016: return 'Geely Auto, ihracat dahil'
        if y <= 2020: return 'Geely Auto + Lynk & Co %100'
        if y <= 2023: return 'Geely Auto + Lynk & Co + Zeekr + Livan'
        return 'Geely Auto + Lynk & Co + Zeekr, Livan hariç'
    if g == 'Chery': return 'Chery Holding grubu, ihracat dahil' + ('; yuvarlanmış yayımlandı' if y in (2019, 2020) else '')
    sys.exit('kapsam yok: ' + g)

OLCU = {'Satış': 'Satış', 'Üretim': 'Üretim', 'Sevkiyat': 'Sevkiyat', 'Bayiye satış': 'Bayiye satış'}
SIRKET = {'Volkswagen AG': 'Volkswagen Grubu', 'General Motors': 'General Motors', 'Ford Motor': 'Ford', 'Toyota (Lexus dahil)': 'Toyota ve Lexus'}

out = {}
def ekle(g, s, olcu, y, adet, kaynak, url, nt):
    out[(g, s, y)] = {'grup': g, 'sirket': s, 'olcu': olcu, 'kapsam': kapsam(g, s, y), 'yil': y, 'adet': adet, 'kaynak': kaynak, 'url': url, 'not': nt}

for r in eski:
    y = int(r['yil'])
    ekle(r['grup'], r['sirket'], r['olcu'], y, r['adet'], r['kaynak'], '', '')
for r in yeni:
    if id(r) in ATLA: continue
    g = grup_adi(r); y = int(r['yil'])
    s = r['sirket'].strip()
    if g == 'Toyota': s = 'Toyota ve Lexus'
    elif g == 'VW Grubu': s = 'Volkswagen Grubu'
    elif g in ('Hyundai-Kia',) and s.startswith('Hyundai'): s = 'Hyundai Motor'
    elif g == 'Ford': s = 'Ford'
    elif g == 'GM': s = 'General Motors'
    elif g == 'Chery': s = 'Chery Holding'
    olcu = OLCU.get(r['olcu'].strip(), r['olcu'].strip())
    k = (g, s, y)
    adet = r['adet'].strip()
    for key in ((g, y), (s, y)):
        if key in DEGER: adet = DEGER[key]
    nt = (r.get('not') or '').strip()
    if (g, y) in NOT_EK: nt = NOT_EK[(g, y)] + ' ' + nt
    if k in out and out[k]['adet']:
        # Mevcut (2021-2025) seri korunur, yalniz URL eklenir; cakisma varsa durdur
        if adet and adet != out[k]['adet'] and (g, y) not in DEGER and (s, y) not in DEGER:
            sys.exit('cakisma %s %s %s: mevcut %s, yeni %s' % (g, s, y, out[k]['adet'], adet))
        if not out[k]['url']: out[k]['url'] = r['url']
        continue
    url = r['url'].strip()
    if (g, y) in URL: url, ek = URL[(g, y)]; nt = ek + '. ' + nt
    ekle(g, s, olcu, y, adet, r['kaynak'].strip(), url, nt)

rows = sorted(out.values(), key=lambda r: (r['grup'], r['sirket'], r['yil']))
with io.open(CSV, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['grup', 'sirket', 'olcu', 'kapsam', 'yil', 'adet', 'kaynak', 'url', 'not'])
    w.writeheader(); w.writerows(rows)
print(len(rows), 'satir;', sum(1 for r in rows if not r['adet']), 'bos')
