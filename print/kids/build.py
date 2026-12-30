"""Builds the kids' activity sheet. Run: python3 build.py (needs Google Chrome). Change MENU or the texts below, then run again."""
import math, random, subprocess, sys, tempfile, pathlib
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from art import CSS, DEFS, PALETTE, S, use, logo

HERE = pathlib.Path(__file__).parent
# French name, French text, English name, English text (words joined by _ stay on one line)
MENU = [('Poulet pané', 'frites maison ou légumes', 'Crispy chicken', 'homemade fries or vegetables'),
        ('Pâtes', 'sauce au choix : tomate_maison ou_crème_de_parmesan', 'Pasta', 'sauce of your choice: homemade tomato_or_creamy_parmesan'),
        ('Poisson croustillant', 'frites maison ou légumes', 'Crispy fish', 'homemade fries or vegetables')]
SWEET = ('La petite douceur', 'une boule de glace : vanille_ou_chocolat', 'A sweet treat', 'one scoop of ice cream: vanilla or chocolate')
PRICE = 'Rs 395'
G, INK, GOLD = '#3e5645', '#22322a', '#b98a3a'

def T(x, y, s, size, cls='b', anchor='middle', fill=INK, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}" text-anchor="{anchor}" fill="{fill}" {extra}>{s}</text>'
def h_of(name, w): return w * S[name][1] / S[name][0]
def at(name, cx, cy, w, **k): return use(name, cx - w/2, cy - h_of(name, w)/2, w, **k)
def fit(name, cx, cy, box, **k):
    W, H, _ = S[name]; return at(name, cx, cy, box * W / max(W, H), **k)
def wave(x0, x1, y, color=GOLD, w=.8):
    d = f'M{x0} {y}'; n = max(2, round((x1 - x0) / 6)); s = (x1 - x0) / n
    for i in range(n): d += f' q{s/2:.2f} {-2.4 if i % 2 else 2.4} {s:.2f} 0'
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
def title(y, name, fr, en, x0=10, x1=200):
    m = (x0 + x1) / 2; half = len(name) * 2.35 + 5
    return wave(x0, m - half, y - 2.2) + wave(m + half, x1, y - 2.2) + T(m, y, name, 7.2, 'h', fill=G) + T(m, y + 6, fr, 4) + T(m, y + 10.4, en, 3.1, 'i', fill='#5d6f64')

# ---------------------------------------------------------------- maze in the shape of Mauritius
COAST = [(57.614,-19.983),(57.66,-20.005),(57.69,-20.06),(57.72,-20.11),(57.765,-20.19),(57.79,-20.24),(57.775,-20.285),(57.735,-20.36),(57.71,-20.41),(57.715,-20.445),(57.64,-20.49),(57.52,-20.52),(57.40,-20.505),(57.315,-20.46),(57.355,-20.42),(57.365,-20.36),(57.37,-20.325),(57.363,-20.275),(57.40,-20.21),(57.49,-20.155),(57.50,-20.11),(57.545,-20.035),(57.58,-20.01)]
COLS, ROWS = 20, 23
def grid_xy(lon, lat): return (lon - 57.315) / .475 * COLS, (-19.983 - lat) / .537 * ROWS
def inside(px, py, poly):
    r = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1: r = not r
    return r
poly = [grid_xy(*p) for p in COAST]
CELLS = {(x, y) for x in range(COLS) for y in range(ROWS) if inside(x + .5, y + .5, poly)}
NB = ((1, 0), (-1, 0), (0, 1), (0, -1))
def flood(start, ok):
    prev = {start: None}; q = deque([start])
    while q:
        a = q.popleft()
        for dx, dy in NB:
            b = (a[0] + dx, a[1] + dy)
            if b in CELLS and b not in prev and ok(a, b): prev[b] = a; q.append(b)
    return prev
