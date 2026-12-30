"""Original drawings for the kids' sheet. Every colour is a CSS variable that falls back to white, so the same
drawing is a coloured picture inside class="col" and a colouring picture elsewhere."""
import math, re, pathlib

K = 'stroke="#22322a" stroke-linecap="round" stroke-linejoin="round"'
PALETTE = dict(dodo='#8fb0bd', belly='#dbe8ea', beak='#f4b942', teal='#3fa7a5', blue='#4b8fc4', sky='#d3edf3', sea='#72c8cd', deep='#48adb8',
    green='#6cab5f', dgreen='#3f7d4c', sand='#f5e1b0', yellow='#f8cb4c', orange='#ee8a3a', red='#dc5145', pink='#f4a9b4', brown='#a8743f',
    dbrown='#6f4728', grey='#9caab1', lgrey='#dde4e7', cream='#fff3d6', purple='#9a78bb', dark='#33453b', lime='#c5dc7a', b42='#3e5645')
CSS = '.col{' + ''.join(f'--{k}:{v};' for k, v in PALETTE.items()) + '}'
c = lambda n: f'var(--{n},#fff)'

def P(d, fill=None, w=None, extra=''):
    width = f'stroke-width="{w}"' if w else ''
    return f'<path d="{d}" fill="{c(fill) if fill else "none"}" {width} {extra}/>'
