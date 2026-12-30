"""Makes the two printed menu cards (lunch and dinner) from the website menu (src/data/menu.json):  python3 build.py <work folder>"""
import html, json, pathlib, re, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).parent; ROOT = HERE.parents[1]; TMP = pathlib.Path(sys.argv[1]); TMP.mkdir(parents=True, exist_ok=True)
DATA = json.loads((ROOT / 'src/data/menu.json').read_text().replace("'", '’').replace('butterbean', 'butter bean')); CATS = {c['name']: c['id'] for c in DATA['categories']}
INFO = json.loads((ROOT / 'src/data/restaurant.json').read_text())
LOGO = re.search(r"LOGO_PATH =\s*'([^']+)'", (ROOT / 'src/components/Logo.tsx').read_text()).group(1)
SITE = 'https://b42mauritius.com'
esc = html.escape
def dishes(cat): return [i for i in DATA['items'] if i['category_id'] == CATS[cat] and i['is_available']]
MAINS = dishes('Plats principaux')
def mains(*starts):
    out = [next(i for i in MAINS if i['name'].startswith(s)) for s in starts]; used.extend(i['name'] for i in out); return out
used = []

# English lines for dishes that have none on the website (translated from the French).
EN = {
 'Carpaccio de bœuf': 'Thin slices of beef, rocket, parmesan shavings, homemade semi-dried tomatoes, wholegrain mustard dressing.',
 'Panini jambon de poulet fromage': 'Chicken ham, melted cheese, tomato, rocket, house sauce.',
 'Panini tomate mozzarella pesto maison': 'Melted mozzarella, fresh tomatoes, homemade basil pesto, rocket, a drizzle of olive oil.',
 'Wrap au poulet tandoori': 'Tandoori-marinated chicken, crunchy raw vegetables, spiced yoghurt sauce.',
 'Baguette jambon fumé, burrata & tomates séchées': 'Smoked ham, creamy burrata, rocket, sun-dried tomatoes, olive oil and homemade pesto.',
 'Baguette vindaye de poisson': 'Fresh fish vindaye, onions, chilli, coriander and crunchy raw vegetables.',
 'Club sandwich': 'Grilled chicken, crispy bacon, egg, tomato, lettuce, house sauce.',
 'Wrap à l’agneau': 'Spice-marinated lamb, crunchy raw vegetables, red onions, minted yoghurt sauce.',
 # The website's English line says taro fritters where the French says crispy chicken: the French is followed here.
 'Assortiment de tapas mauricien': 'Vegetable samosas, chilli cakes, crispy chicken and crispy fish fritters, served with homemade tomato chutney.',
}
SERVES = {'L’Assiette du Pêcheur': ('pour 2 personnes', 'Fisherman’s platter for 2 people')}

def money(p): return 'Rs ' + f'{p:,}'.replace(',', ' ')
def item(i, price=True, inline=False):
    fr, *en = [l.strip() for l in i['description'].split('\n') if l.strip()] or ['']
    en = EN.get(i['name'], ' '.join(en)); name, name_en = i['name'], i['name_en']; extra = ''
    if name.endswith(' Roll'): extra = ' <span class="kind">Hiro Sushi (8 pièces)</span>'
    if name in SERVES: extra, name_en = SERVES[name]; extra = f' <em>{extra}</em>'
    if en.rstrip('.').lower() == name_en.lower(): en = ''
    same = name_en.lower() == name.lower()
    tail = ('' if same else f'<b>{esc(name_en)}</b>') + ('' if same or not en else '. ') + esc(en)
    if name.endswith(' Roll'): tail = '<b>8 pieces</b>. ' + tail
    return (f'<div class="dish"><div class="row"><h3>{esc(name)}{extra}</h3>' + (f'<span class="p">{money(i["price"])}</span>' if price else '') + '</div>'
            + (f'<p>{esc(fr)}{" " if fr else ""}<span class="en">{tail}</span></p></div>' if inline else '') + ('' if inline else (f'<p>{esc(fr)}</p>' if fr else '') + (f'<p class="en">{tail}</p>' if tail else '') + '</div>'))