CELLS = max(({*flood(cell, lambda a, b: True)} for cell in list(CELLS)), key=len)
START = min(CELLS, key=lambda p: (p[1], p[0]))
bx, by = grid_xy(57.71, -20.42)     # Beau Vallon, by Mahébourg
END = min((p for p in CELLS if (p[0] + 1, p[1]) not in CELLS), key=lambda p: math.hypot(p[0] + 1 - bx, p[1] + .5 - by))
def carve(seed):
    r = random.Random(seed); open_ = set(); seen = {START}; st = [START]
    while st:
        a = st[-1]; n = [(a[0] + dx, a[1] + dy) for dx, dy in NB]; n = [b for b in n if b in CELLS and b not in seen]
        if not n: st.pop(); continue
        b = r.choice(n); seen.add(b); open_.add(frozenset((a, b))); st.append(b)
    prev = flood(START, lambda a, b: frozenset((a, b)) in open_); path = [END]
    while prev[path[-1]]: path.append(prev[path[-1]])
    return open_, path[::-1]
OPEN, PATH = min((carve(s) for s in range(300)), key=lambda m: abs(len(m[1]) - 78))
def maze(x0, y0, s, solved=False):
    d = ''
    for x, y in CELLS:
        for dx, dy, a, b in ((1, 0, (1, 0), (1, 1)), (0, 1, (0, 1), (1, 1)), (-1, 0, (0, 0), (0, 1)), (0, -1, (0, 0), (1, 0))):
            n = (x + dx, y + dy)
            if n in CELLS and (dx < 0 or dy < 0 or frozenset(((x, y), n)) in OPEN): continue
            if ((x, y) == START and dy == -1) or ((x, y) == END and dx == 1): continue
            d += f'M{x0+(x+a[0])*s:.2f} {y0+(y+a[1])*s:.2f}L{x0+(x+b[0])*s:.2f} {y0+(y+b[1])*s:.2f}'
    out = f'<path d="{d}" fill="none" stroke="{INK}" stroke-width=".75" stroke-linecap="round"/>'
    if solved: out += '<path d="M' + ' L'.join(f'{x0+(x+.5)*s:.2f} {y0+(y+.5)*s:.2f}' for x, y in PATH) + '" fill="none" stroke="#dc5145" stroke-width="1.3" stroke-linejoin="round"/>'
    return out

# ---------------------------------------------------------------- beach scene, with seven changes in the second one
DIFFS = [((157, 22), 'le soleil a des lunettes'), ((30, 15), 'un nuage a disparu'), ((139, 67), 'la voile a changé de couleur'), ((25, 53), 'une noix de coco est tombée'), ((58, 125), 'le crabe est parti'), ((150, 128), "l'étoile est devenue un coquillage"), ((101, 18), 'un oiseau en moins')]
def scene(uid, w, h, second=False, wide=0):
    """Drawn in a 184 x 144 box (wider when `wide` is set)."""
    W = 184 + wide; o = []
    o.append(f'<rect width="{W}" height="144" fill="var(--sky,#fff)"/>')
    o.append(at('sunglasses' if second else 'sun', 157 + wide, 22, 36))
    if not second: o.append(at('cloud', 50 if wide else 30, 17 if wide else 15, 30))
    if wide: o.append(at('cloud', 262, 34, 26))
    for x, y in ((73, 11), (85, 18), (95, 9)):
        if not (second and x == 85): o.append(at('bird', x + (108 if wide else 18), y, 9))
    mw = 250 if wide else 205
    o.append(use('mountain', 40 if wide else 10, 82 - h_of('mountain', mw), mw))
    o.append(f'<path d="M0 82H{W}V122H0Z" fill="var(--sea,#fff)" stroke="{INK}" stroke-width="1.2"/>')
    for x, y in [(44, 92), (126, 104), (168, 92)] + ([(140, 94), (236, 92), (222, 104), (322, 92)] if wide else [(144, 98)]):
        o.append(f'<path d="M{x} {y}q3 -3 6 0t6 0" fill="none" stroke="{INK}" stroke-width="1" stroke-linecap="round"/>')
    o.append(use('boatb' if second else 'boat', 188 if wide else 112, 53, 42))
    if wide: o.append(use('boat', 127, 68, 22)); o.append(use('dolphin', 184, 92, 26))
    o.append(f'<path d="M-2 146V112C30 104 60 118 96 114S{W-40} 104 {W+2} 112V146Z" fill="var(--sand,#fff)" stroke="{INK}" stroke-width="1.2"/>')
    o.append(use('palm2' if second else 'palm3', -16, 33, 68))
    o.append(use('dodochef', 70, 72, 52))
    if not second: o.append(at('crab', 58, 125, 20))
    o.append(at('shell' if second else 'star', 150, 128, 15))
    o.append(at('ball', 134, 118, 14))
    if wide: o += [use('hut', W - 78, 70, 62), at('bucket', 178, 126, 16), at('shell', 206, 132, 12), use('palm3', 238, 72, 38), at('star', 226, 124, 13)]
    return f'<defs><clipPath id="{uid}"><rect width="{W}" height="144" rx="7"/></clipPath></defs><svg x="0" y="0" width="{w}" height="{h}" viewBox="0 0 {W} 144"><g clip-path="url(#{uid})">{"".join(o)}</g><rect x=".6" y=".6" width="{W-1.2}" height="142.8" rx="6.4" fill="none" stroke="{INK}" stroke-width="1.2"/></svg>'