def C(x, y, r, fill=None, extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c(fill) if fill else "none"}" {extra}/>'
def E(x, y, rx, ry, fill=None, rot=0, extra=''):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c(fill) if fill else "none"}" transform="rotate({rot} {x} {y})" {extra}/>'
INK = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#22322a" stroke="none"/>'
def eye(x, y, r=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' + INK(x + r * .15, y, r * .58) + f'<circle cx="{x + r*.35}" cy="{y - r*.25}" r="{r*.2}" fill="#fff" stroke="none"/>'
def tube(d, fill, w, k):
    """A thick line with an outline: tentacles, coral, straws."""
    return f'<path d="{d}" fill="none" stroke-width="{w}"/><path d="{d}" fill="none" stroke="{c(fill)}" style="stroke:{c(fill)}" stroke-width="{w - 2*k}"/>'

S = {}
def sym(name, w, h, body, sw=2.4):
    S[name] = (w, h, f'<symbol id="{name}" viewBox="0 0 {w} {h}" overflow="visible"><g {K} fill="none" stroke-width="{sw}">{body}</g></symbol>')

LOGO = re.search(r"LOGO_PATH =\s*'([^']+)'", (pathlib.Path(__file__).parents[2] / 'src/components/Logo.tsx').read_text())[1]
S['b42'] = (2370, 2640, f'<symbol id="b42" viewBox="150 90 2370 2640"><path fill="currentColor" fill-rule="evenodd" d="{LOGO}"/></symbol>')
def logo(x, y, w, color='#22322a'):
    return f'<use href="#b42" x="{x}" y="{y}" width="{w}" height="{w*1.114}" style="color:{color}" stroke="none"/>'

# --- the dodo
def dodo(hat):
    b = P('M66 196 C40 196 20 180 22 160 C24 146 42 146 42 160 C36 150 34 134 48 128 C62 124 68 140 60 150 C62 134 74 124 86 134 C98 146 90 178 78 196Z', 'cream')
    b += P('M44 161 C46 172 54 180 64 184 M60 150 C62 162 68 172 76 178')
    for x in (128, 172):
        b += P(f'M{x-7} 306 L{x-7} 334 C{x-20} 338 {x-26} 346 {x-24} 350 L{x-8} 346 L{x-4} 354 L{x+4} 346 L{x+22} 352 C{x+24} 344 {x+16} 336 {x+7} 334 L{x+7} 306Z', 'beak')
    b += P('M130 150 C136 128 126 108 128 82 C130 46 156 28 184 32 C208 36 220 52 220 74 C220 98 206 108 200 120 C194 134 206 146 220 160 C246 186 258 220 250 256 C240 298 198 322 152 320 C98 318 56 288 54 238 C52 196 88 172 130 150Z', 'dodo')
    b += P('M200 158 C230 180 246 218 238 250 C228 286 194 304 164 300 C190 290 210 262 212 226 C213 198 206 176 200 158Z', 'belly', extra='stroke="none"')
    b += P('M212 158 C243 185 258 220 250 256 C240 298 198 322 152 320')
    b += P('M98 214 C116 186 164 184 188 206 C190 218 180 222 172 222 C178 232 166 240 156 236 C158 246 144 252 132 246 C112 244 96 234 98 214Z', 'grey')
    b += P('M122 216 C136 208 154 208 168 214 M124 230 C134 226 146 226 154 230')
    b += P('M208 98 C226 106 250 106 264 112 C258 126 226 126 206 112Z', 'orange')
    b += P('M200 52 C232 42 268 56 284 84 C294 104 290 122 278 130 C276 114 264 106 246 104 C228 102 212 102 202 98 C192 84 192 66 200 52Z', 'beak')
    b += P('M262 64 C258 78 260 92 270 106') + P('M222 76 L234 80')
    b += eye(180, 70, 12) + P('M168 53 C174 47 184 47 190 51')
    b += E(172, 98, 9, 5, 'pink', extra='stroke="none"')
    if hat:
        b += P('M140 36 C120 32 116 8 138 4 C146 -12 176 -14 184 -2 C206 -8 220 14 204 28 L200 48 C182 38 160 38 142 50Z', 'cream')
        b += P('M141 40 C160 28 184 28 202 38 M160 6 L163 22 M184 6 L181 22')
    return b
sym('dodo', 300, 360, dodo(False), 4)
sym('dodochef', 300, 360, dodo(True), 4)

# --- lagoon
def fish(body, extra=''):
    return P('M34 16 C42 -4 62 -4 70 22Z', body) + P('M8 30 C22 4 56 4 76 26 L96 8 C91 22 91 38 96 52 L76 34 C56 56 22 56 8 30Z', body) + extra + P('M34 14 C42 24 42 36 34 46') + P('M48 32 C54 28 62 30 62 36 C56 40 50 38 48 32Z', body) + eye(23, 25, 4.6) + P('M10 33 L17 34')
sym('fish', 100, 58, fish('orange'))
sym('zebra', 100, 58, fish('cream', P('M44 11 L52 11 L54 49 L46 50Z M62 15 L69 20 L69 40 L62 45Z', None, extra='style="fill:var(--dark,#22322a)"')))
sym('parrot', 100, 58, fish('teal', P('M52 20 C56 16 60 16 64 20 M66 28 C68 25 71 25 73 28 M52 44 C56 40 60 40 64 44')))
sym('star', 80, 80, P('M40 6 L50 29 L75 31 L56 47 L62 72 L40 59 L18 72 L24 47 L5 31 L30 29Z', 'red') + ''.join(C(x, y, 1.6) for x, y in ((40, 22), (40, 40), (58, 36), (22, 36), (51, 58), (29, 58))))
sym('shell', 80, 74, P('M30 62 L22 70 L58 70 L50 62Z', 'pink') + P('M40 66 C20 60 4 44 6 28 C10 18 18 20 20 14 C26 6 34 10 40 5 C46 10 54 6 60 14 C62 20 70 18 74 28 C76 44 60 60 40 66Z', 'pink') + P('M40 64 L40 14 M37 63 L22 20 M43 63 L58 20 M33 61 L10 34 M47 61 L70 34'))
claw = lambda s: P(f'M{50+s*22} 40 C{50+s*36} 38 {50+s*42} 30 {50+s*38} 22', None, 5) + P(f'M{50+s*36} 24 C{50+s*24} 18 {50+s*26} 4 {50+s*38} 2 L{50+s*37} 13 L{50+s*46} 6 C{50+s*52} 16 {50+s*46} 26 {50+s*36} 24Z', 'red')
sym('crab', 100, 78, ''.join(P(f'M{50+s*24} {54+i*5} C{50+s*36} {52+i*7} {50+s*40} {58+i*7} {50+s*(42-i*5)} {66+i*5}') for s in (-1, 1) for i in range(3)) + claw(-1) + claw(1) + P('M42 38 L40 26 M58 38 L60 26') + E(50, 50, 29, 19, 'red') + eye(40, 23, 5.5) + eye(60, 23, 5.5) + P('M40 55 C46 61 54 61 60 55'))
sym('urchin', 60, 60, ''.join(P(f'M30 30 L{30+28*math.cos(a):.1f} {30+28*math.sin(a):.1f}') for a in [i*math.pi/9 for i in range(18)]) + INK(30, 30, 14))
sym('dolphin', 124, 80, P('M4 42 C8 37 15 37 20 33 C30 18 46 13 58 14 L70 2 C73 8 74 14 75 18 C92 26 102 40 106 54 C113 53 119 58 121 67 C113 64 106 64 101 62 C97 68 90 72 82 72 C85 64 90 58 96 55 C86 45 72 42 60 45 L54 60 C48 55 45 50 44 46 C34 48 24 48 17 46 C12 46 7 46 4 42Z', 'blue') + P('M20 45 C40 40 66 36 90 50') + eye(27, 34, 3.4) + P('M9 42 C14 42 18 41 21 39'))
sym('turtle', 120, 96, P('M34 38 C22 22 14 8 26 6 C42 6 52 20 56 30Z', 'green') + P('M80 36 C92 28 104 26 106 34 C104 42 94 46 86 48Z M36 64 C24 74 16 88 28 90 C40 88 48 78 52 68Z M82 62 C92 66 102 74 98 80 C90 82 80 76 76 68Z', 'green') + P('M32 58 C16 64 2 58 4 48 C6 38 22 36 34 44Z', 'green') + E(62, 50, 32, 23, 'dgreen') + P('M50 40 L64 34 L78 42 L77 57 L63 65 L50 58Z M50 40 L38 34 M64 34 L65 27 M78 42 L90 38 M77 57 L88 62 M63 65 L62 73 M50 58 L38 64') + eye(15, 47, 3.6))
sym('ray', 110, 100, P('M55 66 C58 78 66 88 60 99', None, 3) + P('M46 14 C49 20 61 20 64 14 C68 18 68 24 72 28 C84 34 98 40 107 50 C92 52 78 58 66 68 C60 72 50 72 44 68 C32 58 18 52 3 50 C12 40 26 34 38 28 C42 24 42 18 46 14Z', 'purple') + eye(46, 30, 3.4) + eye(64, 30, 3.4) + P('M50 38 C53 41 57 41 60 38') + C(34, 48, 2.4) + C(76, 48, 2.4) + C(55, 56, 2.4))
def octo():
    t = ''.join(tube(d, 'pink', 11, 2.4) for d in ('M34 52 C28 66 12 60 10 74 C10 82 18 84 20 78', 'M42 56 C40 74 26 76 28 90', 'M54 58 C52 72 60 78 54 92', 'M66 56 C68 74 82 74 80 90', 'M74 52 C80 66 96 60 98 74 C98 82 90 84 88 78'))
    return t + P('M28 54 C16 20 34 4 54 4 C74 4 92 20 80 54 C72 62 36 62 28 54Z', 'pink') + eye(44, 34, 6) + eye(64, 34, 6) + P('M48 47 C52 51 56 51 60 47')
sym('octopus', 108, 96, octo())
coral = 'M40 78 L40 44 M40 60 C26 56 20 44 22 28 M40 52 C54 48 60 38 58 22 M40 46 C38 34 42 22 38 10 M24 44 C14 42 10 34 10 26 M56 38 C66 36 70 30 70 22'
sym('coral', 80, 80, tube(coral, 'red', 9.5, 2.3))
sym('weed', 60, 90, tube('M20 88 C10 70 28 58 18 40 C12 28 20 18 16 6', 'green', 9, 2.2) + tube('M38 88 C48 72 32 60 42 46 C50 36 40 26 46 16', 'green', 9, 2.2))

# --- beach
leaf = lambda a, L=52: f'<g transform="rotate({a} 60 46)">' + P(f'M60 46 C{60+L*.3} {46-20} {60+L*.8} {46-18} {60+L} 50 L{60+L*.8} 46 L{60+L*.74} 54 L{60+L*.56} 45 L{60+L*.46} 53 L{60+L*.3} 45Z', 'green') + '</g>'
def palm(nuts=3):
    return P('M54 46 C58 80 54 118 40 158 L60 158 C68 120 70 82 66 46Z', 'brown') + ''.join(P(f'M{55-i*.8+(0 if i<3 else -i)} {66+i*18} C{59} {70+i*18} {63} {70+i*18} {67-i*.8} {66+i*18}') for i in range(5)) + ''.join(leaf(a) for a in (-150, -30, -100, -62, 172, 12)) + ''.join(C(x, y, 7, 'dbrown') for x, y in ((53, 53), (67, 54), (60, 61))[:nuts])
for n in (2, 3): sym(f'palm{n}', 120, 160, palm(n))
def boat(sail):
    return P('M60 4 L60 84', None, 4) + P('M54 14 L54 76 L14 76 C34 58 48 38 54 14Z', 'cream') + P('M66 12 C92 34 106 56 110 76 L66 76Z', sail) + logo(70, 44, 20) + P('M8 84 L118 84 C112 100 104 108 94 110 L32 110 C20 106 12 96 8 84Z', 'brown') + P('M14 94 L112 94')
sym('boat', 126, 114, boat('orange')); sym('boatb', 126, 114, boat('blue'))
sym('sun', 100, 100, ''.join(f'<g transform="rotate({i*30} 50 50)">' + P('M44 20 L50 4 L56 20Z', 'orange') + '</g>' for i in range(12)) + C(50, 50, 27, 'yellow') + INK(42, 47, 2.8) + INK(58, 47, 2.8) + P('M40 56 C45 63 55 63 60 56'))
sym('sunglasses', 100, 100, S['sun'][2].split('>', 2)[2].replace('</g></symbol>', '') + P('M34 43 L48 43 C48 53 36 54 34 43Z M52 43 L66 43 C64 54 52 53 52 43Z M48 44 L52 44', None, extra='style="fill:#22322a"'))
sym('cloud', 110, 56, P('M22 50 C4 50 4 30 20 29 C20 12 42 8 48 20 C56 4 82 8 82 26 C104 22 108 50 88 50Z', 'cream'))
sym('bird', 40, 16, P('M2 10 C8 0 16 2 20 12 C24 2 32 0 38 10'))
# Lion Mountain (Montagne du Lion), traced from a photo supplied by the restaurant (681 x 297 px, waterline at y = 280)
BACK = [(-90,280),(-72,244),(-40,206),(0,172),(22,159),(50,140),(80,122),(102,106),(111,90),(116,68),(125,49),(140,44),(162,47),(190,50),(215,54),(238,66),(258,84),(280,99),(310,105),(345,110),(385,120),(430,125),(470,121),(500,123),(535,130),(560,138),(574,148),(584,165),(602,179),(640,196),(681,215),(730,240),(775,264),(800,280)]
def smooth(px):
    q = [((x + 90) * .337, (y - 44) * .337) for x, y in px]
    d = f'M{q[0][0]:.1f} {q[0][1]:.1f}'
    for a, b, e, f in zip([q[0]] + q, q, q[1:], q[2:] + [q[-1]]):
        d += f'C{b[0]+(e[0]-a[0])/6:.1f} {b[1]+(e[1]-a[1])/6:.1f} {e[0]-(f[0]-b[0])/6:.1f} {e[1]-(f[1]-b[1])/6:.1f} {e[0]:.1f} {e[1]:.1f}'
    return d
sym('mountain', 300, 80, P(smooth(BACK) + 'Z', 'dgreen')
    + ''.join(P(smooth(l), None, 1.2) for l in ([(128,62),(136,78),(132,96)], [(150,58),(156,76),(150,92)], [(180,62),(186,80)], [(60,160),(40,186),(28,214)], [(112,130),(96,160),(76,186)],
        [(345,128),(372,150),(392,176)], [(430,140),(456,166),(470,196)], [(505,140),(528,168),(538,200)], [(560,156),(580,190),(604,216)], [(620,206),(646,232)],
        [(232,84),(254,110),(266,142)], [(176,122),(168,156),(150,188)], [(222,146),(220,178),(208,210)], [(290,128),(312,158),(324,192)], [(268,178),(274,206),(268,234)], [(366,196),(384,222),(392,246)])), 2.2)
sym('hut', 130, 110, P('M22 52 L22 106 L108 106 L108 52Z', 'cream') + P('M6 56 C24 40 44 18 65 6 C86 18 106 40 124 56 L112 62 L104 55 L94 62 L85 55 L75 62 L65 55 L55 62 L46 55 L36 62 L26 55 L16 62Z', 'brown') + P('M65 18 L65 40 M46 32 L40 46 M84 32 L90 46') + P('M76 74 L98 74 L98 106 L76 106Z', 'orange') + C(93, 91, 1.6) + P('M30 74 L64 74 L64 92 L30 92Z', 'sky') + P('M26 92 L68 92', None, 4) + logo(38, 73.5, 15))
sym('ball', 60, 60, C(30, 30, 26, 'cream') + P('M30 30 C22 22 20 12 24 5 A26 26 0 0 1 50 14 C42 14 34 20 30 30Z M30 30 C36 40 46 44 55 38 A26 26 0 0 1 34 56 C36 46 34 38 30 30Z M30 30 C20 32 10 40 10 47 A26 26 0 0 1 6 20 C14 28 22 32 30 30Z', 'red'))
sym('hibiscus', 100, 100, ''.join(f'<g transform="rotate({i*72} 50 50)">' + P('M50 48 C30 38 28 14 42 6 C48 10 52 10 58 6 C72 14 70 38 50 48Z', 'red') + P('M50 40 L50 20') + '</g>' for i in range(5)) + tube('M50 50 C58 46 66 40 74 30', 'yellow', 7, 2) + ''.join(C(x, y, 2.6, 'yellow') for x, y in ((76, 26), (80, 31), (72, 22))))
sym('bucket', 70, 70, P('M12 26 C14 2 56 2 58 26') + P('M8 26 L62 26 L54 66 L16 66Z', 'yellow') + P('M10 36 L60 36'))

# --- food and fruit
def pine():
    b = ''.join(f'<g transform="rotate({a} 40 40)">' + P('M34 42 C30 24 34 10 40 2 C46 10 50 24 46 42Z', 'green') + '</g>' for a in (-52, 52, -28, 28, 0))
    return b + E(40, 76, 27, 36, 'yellow') + P('M17 58 L58 104 M14 74 L42 111 M28 45 L66 86 M44 40 L67 66 M63 58 L22 104 M66 74 L38 111 M52 45 L14 86 M36 40 L13 66')
sym('ananas', 80, 114, pine())
sym('mangue', 100, 80, P('M54 14 C70 6 88 20 92 38 C96 62 74 76 48 74 C22 74 4 58 8 40 C14 22 36 24 54 14Z', 'orange') + P('M54 14 C54 8 56 5 60 2', None, 4) + P('M58 8 C70 0 84 2 90 10 C78 16 66 16 58 8Z M60 8 L80 9', 'green') + P('M20 44 C22 36 28 32 36 31'))
sym('letchi', 100, 90, P('M50 6 C44 16 34 22 30 30 M50 6 C54 18 66 22 72 30 M50 6 C50 22 50 30 50 40', None, 3) + P('M50 8 C64 -2 82 2 90 12 C76 20 60 18 50 8Z', 'green') + ''.join(C(x, y, 20, 'red') + ''.join(P(f'M{x+a} {y+b} l2.5 -3 l2.5 3') for a, b in ((-12, -4), (-2, -10), (6, -2), (-6, 5), (3, 11))) for x, y in ((26, 48), (74, 48), (50, 64))))
sym('coco', 100, 84, P('M8 34 C10 66 28 80 50 80 C72 80 90 66 92 34Z', 'brown') + E(50, 34, 42, 17, 'brown') + E(50, 34, 36, 13, 'cream') + E(50, 36, 25, 8, 'sky') + tube('M54 38 L70 2 L82 4', 'red', 7, 2) + P('M24 60 L30 66 M44 66 L50 72 M66 62 L72 58'))
sym('banane', 100, 84, P('M14 10 C18 50 48 70 88 62 L94 68 C84 86 40 84 18 58 C4 42 4 22 8 10Z', 'yellow') + P('M14 10 C10 34 26 62 58 72') + P('M8 10 L7 2 L15 2 L14 10Z', 'brown') + P('M88 62 L94 68 L97 62 L92 59Z', 'brown'))
sym('papaye', 70, 104, P('M35 4 C50 10 50 32 60 54 C70 82 56 100 35 100 C14 100 0 82 10 54 C20 32 20 10 35 4Z', 'orange') + P('M35 34 C44 42 50 58 50 70 C50 84 44 90 35 90 C26 90 20 84 20 70 C20 58 26 42 35 34Z', 'yellow') + ''.join(C(x, y, 2.6, 'dark') for x, y in ((35, 48), (29, 58), (40, 60), (34, 70), (27, 74), (43, 74), (36, 82))))
sym('samoussa', 100, 84, P('M50 6 C56 6 94 66 92 74 C88 82 12 82 8 74 C6 66 44 6 50 6Z', 'yellow') + P('M50 6 C44 30 34 54 14 78 M30 62 L36 66 M56 38 L62 42 M60 62 L68 60 M48 70 L54 72'))
sym('piments', 110, 80, ''.join(P(f'M{x-15} {y} C{x-18} {y-14} {x-6} {y-17} {x} {y-15} C{x+10} {y-18} {x+18} {y-8} {x+15} {y+4} C{x+12} {y+15} {x-12} {y+15} {x-15} {y}Z', 'brown') + P(f'M{x-6} {y-5} l4 3 M{x+4} {y-7} l3 -2 M{x+3} {y+4} l5 1 M{x-7} {y+5} l3 2') for x, y in ((55, 20), (36, 42), (74, 42), (55, 46))) + P('M6 54 L104 54 C100 70 84 76 55 76 C26 76 10 70 6 54Z', 'teal') + P('M14 62 L96 62'))
sym('dholl', 110, 92, P('M55 88 L6 34 C22 2 88 2 104 34Z', 'yellow') + P('M55 88 L18 38 C32 14 78 14 92 38', 'cream') + P('M55 88 L30 42 C40 26 70 26 80 42Z', 'yellow') + P('M42 46 l4 3 M56 40 l5 -1 M66 48 l-3 4 M52 58 l5 2 M54 70 l3 -3') + P('M8 34 C2 28 6 20 14 22 C14 12 26 10 30 16 M80 14 C88 8 98 14 96 22 C106 22 108 30 102 35'))
sym('alouda', 70, 110, tube('M40 60 L52 6 L64 8', 'red', 7, 2) + P('M10 26 L58 26 L51 106 L17 106Z', 'pink') + P('M12 42 C22 36 30 48 40 42 C46 38 52 42 57 40') + ''.join(C(x, y, 3, 'dark') for x, y in ((24, 94), (34, 98), (44, 93), (29, 84), (40, 82), (22, 72))) + P('M14 26 C14 8 54 8 54 26Z', 'cream'))
sym('napolitaine', 110, 80, P('M8 32 L8 56 C8 72 80 72 80 56 L80 32Z', 'cream') + P('M8 44 C12 58 76 58 80 44', None, 4) + P('M6 32 C4 16 84 16 82 32 C82 40 76 44 74 38 C72 48 62 50 58 42 C54 52 42 52 38 43 C32 50 20 46 18 38 C12 42 6 40 6 32Z', 'pink') + P('M84 54 C84 44 106 44 106 54 L106 66 C106 76 84 76 84 66Z', 'pink') + P('M84 58 C88 64 102 64 106 58'))
sym('mines', 110, 92, P('M62 34 L96 2 M70 36 L106 10', None, 4) + P('M10 40 C12 24 28 18 40 24 C52 12 72 16 78 24 C92 20 100 30 100 40Z', 'yellow') + P('M18 38 C22 28 34 28 36 38 M34 32 C42 20 56 24 56 38 M52 30 C62 20 76 26 74 38 M72 32 C82 26 92 32 92 38') + P('M4 40 L106 40 C104 66 88 80 72 82 L72 88 L38 88 L38 82 C22 80 6 66 4 40Z', 'red') + P('M10 52 C30 60 80 60 100 52'))
sym('glace', 70, 114, P('M16 54 L35 110 L54 54Z', 'orange') + P('M22 72 L44 84 M20 60 L49 72 M48 72 L27 84 M50 60 L23 72 M41 92 L31 97') + P('M12 48 C2 18 24 4 35 4 C46 4 68 18 58 48 C58 58 48 60 46 52 C42 62 32 62 29 53 C24 62 12 58 12 48Z', 'pink') + P('M26 22 L30 26 M40 18 L44 16 M44 32 L48 36 M24 38 L28 36') + C(35, 4, 6, 'red'))
sym('poisson', 124, 80, E(62, 46, 58, 30, 'lgrey') + E(62, 46, 47, 22, 'cream') + P('M24 46 C36 28 66 28 82 43 L98 32 C95 42 95 50 98 60 L82 49 C66 64 36 64 24 46Z', 'orange') + P('M46 36 L54 54 M57 35 L65 53 M68 38 L74 50') + INK(33, 44, 2.4) + P('M72 66 C80 56 94 60 92 68Z', 'yellow'))

DEFS = '<svg width="0" height="0" style="position:absolute"><defs>' + ''.join(v[2] for v in S.values()) + '</defs></svg>'
def use(name, x, y, w, flip=False, rot=0, extra=''):
    W, H, _ = S[name]; h = w * H / W
    t = (f'translate({2*x+w:.2f} 0) scale(-1 1)' if flip else '')
    if rot: t = f'rotate({rot} {x+w/2:.2f} {y+h/2:.2f}) ' + t
    return f'<use href="#{name}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"' + (f' transform="{t}"' if t else '') + f' {extra}/>'
if __name__ == '__main__':
    n = [k for k in S]; cells = ''
    for i, k in enumerate(n):
        W, H, _ = S[k]; s = 100 / max(W, H); x = i % 9 * 125 + 15; y = i // 9 * 125 + 15
        cells += f'<g class="{"col" if i % 3 else ""}">' + use(k, x, y, W * s) + '</g>'
    pathlib.Path('/private/tmp/claude-501/s/985509818073/scratchpad/sheet.html').write_text(f'<style>{CSS}body{{margin:0;background:#fff}}</style>{DEFS}<svg width="1140" height="640" viewBox="0 0 1140 640">{cells}</svg>')