def items(l, **k): return ''.join(item(i, **k) for i in l)
def head(small, a, b, icon, tag='', price=''):
    return (f'<header><svg class="ic" viewBox="0 0 64 64">{ICON[icon]}</svg><small>{small}</small><h2>{a}<br><i>{b}</i></h2>'
            + (f'<span class="tag">{tag}</span>' if tag else '') + (f'<span class="set">{price}</span>' if price else '') + '</header>')
def sub(t, price=''): return f'<h4>{t}' + (f'<span class="p">{price}</span>' if price else '') + '</h4>'
def sec(*x, cls=''): return f'<section class="{cls}">' + ''.join(x) + '</section>'
def flavours(cat):
    l = dishes(cat); assert len({i['price'] for i in l}) == 1
    out = []
    for i in l:
        n = re.sub(rf'^{cat} ', '', i['name'], flags=re.I)
        out.append(f'<li><span>{esc(n)}</span><i>{esc(i["name_en"])}</i></li>')
    return money(l[0]['price']), '<ul>' + ''.join(out) + '</ul>'

ICON = {
 'plate': '<circle cx="32" cy="34" r="22"/><circle cx="32" cy="34" r="14"/><path d="M24 38c4-10 12-12 18-10-1 8-8 13-18 10zm0 0c4-3 8-5 12-6"/>',
 'samosa': '<path d="M8 48 26 14l20 32c-12 5-26 6-38 2zM26 14c2 12 2 24-1 36M34 50l14-22 10 20c-7 3-16 4-24 2zM14 44c3 1 6 1 8 0M44 42c3 1 5 1 7-1"/>',
 'pasta': '<path d="M8 34h48c0 12-9 20-24 20S8 46 8 34zM20 54h24M13 34c0-9 9-11 11-5 1-11 15-11 15 0 3-7 12-4 12 5M22 34c1-5 6-5 7 0M34 34c1-6 7-6 8 0M44 24 58 6M48 27 61 9"/>',
 'pot': '<path d="M12 28h40v16c0 6-4 10-10 10H22c-6 0-10-4-10-10zM8 28h48M12 34H5v6h7M52 34h7v6h-7M22 22c-3-4 3-6 0-11M32 22c-3-4 3-6 0-11M42 22c-3-4 3-6 0-11"/>',
 'fish': '<path d="M5 34c10-16 30-18 43-4l12-9c-3 8-3 16 0 24l-12-8C36 52 15 50 5 34zM19 24c5 6 5 14 0 20M28 14c5 1 9 3 11 8M30 29c3 3 3 6 0 9M37 29c3 3 3 6 0 9"/><circle cx="13.500" cy="31.500" r="1.500"/>',
 'meat': '<path d="M10 40C4 26 18 10 36 12c16 2 22 14 18 24-3 8-11 6-16 11-7 8-23 7-28-7zM16 38c-3-10 8-20 20-19 10 1 14 8 12 13-3 6-10 4-15 9-5 6-14 5-17-3z"/><circle cx="28" cy="30" r="4.500"/>',
 'ice': '<path d="M17 30 32 60l15-30zM15 30a17 17 0 0 1 34 0c0 5-6 5-7 1-2 5-8 5-10 0-2 5-8 5-10 0-1 4-7 4-7-1zM25 45l13-15M29 53l15-19M39 45 26 31M32 13V7"/><circle cx="32" cy="5.500" r="2.500"/>',
 'child': '<path d="M12 20c-6-12 10-14 11-6 3-9 16-9 18 0 2-8 17-5 11 6zM12 20v7h40v-7M16 27c0 16 6 25 16 25s16-9 16-25M26 42c3 4 9 4 12 0"/><circle cx="25" cy="34" r="1.500"/><circle cx="39" cy="34" r="1.500"/>',
 'leaf': '<path d="M32 58V30M32 50C14 50 8 38 10 24c12 0 20 8 22 20M32 44c2-14 10-22 22-22 2 14-6 24-22 26M32 34C22 26 24 12 32 4c8 8 10 22 0 30zM18 32l10 10M46 30 36 42"/>',
 'poke': '<path d="M6 32h52c0 14-10 23-26 23S6 46 6 32zM10 32c1-9 11-11 15-5 2-9 14-9 16-1 5-5 13-1 13 6M25 27c-1 2-1 4 0 5M41 26c1 2 1 4 0 6"/><circle cx="18" cy="17" r="4"/><path d="M34 12l9-4 3 7-9 4z"/>',
 'bread': '<path d="M8 26c0-12 12-16 24-16s24 4 24 16zM6 32c4-4 8 3 13 0s8 3 13 0 8 3 13 0 9 3 13 0M8 38h48M8 44h48c0 7-4 10-10 10H18C12 54 8 51 8 44zM22 18l3 1M32 15l3 1M42 19l3 1"/>',
 'crepe': '<path d="M8 26v20c0 5 11 10 24 10s24-5 24-10V26M8 33c0 5 11 10 24 10s24-5 24-10M8 40c0 5 11 10 24 10s24-5 24-10M24 24l9-4 8 4-9 4zM24 24v4l8 4 9-4v-4M32 28v4M44 33c0 4 4 4 4 8"/><ellipse cx="32" cy="26" rx="24" ry="10"/>',
 'cake': '<path d="M6 34 44 16c8 2 13 8 14 18zM6 34v18h52V34M6 43h52M44 16c0-6 7-7 8-2"/>',
}