# ---------------------------------------------------------------- connect the dots: a giant tortoise
DOTS = [(46,71),(47,60),(51,50),(57,41),(65,33),(74,27),(84,24),(94,24),(104,26),(113,31),(121,38),(127,47),(131,57),(133,67),(142,69),(147,76),(138,79),(133,87),(133,95),(131,103),(122,104),(113,103),(112,94),(108,86),(98,87),(88,88),(78,87),(74,95),(73,103),(64,104),(55,103),(55,94),(55,85),(49,80),(42,75),(36,68),(30,60),(22,60),(14,58),(10,51),(11,42),(17,36),(25,34),(32,38),(37,46),(42,55)]
def dots(x0, y0, k, solved=False):
    cl = f'fill="none" stroke="{INK}" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"'
    o = f'<g transform="translate({x0} {y0}) scale({k})">'
    o += f'<path {cl} d="M52 71C74 78 106 78 128 70M64 64L72 44L88 38L104 43L113 60L104 67H76L64 64M72 44L64 38M88 38V29M104 43L112 36M113 60L125 57M64 64L53 62M76 67L74 74M104 67L106 74"/>'
    o += f'<path {cl} d="M12 52C16 54 20 54 23 51M36 60C40 60 44 64 45 68M60 100V103M67 100V103M118 100V103M126 100V103M30 45C31 48 33 51 36 53"/><circle cx="20" cy="44" r="3" fill="#fff" stroke="{INK}" stroke-width="1.1"/><circle cx="19.6" cy="44" r="1.6" fill="{INK}"/><circle cx="29" cy="54" r="1.8" fill="none" stroke="none"/>'
    if solved: o += f'<path d="M' + ' L'.join(f'{x} {y}' for x, y in DOTS) + 'Z" fill="none" stroke="#dc5145" stroke-width="1"/>'
    n = len(DOTS)
    for i, (x, y) in enumerate(DOTS):
        (ax, ay), (bx_, by_) = DOTS[i - 1], DOTS[(i + 1) % n]; tx, ty = bx_ - ax, by_ - ay; L = math.hypot(tx, ty)
        nx, ny = ty / L, -tx / L
        o += f'<circle cx="{x}" cy="{y}" r=".85" fill="{INK}"/>' + T(round(x + nx * 3.7, 2), round(y + ny * 3.7 + 1.1, 2), i + 1, 3.1, 'b')
    return o + '</g>'

# ---------------------------------------------------------------- how many?
COUNT = dict(fish=7, zebra=6, parrot=5, star=8, shell=6, crab=4)
SIZE = dict(fish=12, zebra=12, parrot=12, star=8.5, shell=8.5, crab=11.5)
def lagoon(W, H):
    for seed in range(2000):
        r = random.Random(seed); put = []
        def place(name, w, ylo=0, yhi=1):
            h = h_of(name, w)
            for _ in range(500):
                x, y = r.uniform(3, W - w - 3), r.uniform(max(3, ylo * H), min(H - h - 3, yhi * H))
                if all(x + w + 1.4 < a or a + aw + 1.4 < x or y + h + 1.4 < b or b + ah + 1.4 < y for _, a, b, aw, ah in put): put.append((name, x, y, w, h)); return True
            return False
        big = [('dolphin', 36, 0, .5), ('turtle', 27, .1, .8), ('ray', 25, .1, .7), ('octopus', 21, .4, 1), ('coral', 15, .78, 1), ('weed', 11, .74, 1), ('coral', 13, .78, 1), ('weed', 10, .74, 1), ('urchin', 8, .8, 1), ('urchin', 7, .8, 1)]
        small = [n for n, k in COUNT.items() for _ in range(k)]; r.shuffle(small)
        if all(place(*b) for b in big) and all(place(n, SIZE[n]) for n in small): return put
    raise SystemExit('lagoon does not fit')
