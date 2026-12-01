# Logo Bomzo : lettres « bloc » penchées, jaune ambré + rouge cerise, la bombe fait le premier O.
# Écrit logo.svg (logo complet) et icon.svg (la bombe seule) dans le dossier courant.
import math
INK, SHADOW = '#1f1009', '#3a2412'
def bomb(cx, cy, r, fuse, uid):
    a = -math.pi/4; capx, capy = cx + (r-2)*math.cos(a), cy + (r-2)*math.sin(a)
    sil = (f'<circle cx="{cx}" cy="{cy}" r="{r}"/><rect x="{capx-10}" y="{capy-9}" width="20" height="16" rx="4" transform="rotate(45 {capx} {capy})"/>'
           f'<path d="{fuse}" fill="none" stroke-linecap="round"/>')
    fill = (f'<path d="{fuse}" fill="none" stroke="#8a5a2e" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="{capx-10}" y="{capy-9}" width="20" height="16" rx="4" fill="#c98a45" transform="rotate(45 {capx} {capy})"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#bg{uid})"/>'
            f'<ellipse cx="{cx-r*.36}" cy="{cy-r*.38}" rx="{r*.26}" ry="{r*.16}" fill="#fff" fill-opacity=".45" transform="rotate(-35 {cx-r*.36} {cy-r*.38})"/>')
    return sil, fill
def spark(x, y, uid):
    pts = []
    for i in range(16):
        a = -math.pi/2 + i*math.pi/8; rr = (17 if i % 2 == 0 else 7) * (1.25 if i % 4 == 0 else 1)
        pts.append(f'{x+rr*math.cos(a):.1f},{y+rr*math.sin(a):.1f}')
    return (f'<circle cx="{x}" cy="{y}" r="26" fill="url(#gl{uid})"/><polygon points="{" ".join(pts)}" fill="#ffe14a" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cx="{x}" cy="{y}" r="5" fill="#fffbe6"/>')
def defs(uid):
    return (f'<radialGradient id="bg{uid}" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="#6b76a3"/><stop offset=".5" stop-color="#2e3452"/><stop offset="1" stop-color="#151830"/></radialGradient>'
            f'<radialGradient id="gl{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c4"/><stop offset=".35" stop-color="#ffd040"/><stop offset="1" stop-color="#ffb000" stop-opacity="0"/></radialGradient>')
# --- lettres dessinées au trait ---
HAND = {
 'bulle': dict(B='M20 30 V110 M20 30 H38 A19 19 0 0 1 38 68 H20 M20 68 H42 A21 21 0 0 1 42 110 H20', M='M196 110 V30 L220 74 L244 30 V110',
               Z='M276 30 H318 L276 110 H318', O='M350 70 a28 28 0 1 0 56 0 a28 28 0 1 0 -56 0', join='round', cap='round', sw=22),
 'bloc':  dict(B='M20 110 V30 H42 L54 42 V56 L44 68 H20 M44 68 L58 80 V98 L46 110 H20', M='M196 110 V30 L220 66 L244 30 V110',
               Z='M276 30 H318 L276 110 H318', O='M362 30 H394 L406 42 V98 L394 110 H362 L350 98 V42 Z', join='miter', cap='square', sw=22),
}
def hand_word(style, c1, c2, uid, skew=0):
    h = HAND[style]; OW = h['sw'] + 14
    bs, bf = bomb(130, 74, 46, 'M163 40 C172 30 168 18 178 10 S192 2 196 -6', uid)
    sil = f'<g id="s{uid}" stroke-linecap="{h["cap"]}" stroke-linejoin="{h["join"]}" stroke-miterlimit="2.6"><path d="{h["B"]} {h["M"]}" fill="none"/><path d="{h["Z"]} {h["O"]}" fill="none"/>{bs}</g>'
    body = (f'<defs>{defs(uid)}{sil}</defs><g transform="skewX({skew})">'
      f'<use href="#s{uid}" fill="{SHADOW}" stroke="{SHADOW}" stroke-width="{OW}" transform="translate(0 9)"/>'
      f'<use href="#s{uid}" fill="{INK}" stroke="{INK}" stroke-width="{OW}"/>'
      f'<g fill="none" stroke-linecap="{h["cap"]}" stroke-linejoin="{h["join"]}" stroke-miterlimit="2.6" stroke-width="{h["sw"]}"><path d="{h["B"]} {h["M"]}" stroke="{c1}"/><path d="{h["Z"]} {h["O"]}" stroke="{c2}"/></g>'
      + bf + spark(197, -7, uid) + '</g>')
    return body

import re
YELLOW, RED = '#ffbf33', '#e8343c'
VB = '-34 -40 470 180'   # marge à gauche : l'italique pousse le bas des lettres vers la gauche
open('logo.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}">' + hand_word('bloc', YELLOW, RED, 'L', -9) + '</svg>')
# icône : la bombe seule, même contour, même étincelle (en plus petit)
def small(s):
    s = re.sub(r'<rect x="([0-9.]+)" y="([0-9.]+)" width="20" height="16" rx="4"', lambda m: f'<rect x="{float(m.group(1))+4.5:.1f}" y="{float(m.group(2))+3.5:.1f}" width="11" height="9" rx="2"', s)
    return s.replace('stroke-width="7"', 'stroke-width="4"')
bs, bf = bomb(30, 38, 22, 'M46 22 C51 16 48 10 54 6', 'I'); bs, bf = small(bs), small(bf)
sp = spark(55, 6, 'I').replace('r="26"', 'r="11"').replace('stroke-width="3"', 'stroke-width="1.4"').replace('r="5"', 'r="2.2"')
sp = re.sub(r'points="([^"]+)"', lambda m: 'points="' + ' '.join(f'{55+(float(a)-55)*.42:.1f},{6+(float(b)-6)*.42:.1f}' for a, b in (p.split(',') for p in m.group(1).split())) + '"', sp)
open('icon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -4 64 68">' + f'<defs>{defs("I")}<g id="si" stroke-linecap="round" stroke-linejoin="round">{bs}</g></defs>'
  f'<use href="#si" fill="{SHADOW}" stroke="{SHADOW}" stroke-width="7" transform="translate(0 3)"/><use href="#si" fill="{INK}" stroke="{INK}" stroke-width="7"/>' + bf + sp + '</svg>')