def rows(url):
    r = subprocess.run(['swift', str(HERE / 'qr.swift'), url], capture_output=True, text=True, check=True).stdout.split()
    r = [l for l in r if '1' in l]; a = min(l.index('1') for l in r); b = max(l.rindex('1') for l in r); return [l[a:b + 1] for l in r]
def qr():
    r = rows(SITE); n = len(r); s = 52 / n; assert n == len(r[0])
    return '<svg viewBox="0 0 100 100" class="qr"><circle cx="50" cy="50" r="50" fill="#3e5645"/><rect x="16.500" y="16.500" width="67" height="67" rx="4" fill="#fff"/><path fill="#3e5645" d="' + ''.join(f'M{24+x*s:.3f} {24+y*s:.3f}h{s+.02:.3f}v{s+.02:.3f}h-{s+.02:.3f}z' for y, l in enumerate(r) for x, c in enumerate(l) if c == '1') + '"/></svg>'

def mountain():
    """Lion Mountain as one dark shape cut by white lines, above the lagoon."""
    ns = {}; src = (ROOT / 'print/kids/art.py').read_text(); s = src.index('BACK = ['); exec(src[s:src.index("sym('mountain'")], ns); sm = ns['smooth']
    cuts = [[(116,40),(150,96),(120,160),(96,282)], [(150,96),(260,82)], [(120,160),(-60,226)], [(150,96),(250,150),(330,104)], [(250,150),(230,220),(262,284)], [(250,150),(380,176),(430,122)], [(380,176),(400,230),(384,284)], [(380,176),(520,190),(566,140)], [(520,190),(560,240),(548,284)], [(520,190),(640,212),(690,214)], [(110,212),(236,206)], [(392,226),(552,224)]]
    waves = ''.join(f'<path d="M{x} {y}' + 'q7-5 14 0t14 0' * n + f'" fill="none" stroke="#3e5645" stroke-width="2.200" stroke-linecap="round"/>' for x, y, n in ((40, 90, 3), (150, 90, 4), (92, 99, 2), (166, 99, 2)))
    return f'<svg class="mt" viewBox="-4 -4 308 110"><path d="{sm(ns["BACK"])}Z" fill="#3e5645"/>' + ''.join(f'<path d="{sm(c)}" fill="none" stroke="#fff" stroke-width="2.400"/>' for c in cuts) + waves + '</svg>'

# The poke bowls share the same base: it is written once, then what changes in each bowl.
BASE = 'riz sushi, concombre, carottes, chou rouge, edamame, oignons nouveaux, graines de sésame'
BASE_EN = 'sushi rice, cucumber, carrots, red cabbage, edamame, spring onions, sesame seeds'
def pokes():
    out = []
    for i in dishes('Poke bowls'):
        d = i['description']; assert f', {BASE} et ' in d and f', {BASE_EN} and ' in d
        out.append(item({**i, 'description': d.replace(f', {BASE} et ', ', ').replace(f', {BASE_EN} and ', ', ')}, inline=True))
    return f'<p class="note">Dans chaque bol : {BASE}. <em>In every bowl: {BASE_EN}.</em></p>' + ''.join(out)