LAGOON = lagoon(142, 98)
def draw_lagoon(x0, y0):
    r = random.Random(4); o = f'<rect x="{x0}" y="{y0}" width="142" height="98" rx="5" fill="#e3f4f5"/>'
    for n, x, y, w, h in LAGOON: o += use(n, x0 + x, y0 + y, w, flip=n not in ('coral', 'weed', 'star', 'shell', 'crab') and r.random() < .5)
    return o

# ---------------------------------------------------------------- picture crossword
WORDS = dict(MANGUE='mangue', ANANAS='ananas', LETCHI='letchi', BANANE='banane', TORTUE='turtle', BATEAU='boat', CRABE='crab', DODO='dodo')
MYSTERY = 'MAURICE'
def crossword():
    best = None
    for seed in range(6000):
        r = random.Random(seed); ws = list(WORDS); r.shuffle(ws); ws.sort(key=len, reverse=True) if seed % 2 else None
        g, pics, out = {}, {}, []
        def ok(w, x, y, dx, dy):
            pc = (x - dx, y - dy)
            if pc in g or pc in pics or (x + dx*len(w), y + dy*len(w)) in g: return -1
            hit = 0
            for i, ch in enumerate(w):
                p = (x + dx*i, y + dy*i)
                if p in pics: return -1
                if p in g:
                    if g[p] != ch: return -1
                    hit += 1
                elif (p[0] + dy, p[1] + dx) in g or (p[0] - dy, p[1] - dx) in g: return -1
            return hit
        def put(w, x, y, dx, dy):
            for i, ch in enumerate(w): g[(x + dx*i, y + dy*i)] = ch
            pics[(x - dx, y - dy)] = w; out.append((w, x, y, dx, dy))
        put(ws[0], 0, 0, 1, 0)
        for w in ws[1:]:
            c = [(ok(w, px - dx*i, py - dy*i, dx, dy), r.random(), px - dx*i, py - dy*i, dx, dy) for (px, py), ch in list(g.items()) for i, q in enumerate(w) if q == ch for dx, dy in ((1, 0), (0, 1))]
            c = [z for z in c if z[0] > 0]
            if not c: break
            put(w, *max(c)[2:])
        if len(out) < len(ws): continue
        a = list(g) + list(pics); X, Y = [p[0] for p in a], [p[1] for p in a]; W, H = max(X) - min(X) + 1, max(Y) - min(Y) + 1
        if W > 16 or H > 11: continue
        score = len(g) + W * .3 + H
        if best is None or score < best[0]: best = (score, {(x - min(X), y - min(Y)): v for (x, y), v in g.items()}, {(x - min(X), y - min(Y)): v for (x, y), v in pics.items()}, [(w, x - min(X), y - min(Y), dx, dy) for w, x, y, dx, dy in out], W, H)
    return best[1:]
GRID, PICS, PLACED, GW, GH = crossword()
def mystery():
    r = random.Random(3); used = {}; cells = list(GRID.items())
    for i, ch in enumerate(MYSTERY):
        c = [p for p, v in cells if v == ch and p not in used]; used[r.choice(c)] = i + 1
    return used
SECRET = mystery()
rr = random.Random(8); HINTS = set()
for w, x, y, dx, dy in PLACED:
    free = [(x + dx*i, y + dy*i) for i in range(1, len(w)) if (x + dx*i, y + dy*i) not in SECRET]
    if free and len(HINTS) < 4 and not any((x + dx*i, y + dy*i) in HINTS for i in range(len(w))): HINTS.add(rr.choice(free))
