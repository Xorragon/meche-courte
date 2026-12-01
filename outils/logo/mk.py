import math
# Lettres dessinées au trait épais (bouts arrondis), contour sombre + ombre portée, comme le titre du jeu
SW, OW, SH = 22, 36, 9          # trait, contour, décalage de l'ombre
PARCH, EMBER, INK, SHADOW = '#f3e5c0', '#ff7a2f', '#1f1009', '#6d3410'
B = 'M20 30 V110 M20 30 H38 A19 19 0 0 1 38 68 H20 M20 68 H42 A21 21 0 0 1 42 110 H20'
M = 'M196 110 V30 L220 74 L244 30 V110'
Z = 'M276 30 H318 L276 110 H318'
O = 'M350 70 a28 28 0 1 0 56 0 a28 28 0 1 0 -56 0'   # anneau (centre 378,70)
cx, cy, r = 130, 74, 46           # la bombe qui fait le premier O
fuse = 'M163 40 C172 30 168 18 178 10 S192 2 196 -6'
def svg(vb, body, w=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{f" width={chr(34)}{w}{chr(34)}" if w else ""}>{body}</svg>'
defs = f'''<defs>
<radialGradient id="bg" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="#6b76a3"/><stop offset=".5" stop-color="#2e3452"/><stop offset="1" stop-color="#151830"/></radialGradient>
<radialGradient id="gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c4"/><stop offset=".35" stop-color="#ffb030"/><stop offset="1" stop-color="#ff5a14" stop-opacity="0"/></radialGradient>
</defs>'''
def spark(x, y, s=1):
    pts = []
    for i in range(16):
        a = -math.pi/2 + i*math.pi/8; rr = (17 if i % 2 == 0 else 7)*s * (1.25 if i % 4 == 0 else 1)
        pts.append(f'{x+rr*math.cos(a):.1f},{y+rr*math.sin(a):.1f}')
    return (f'<circle cx="{x}" cy="{y}" r="{26*s}" fill="url(#gl)"/>'
            f'<polygon points="{" ".join(pts)}" fill="#ffd23a" stroke="{INK}" stroke-width="{3*s}" stroke-linejoin="round"/>'
            f'<circle cx="{x}" cy="{y}" r="{5*s}" fill="#fffbe6"/>')
def bomb_parts(cx, cy, r, fuse, k=1):
    a = -math.pi/4; capx, capy = cx + (r-2)*math.cos(a), cy + (r-2)*math.sin(a)
    sil = (f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'
           f'<rect x="{capx-10*k}" y="{capy-9*k}" width="{20*k}" height="{16*k}" rx="{4*k}" transform="rotate(45 {capx} {capy})"/>'
           f'<path d="{fuse}" fill="none" stroke-linecap="round"/>')
    fill = (f'<path d="{fuse}" fill="none" stroke="#8a5a2e" stroke-width="{7*k}" stroke-linecap="round"/>'
            f'<rect x="{capx-10*k}" y="{capy-9*k}" width="{20*k}" height="{16*k}" rx="{4*k}" fill="#c98a45" transform="rotate(45 {capx} {capy})"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#bg)"/>'
            f'<ellipse cx="{cx-r*.36}" cy="{cy-r*.38}" rx="{r*.26}" ry="{r*.16}" fill="#fff" fill-opacity=".45" transform="rotate(-35 {cx-r*.36} {cy-r*.38})"/>'
            f'<circle cx="{cx-r*.62}" cy="{cy-r*.05}" r="{r*.07}" fill="#fff" fill-opacity=".3"/>')
    return sil, fill
bsil, bfill = bomb_parts(cx, cy, r, fuse)
letters = f'<path d="{B} {M}" fill="none"/><path d="{Z} {O}" fill="none"/>'
sil = f'<g id="sil" stroke-linecap="round" stroke-linejoin="round">{letters}{bsil}</g>'
body = (defs + f'<defs>{sil}</defs>'
  f'<use href="#sil" fill="{SHADOW}" stroke="{SHADOW}" stroke-width="{OW}" transform="translate(0 {SH})"/>'
  f'<use href="#sil" fill="{INK}" stroke="{INK}" stroke-width="{OW}"/>'
  f'<g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="{SW}"><path d="{B} {M}" stroke="{PARCH}"/><path d="{Z} {O}" stroke="{EMBER}"/></g>'
  # reflets sur les lettres
  f'<g fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="5" stroke-linecap="round"><path d="M14 44 V56"/><path d="M190 44 V56"/><path d="M282 26 H296"/></g>'
  + bfill + spark(197, -7))
open('logo.svg', 'w').write(svg('-12 -40 450 180', body))
# icône : la bombe seule, même style (contour + ombre), pour l'onglet et les petits formats
icx, icy, ir = 30, 37, 22
ifuse = 'M46 21 C51 15 48 9 54 5'
isil, ifill = bomb_parts(icx, icy, ir, ifuse, 0.55)
ibody = (defs + f'<defs><g id="isil" stroke-linecap="round" stroke-linejoin="round">{isil}</g></defs>'
  f'<use href="#isil" fill="{SHADOW}" stroke="{SHADOW}" stroke-width="7" transform="translate(0 3)"/>'
  f'<use href="#isil" fill="{INK}" stroke="{INK}" stroke-width="7"/>' + ifill.replace('stroke-width="3.85"', 'stroke-width="4"') + spark(55, 6, 0.42))
open('icon.svg', 'w').write(svg('0 -4 64 68', ibody))