gp, gl = flavours('Glaces'); sp, so = flavours('Sorbets')
KIDS = [('Poulet pané', 'Frites maison ou légumes.', 'Crispy chicken', 'Homemade fries or vegetables.'),
        ('Pâtes, sauce au choix', 'Tomate maison ou crème de parmesan.', 'Pasta with your choice of sauce', 'Homemade tomato or creamy parmesan.'),
        ('Poisson croustillant', 'Frites maison ou légumes.', 'Crispy fish', 'Homemade fries or vegetables.')]
kids = ''.join(f'<div class="dish"><h3>{a}</h3><p>{b}</p><p class="en"><b>{c}</b>. {d}</p></div>' for a, b, c, d in KIDS)
kids += '<div class="dish"><h3>+ une boule de glace</h3><p>Vanille ou chocolat. <span class="en"><b>One scoop of ice cream</b>. Vanilla or chocolate.</span></p></div>'

def cover(service): return f'''<div class="cover"><svg class="logo" viewBox="150 90 2370 2640"><path fill-rule="evenodd" d="{LOGO}"/></svg>
<div class="line">Cuisine du monde aux accents mauriciens</div>{mountain()}<div class="place">{service}</div><div class="where">Beau Vallon</div>
<div class="low">{QR}<div class="bon"><small>La Gazette du B42</small><h2>BON<br><i>APPÉTIT</i></h2><p>Scannez pour voir la carte en ligne<br><em>Scan to see the menu online</em></p></div></div></div>'''
def col(*x, style=''): return f'<div class="col" style="{style}">' + ''.join(x) + '</div>'
QR = qr()

# The sections. Which ones are served at lunch or dinner follows the website (ONLY in src/menu.ts).
ENTREES = sec(head('Les', 'EN-', 'TRÉES', 'plate'), items(dishes('Starters / Entrées')))
SALADES = sec(head('Les', 'SA-', 'LADES', 'leaf'), items(dishes('Salades')))
PATES = sec(head('Les', 'PÂ-', 'TES', 'pasta'), items(mains('Tagliatelles', 'Linguine', 'Penne')), sub('Et un risotto'), items(mains('Risotto')))
TAPAS = sec(head('Les', 'TA-', 'PAS', 'samosa', 'À partager / To share'), items(dishes('Tapas | À partager')))
CURRYS = sec(head('Les', 'CUR-', 'RYS', 'pot'), items(mains('Curry poulet', 'Curry vert')), sub('Notre salmi'), items(mains('Salmi')))
MER = sec(head('Poissons &', 'CRUS-', 'TACÉS', 'fish'), items(mains('Pêche', 'Camaron', 'Langouste', 'L’Assiette')))
VIANDES = sec(head('Les', 'VIAN-', 'DES', 'meat'), items(mains('Tagliata', 'Entrecôte', 'Souris')))
DESSERTS = sec(head('Les', 'DES-', 'SERTS', 'ice'), items(dishes('Desserts')), sub('Glaces, 3 boules&nbsp;<em>/ Ice cream, 3 scoops</em>', gp), gl, sub('Sorbets', sp), f'<div class="sorb">{so}</div>')
KIDSBOX = sec(head('Les petits', 'GOUR-', 'MANDS', 'child', '', 'Rs 395'), '<p class="note">Jusqu’à 12 ans. Un plat au choix + une glace. <em>Up to 12 years old. One dish of your choice + one ice cream.</em></p>', kids, cls='kids')
SANDWICHES = sec(head('Les', 'SAND-', 'WICHES', 'bread'), items(dishes('Sandwiches'), inline=True))
POKES = sec(head('Les', 'POKE', 'BOWLS', 'poke'), pokes())
CREPES = sec(head('Les', 'CRÊ-', 'PES', 'crepe'), items(dishes('Nos crêpes')), sub('Et nos gâteaux&nbsp;<em>/ Our cakes</em>'), items(dishes('Nos gâteaux')))
assert sorted(used) == sorted(i['name'] for i in MAINS), 'a main course is missing'