def draw_cross(x0, y0, s, solved=False):
    o = ''
    for (x, y), ch in GRID.items():
        X, Y = x0 + x*s, y0 + y*s; sec = SECRET.get((x, y))
        o += f'<rect x="{X:.2f}" y="{Y:.2f}" width="{s}" height="{s}" fill="{"#fdf0cf" if sec else "#fff"}" stroke="{INK}" stroke-width=".5"/>'
        if sec: o += T(round(X + s - 1.7, 2), round(Y + 3.2, 2), sec, 3, 'b', fill='#a06a12')
        if solved or (x, y) in HINTS: o += T(round(X + s/2, 2), round(Y + s*.77, 2), ch, s*.68, 'h', fill=INK)
    for (x, y), w in PICS.items(): o += fit(WORDS[w], x0 + (x + .5)*s, y0 + (y + .5)*s, s*1.02)
    return o

# ---------------------------------------------------------------- pages
def page1():
    o = [logo(92, 8, 26, G)]
    o.append(T(105, 49, 'LE CAHIER DE JEUX', 10.5, 'h', fill=G) + T(105, 57, 'des p’tits gourmands', 7, 's', fill=GOLD))
    for i, ch in enumerate('DODO !'.replace(' ', '')):
        x, y = 74 + i * 15.5, 70 + (0, 3, -1, 2.5, -1)[i]; col = ('#3fa7a5', '#ee8a3a', '#dc5145', '#6cab5f', '#f0b92f')[i]
        o.append(f'<g transform="rotate({(-7, 6, -4, 8, -6)[i]} {x} {y})"><circle cx="{x}" cy="{y}" r="7.8" fill="{col}" stroke="{INK}" stroke-width=".9"/>' + T(x, y + 4, ch, 11.5, 'h', fill='#fff') + '</g>')
    o.append('<g class="col">' + use('dodochef', 152, 22, 47) + at('hibiscus', 20, 20, 19) + at('hibiscus', 33, 32, 11, rot=25) + '</g>')
    o.append(f'<g transform="rotate(-8 30 65)"><circle cx="30" cy="65" r="17" fill="{G}"/><circle cx="30" cy="65" r="15.4" fill="none" stroke="#f3e2b8" stroke-width=".5" stroke-dasharray="1.6 1.4"/>' + T(30, 60.5, 'MENU', 5.6, 'h', fill='#fff') + T(30, 65.6, 'enfant', 4.6, 's', fill='#f3e2b8') + T(30, 73, PRICE, 7.2, 'h', fill='#fff') + '</g>')
    o.append(T(48, 91, 'Je m’appelle', 4.6, 'b', 'start') + f'<path d="M76 91.6H128M145 91.6H157" stroke="{INK}" stroke-width=".4" stroke-dasharray=".4 1.3" stroke-linecap="round"/>' + T(132, 91, 'j’ai', 4.6, 'b', 'start') + T(159, 91, 'ans', 4.6, 'b', 'start'))
    o.append(wave(10, 200, 99))
    # menu
    m = 35; o.append(T(m, 113, 'AU MENU', 7, 'h', fill=G)); y = 121
    def para(txt, y, cls='r', size=3.5, fill='#42544a', step=4.4):
        line, out = '', []
        for word in txt.split():
            if len(line + ' ' + word) > 30: out.append(line); line = word
            else: line = (line + ' ' + word).strip()
        for t in out + [line]: o.append(T(m, y, t.replace('_', ' '), size, cls, fill=fill)); y += step
        return y
    def dish(fr, text, en, text_en, y):
        o.append(T(m, y, fr, 4.9, 'b'))
        y = para(text, y + 4.9) + .5
        o.append(T(m, y, en, 3.4, 'i', fill='#5d6f64', extra='style="font-weight:700"'))
        return para(text_en, y + 4, 'i', 3.1, '#5d6f64', 4)
    for i, d in enumerate(MENU):
        if i: o.append(T(m, y + 1.4, 'ou / or', 3.8, 's', fill=GOLD)); y += 8.2
        y = dish(*d, y)
    o.append(wave(25, 45, y + 2)); y = dish(*SWEET, y + 11.5)
    o.append(at('glace', m, y + 14.5, 18) + at('coral', 20, 276, 15) + at('star', 38, 281, 9) + at('shell', 52, 277, 11))
    # maze
    s = 6.15; x0, y0 = 72, 134
    o.append(T(134, 112, 'LE LABYRINTHE DE L’ÎLE', 7.2, 'h', fill=G) + T(134, 118, 'Aide Dodo à traverser l’île Maurice jusqu’au B42, à Beau Vallon !', 3.9) + T(134, 122.4, 'Help Dodo cross Mauritius to B42 in Beau Vallon!', 3.1, 'i', fill='#5d6f64'))
    o.append(maze(x0, y0, s))
    sx, sy = x0 + (START[0] + .5)*s, y0 + START[1]*s
    ex, ey = x0 + (END[0] + 1)*s, y0 + (END[1] + .5)*s
    o.append('<g class="col">' + use('dodo', sx + 10.8, sy - 8.2, 11, flip=True) + use('hut', ex + 5.5, ey - 6, 19) + '</g>')
    arrow = lambda x, y, d: f'<path d="{d}" transform="translate({x} {y})" fill="none" stroke="#dc5145" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>'
    o.append(arrow(sx, sy - 6.5, 'M0 0V5M-1.8 3.2L0 5L1.8 3.2') + arrow(ex + .6, ey, 'M0 0H4M2.4 -1.7L4 0L2.4 1.7'))
    for n, lon, lat, dx, an in (('Grand Baie', 57.565, -20.01, -3, 'end'), ('Port-Louis', 57.47, -20.16, -4, 'end'), ('Le Morne', 57.315, -20.475, -3, 'start')):
        gx, gy = grid_xy(lon, lat); o.append(T(round(x0 + gx*s + dx, 1), round(y0 + gy*s + (9.5 if n == 'Le Morne' else 0), 1), n, 3.3, 'i', an, fill='#5d6f64'))
    # South-east coast: Beau Vallon under the restaurant, Blue Bay just below it by the sea.
    o.append(T(round(ex + 15, 1), round(ey + 13.2, 1), 'Beau Vallon', 3.3, 'i', fill='#5d6f64') + T(round(ex - 2.5, 1), round(ey + 18.6, 1), 'Blue Bay', 3.3, 'i', 'start', fill='#5d6f64'))
    o.append(use('dolphin', 78, 150, 21) + use('boat', 182, 146, 16) + use('turtle', 183, 271, 17, flip=True) + at('fish', 80, 182, 10))
    return o

def page2():
    o = [title(18, 'LES 7 DIFFÉRENCES', 'Trouve les 7 différences entre ces deux images et entoure-les.', 'Find and circle the 7 differences between these two pictures.')]
    for i in (0, 1): o.append(f'<g class="col" transform="translate({10 + i*97} 34)">{scene(f"sc{i}", 93, 72.8, bool(i))}</g>')
    o.append(T(105, 115, 'Coche une étoile à chaque différence trouvée', 3.5, 's', fill='#42544a') + ''.join(at('star', 66 + i*13, 123, 10) for i in range(7)))
    o.append(title(144, 'QUI EST-CE ?', f'Relie les points de 1 à {len(DOTS)}, puis colorie le dessin.', f'Join the dots from 1 to {len(DOTS)}, then colour the picture.'))
    o.append(dots(17, 146, 1.13) + use('palm3', 172, 172, 27) + at('hibiscus', 24, 270, 20) + at('hibiscus', 41, 280, 12, rot=30) + at('ananas', 186, 266, 21))
    o.append(T(76, 283, 'C’est une', 5, 'b', 'start') + f'<path d="M101 283.6H160" stroke="{INK}" stroke-width=".4" stroke-dasharray=".4 1.3" stroke-linecap="round"/>')
    return o

FOOD = [[('ananas', 'ananas'), ('mangue', 'mangue'), ('letchi', 'letchis'), ('coco', 'coco'), ('papaye', 'papaye')], [('samoussa', 'samoussa'), ('mines', 'mines frits'), ('poisson', 'poisson grillé'), ('piments', 'gâteaux piments')], [('dholl', 'dholl puri'), ('banane', 'banane'), ('alouda', 'alouda'), ('napolitaine', 'napolitaine'), ('glace', 'glace')]]
def page3():
    o = [title(18, 'COMBIEN SONT-ILS ?', 'Compte les animaux du lagon et écris le bon chiffre.', 'Count the animals in the lagoon and write the number.')]
    o.append('<g class="col">' + draw_lagoon(10, 34) + ''.join(fit(n, 166, 42.5 + i*16.3, 13) for i, n in enumerate(COUNT)) + '</g>')
    for i, n in enumerate(COUNT): y = 42.5 + i*16.3; o.append(T(179, y + 1.8, '=', 6, 'h') + f'<rect x="185" y="{y-6.5}" width="13" height="13" rx="2" fill="#fff" stroke="{INK}" stroke-width=".6"/>')
    o.append(title(150, 'MIAM !', 'Colorie les délices de l’île et entoure ceux que tu aimes.', 'Colour the treats of the island and circle the ones you like.'))
    for r, row in enumerate(FOOD):
        for i, (n, lab) in enumerate(row):
            x = 105 + (i - (len(row) - 1)/2) * (39 if len(row) == 5 else 45); y = 181 + r*41
            o.append(fit(n, x, y, 29 if S[n][0] >= S[n][1] else 30) + T(round(x, 1), y + 19.5, lab, 3.5, 's', fill='#42544a'))
    return o