DAYS = {'Lundi et mardi': 'Monday and Tuesday', 'Mercredi': 'Wednesday', 'Jeudi': 'Thursday', 'Vendredi et samedi': 'Friday and Saturday', 'Dimanche': 'Sunday'}
HOURS = '<div class="hours"><h4>Ouverture&nbsp;<em>/ Opening hours</em></h4>' + ''.join(f'<div><span>{h["days"]} <i>/ {DAYS[h["days"]]}</i></span><b>{h["time"]}</b></div>' for h in INFO['hours']) + '</div>'
FOOT = f'<footer><b>{INFO["address"]}</b><span>{INFO["phone"]}</span><span>WhatsApp {INFO["whatsapp"]}</span><span>b42mauritius.com</span></footer>'
INSIDE = col(MER, VIANDES, style='--g:4.6mm') + col(DESSERTS, KIDSBOX)
CARDS = {
 'lunch': (cover('Lunch'), col(SALADES, PATES) + col(TAPAS, CURRYS), INSIDE, col(SANDWICHES, POKES) + col(CREPES, HOURS, style='--g:2.4mm')),
 'dinner': (cover('Dinner'), col(ENTREES, PATES) + col(TAPAS, CURRYS), INSIDE,
            f'<div class="end"><svg class="logo" viewBox="150 90 2370 2640"><path fill-rule="evenodd" d="{LOGO}"/></svg><div class="line">Merci et à bientôt</div><p><em>Thank you, see you soon</em></p>{HOURS}</div>'),
}