def page4():
    s = min(12.6, 186/GW); w = GW*s; x0 = 105 - w/2
    o = [title(18, 'LE MOT MYSTÈRE', 'Écris le nom de chaque dessin, puis reporte les lettres numérotées en bas.', 'Write the French name of each picture, then copy the numbered letters below.')]
    y0 = 35; o.append(f'<g class="col">{draw_cross(x0, y0, s)}</g>'); y = y0 + GH*s + 7
    x = 105 - 7*12/2 + 14
    o.append(T(x - 5, y + 5.5, 'MOT', 4.8, 'h', 'end', fill=G) + T(x - 5, y + 10.4, 'MYSTÈRE', 4.8, 'h', 'end', fill=G))
    for i in range(7): o.append(f'<rect x="{x+i*12}" y="{y}" width="12" height="12" fill="#fdf0cf" stroke="{INK}" stroke-width=".6"/>' + T(x + i*12 + 10, y + 3.6, i + 1, 3, 'b', fill='#a06a12'))
    o.append(T(105, y + 19.5, ' – '.join(sorted(WORDS)), 3.9, 'b', fill=G))
    t = y + 33; o.append(title(t, 'À TES CRAYONS !', 'Colorie la Montagne du Lion et la plage de Dodo.', 'Colour Lion Mountain and Dodo’s beach.'))
    H = 281 - (t + 14); W = H / 144 * (184 + 156)
    if W > 190: W = 190; H = W * 144 / 340
    o.append(f'<g transform="translate({105 - W/2} {t + 14})">{scene("scw", W, H, wide=156)}</g>')
    o.append(T(105, 289, 'b42mauritius.com  •  Royal Road, Beau Vallon', 3.4, 'b', fill=G)); assert t + 14 + H < 284, (t, H)
    return o

def answers():
    o = [T(105, 18, 'SOLUTIONS', 9, 'h', fill=G) + T(105, 24, 'À garder par l’équipe / For the staff', 3.6, 'i')]
    o.append(T(55, 36, 'Le labyrinthe', 5, 'b') + maze(12, 40, 4.1, True))
    o.append(T(155, 36, 'Les 7 différences', 5, 'b') + f'<g transform="translate(112 40)"><g class="col">{scene("sol", 88, 68.9, True)}</g>' + ''.join(f'<circle cx="{x*88/184}" cy="{y*88/184}" r="6" fill="none" stroke="#dc5145" stroke-width="1"/>' + T(round(x*88/184 + 7.5, 1), round(y*88/184 - 3.5, 1), i + 1, 4.5, 'h', fill='#dc5145') for i, ((x, y), _) in enumerate(DIFFS)) + '</g>')
    for i, (_, t) in enumerate(DIFFS): o.append(T(114, 116 + i*4.8, f'{i+1}. {t}', 3.5, 'r', 'start'))
    o.append(T(55, 156, 'Qui est-ce ? Une tortue', 5, 'b') + dots(14, 152, .58, True))
    o.append(T(155, 156, 'Combien sont-ils ?', 5, 'b') + '<g class="col">' + ''.join(fit(n, 122 + (i % 3)*30, 168 + i//3*16, 11) + T(131 + (i % 3)*30, 170.5 + i//3*16, f'= {k}', 6, 'h', 'start') for i, (n, k) in enumerate(COUNT.items())) + '</g>')
    s = min(6, 170/GW, 68/GH); o.append(T(105, 225, f'Le mot mystère : {MYSTERY}', 5, 'b') + f'<g class="col">{draw_cross(105 - GW*s/2, 229, s, True)}</g>')
    return o

# ---------------------------------------------------------------- checks
def check():
    assert {*flood(START, lambda a, b: frozenset((a, b)) in OPEN)} == CELLS and len(OPEN) == len(CELLS) - 1, 'maze must have exactly one route'
    assert all(frozenset(p) in OPEN for p in zip(PATH, PATH[1:])) and PATH[0] == START and PATH[-1] == END
    got = Counter(n for n, *_ in LAGOON); assert all(got[k] == v for k, v in COUNT.items())
    # every run of two letters or more in the grid is one of the words
    runs = []
    for dx, dy in ((1, 0), (0, 1)):
        for (x, y) in GRID:
            if (x - dx, y - dy) in GRID: continue
            w = ''
            while (x, y) in GRID: w += GRID[(x, y)]; x += dx; y += dy
            if len(w) > 1: runs.append(w)
    assert sorted(runs) == sorted(WORDS), runs
    assert ''.join(GRID[p] for p, _ in sorted(SECRET.items(), key=lambda z: z[1])) == MYSTERY and not HINTS & {*SECRET}
    assert len(DIFFS) == 7
    print(f'maze: {len(CELLS)} cells, route {len(PATH)} | lagoon {dict((k, got[k]) for k in COUNT)} | crossword {GW}x{GH}, mystery {MYSTERY} | dots {len(DOTS)}')

STYLE = CSS + '''@page{margin:0;size:PAGE}*{box-sizing:border-box}body{margin:0;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{display:flex;break-after:page;overflow:hidden}.sheet:last-child{break-after:auto}.sheet>svg{width:210mm;height:296.9mm;display:block;flex:none}
.h{font-family:"Baloo 2";font-weight:800}.b{font-family:"Baloo 2";font-weight:600}.s{font-family:"Baloo 2";font-weight:500}.r{font-family:Figtree;font-weight:500}.i{font-family:Figtree;font-style:italic;font-weight:500}'''
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;600;800&family=Figtree:ital,wght@0,500;1,500;1,700&display=block">'
def svg(parts, tag=''):
    return f'<svg viewBox="0 0 210 297">{"".join(parts)}</svg>'.replace('id="sc', f'id="{tag}sc').replace('url(#sc', f'url(#{tag}sc')
def html(sheets, size):
    return f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>B42, le cahier de jeux</title>{FONTS}<style>{STYLE.replace("PAGE", size)}</style>{DEFS}' + ''.join(f'<div class="sheet">{"".join(s)}</div>' for s in sheets)

if __name__ == '__main__':
    check()
    p = [svg(f()) for f in (page1, page2, page3, page4)]
    jobs = {'B42-cahier-de-jeux-A4': html([[x] for x in p], 'A4'), 'B42-solutions': html([[svg(answers())]], 'A4')}
    tmp = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp())
    def export(name):
        pdf = HERE / f'{name}.pdf'; new = tmp / f'{name}.pdf'
        for _ in range(3):      # Chrome sometimes hangs: stop it and try again
            new.unlink(missing_ok=True)
            p = subprocess.Popen(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--disable-gpu', f'--user-data-dir={tempfile.mkdtemp()}', '--virtual-time-budget=8000', '--no-pdf-header-footer', f'--print-to-pdf={new}', (tmp / f'{name}.html').as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try: p.wait(12)
            except subprocess.TimeoutExpired: p.kill(); p.wait()
            if new.exists() and new.read_bytes().rstrip().endswith(b'%%EOF'): pdf.write_bytes(new.read_bytes()); return
        raise SystemExit(f'{name}: Chrome could not make the PDF')
    for name, doc in jobs.items(): (tmp / f'{name}.html').write_text(doc)
    with ThreadPoolExecutor(1) as pool: list(pool.map(export, jobs))
    # The A3 is made from the finished A4 pages.
    subprocess.run(['swift', str(HERE / 'a3.swift'), str(HERE / 'B42-cahier-de-jeux-A4.pdf'), str(HERE / 'B42-cahier-de-jeux-A3-a-plier.pdf')], check=True)