CSS = '''@page{size:210mm 297mm;margin:0}*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#1d2b24;--green:#3e5645;--gold:#c0841f;--grey:#4a5a51}
body{font-family:"Avenir Next Condensed";color:var(--ink);-webkit-print-color-adjust:exact;font-size:9.4pt;line-height:1.24}
.page{width:210mm;height:297mm;padding:14mm 13mm 11mm;display:grid;grid-template-columns:1fr 1fr;gap:0 11mm;break-after:page;position:relative;overflow:hidden}
.col{display:flex;flex-direction:column;justify-content:space-between;height:272mm}
.back{--g:1.45mm;padding-top:11mm}.back .col{height:264mm}.back header{margin-bottom:1.900mm;padding-bottom:1.500mm}.back .note{font-size:9.4pt;font-weight:500}
header{position:relative;border-bottom:.35mm solid var(--ink);padding-bottom:2mm;margin-bottom:2.6mm;min-height:20mm}
header small{display:block;font-weight:500;font-size:9.5pt;line-height:1;text-transform:uppercase;letter-spacing:.04em}
h2{font-family:"Avenir Next";font-weight:800;font-size:25pt;line-height:.96;letter-spacing:-.01em;margin-top:.8mm;color:var(--green)}
h2 i{font-style:normal}
.ic{position:absolute;right:0;top:-1mm;width:17mm;height:17mm;fill:none;stroke:#8d9a92;stroke-width:1.5;stroke-linejoin:round;stroke-linecap:round}
.tag{position:absolute;right:20mm;bottom:2.4mm;font-size:8.2pt;font-weight:700;text-transform:uppercase;letter-spacing:.07em;border:.3mm solid var(--gold);color:var(--gold);border-radius:9mm;padding:0.5mm 2.4mm}
.dish{margin-bottom:var(--g,2.2mm);break-inside:avoid}
.row{display:flex;justify-content:space-between;gap:4mm;align-items:baseline}
h3{font-size:11pt;font-weight:600;line-height:1.12;text-transform:uppercase;letter-spacing:.01em}
h3 em{font-style:normal;text-transform:none;color:var(--gold);white-space:nowrap}
.p{flex:none;font-size:11pt;font-weight:700;white-space:nowrap;font-variant-numeric:tabular-nums}
p{color:var(--ink)}.en{font-style:italic;color:var(--grey);font-size:8.9pt}.en b{font-weight:600}
h4{display:flex;align-items:baseline;color:var(--green);font-size:10.5pt;font-weight:700;text-transform:uppercase;letter-spacing:.1em;margin:3mm 0 1.6mm}
h4 em{font-weight:500;text-transform:none;letter-spacing:.02em}h4 em:before{content:' '}h4 .p{text-transform:none;color:var(--ink);letter-spacing:0;margin-left:auto}
ul{list-style:none}.col ul{display:grid;grid-template-columns:1fr 1fr;gap:.6mm 5mm}.col li span{font-weight:600;text-transform:uppercase;font-size:9.6pt;display:block}.col li i{color:var(--grey);font-size:8.9pt;display:block;line-height:1.05}
.col .sorb ul{grid-template-columns:1fr 1fr 1fr}
.back .col{font-size:9.1pt}.back .en{font-size:8.6pt}
.kind{display:inline-block;white-space:nowrap;margin-left:1.500mm;padding:.35mm 2.200mm;border-radius:9mm;background:var(--green);color:#fff;font-size:7.800pt;font-weight:700;letter-spacing:.07em;line-height:1.25;vertical-align:.35mm}
.kids{border:.4mm solid var(--gold);border-radius:4mm;padding:4mm 4.500mm 2.400mm}.kids .set{position:absolute;right:20mm;top:1mm;font-size:17pt;font-weight:800;color:var(--ink)}
.note{font-weight:600;font-size:10pt;margin-bottom:2mm}.note em{font-weight:500;color:var(--grey)}
footer{position:absolute;left:13mm;right:13mm;bottom:9mm;border-top:.35mm solid var(--ink);padding-top:2.4mm;display:flex;justify-content:space-between;font-size:10pt;font-weight:500}footer b{color:var(--gold);text-transform:uppercase;letter-spacing:.06em}
.page.c{display:block;padding:0}.cover{height:297mm;display:flex;flex-direction:column;align-items:center;padding-top:32mm}
.logo{width:50mm;height:55.700mm;fill:var(--green)}.line{margin-top:6mm;font-size:12.500pt;font-weight:500;text-transform:uppercase;letter-spacing:.2em}
.mt{width:104mm;margin-top:9mm}.place{margin-top:7mm;width:86mm;text-align:center;border:solid var(--ink);border-width:.3mm 0;padding:1.900mm;color:var(--gold);font-weight:800;font-size:24pt;line-height:1.1;letter-spacing:.16em;text-transform:uppercase}
.where{margin-top:3mm;font-size:11.500pt;font-weight:500;text-transform:uppercase;letter-spacing:.2em}
.end{grid-column:1/3;display:flex;flex-direction:column;align-items:center;padding-top:52mm}.end .hours{width:104mm;margin-top:18mm}.end p{font-size:12pt;margin-top:2mm;color:var(--grey)}
.hours div{display:flex;justify-content:space-between;font-size:10.500pt;padding:1.100mm 0;border-top:.2mm solid #c5cdc8}.hours i{color:var(--grey)}.hours h4{margin-bottom:2mm}
.low{margin-top:18mm;display:flex;align-items:center;gap:10mm}.qr{width:58mm;height:58mm}.bon small{font-size:13pt;font-weight:600;text-transform:uppercase;letter-spacing:.08em}.bon h2{font-size:39pt;margin:1.500mm 0 3mm}.bon p{font-size:10.500pt}.bon em{color:var(--grey)}
'''
CHECK = '''<script>addEventListener('load',()=>{const o=[];document.querySelectorAll('.col').forEach((c,i)=>{const k=[...c.children].reduce((s,e)=>s+e.getBoundingClientRect().height,0);o.push('col'+(i+1)+' '+Math.round(k/3.7795)+'/'+Math.round(c.clientHeight/3.7795)+'mm')});document.body.dataset.fit=o.join(' | ')})</script>'''
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
def chrome(*a): return subprocess.run([CHROME, '--headless=new', '--disable-gpu', f'--user-data-dir={tempfile.mkdtemp()}', *a], capture_output=True, text=True, timeout=40).stdout
for card, (p1, p2, p3, p4) in CARDS.items():
    doc = f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>B42 – Carte {card}</title><style>{CSS}</style><body><div class="page c">{p1}</div><div class="page">{p2}</div><div class="page">{p3}</div><div class="page back">{p4}{FOOT}</div>'
    page, fit = TMP / f'{card}.html', TMP / f'{card}-fit.html'; page.write_text(doc); fit.write_text(doc + CHECK)
    print(card, re.search(r'data-fit="([^"]*)"', chrome('--dump-dom', '--window-size=900,1200', fit.as_uri())).group(1))
    a4 = HERE / f'B42-carte-{card}-A4.pdf'; new = TMP / f'{card}.pdf'; new.unlink(missing_ok=True)
    chrome('--no-pdf-header-footer', f'--print-to-pdf={new}', page.as_uri()); a4.write_bytes(new.read_bytes())
    subprocess.run(['swift', str(HERE / 'a3.swift'), str(a4), str(HERE / f'B42-carte-{card}-A3-a-plier.pdf')], check=True)
