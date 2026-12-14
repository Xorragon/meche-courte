# Marche « toujours sur le même pied » (2026-12-14) : sur certaines planches, les images de marche vers le bas ou le haut
# ont toutes la même jambe en avant (Rapace vers le bas, Grizzli vers le bas et le haut, Astral vers le bas).
# On ajoute à la planche une image dont seules les jambes sont retournées (miroir autour de l'axe du corps, le haut reste
# tel quel), et la marche alterne : [image 1, jambes retournées, image 1] (comme les persos à 2 pas).
#   python3 outils/persos/mirror_legs.py aigle:down ours:down ours:up astral:down
# Écrit assets/perso-<clé>.png (agrandie à droite) et met à jour CHAR_RECTS dans jeu.html. Penser à changer SPR_V.
import sys, json, numpy as np
from PIL import Image, ImageOps

CUT = {'astral': None}   # Astral : symétrique, on retourne toute l'image (halo compris)
html = open('jeu.html').read(); i = html.index('const CHAR_RECTS = ') + 19; j = html.index(';\n', i); RECTS = json.loads(html[i:j])

def legs_mirror(fr, ax, cut, blend=6):
    w, h = fr.size; m = ImageOps.mirror(fr); half = int(np.ceil(max(ax, w - ax))) + 1; W2 = 2 * half
    top = Image.new('RGBA', (W2, h)); top.alpha_composite(fr, (int(round(half - ax)), 0))
    bot = Image.new('RGBA', (W2, h)); bot.alpha_composite(m, (int(round(half - (w - ax))), 0))
    if cut is None: return bot, half
    a = np.array(top).astype(float); b = np.array(bot).astype(float)
    y0 = int(h * cut); k = np.clip((np.arange(h) - y0) / blend, 0, 1)[:, None, None]   # fondu sur quelques lignes à la ceinture
    out = a * (1 - k) + b * k
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), 'RGBA'), half

todo = {}
for arg in sys.argv[1:]:
    key, pose = arg.split(':'); todo.setdefault(key, []).append(pose)
for key, poses in todo.items():
    sheet = Image.open(f'assets/perso-{key}.png').convert('RGBA'); R = RECTS[key]; x = sheet.width + 2; new = []
    for pose in poses:
        sx, sy, w, h, ax, bot = R[pose][0]
        fr = sheet.crop((sx, sy, sx + w, sy + h))
        img, ax2 = legs_mirror(fr, ax, CUT.get(key, 0.6))
        new.append((pose, img, ax2, bot))
    W = x + sum(im.width + 2 for _, im, _, _ in new); H = max(sheet.height, max(im.height for _, im, _, _ in new))
    out = Image.new('RGBA', (W, H)); out.alpha_composite(sheet, (0, 0))
    for pose, img, ax2, bot in new:
        out.alpha_composite(img, (x, 0)); r0 = R[pose][0]
        R[pose] = [r0, [x, 0, img.width, img.height, float(ax2), bot], r0]; x += img.width + 2
    if key == 'astral': out.save(f'assets/perso-{key}.png', optimize=True)
    else: out.quantize(colors=255, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(f'assets/perso-{key}.png', optimize=True)
    print(key, poses, out.size)
seg = html[i:j]; data = json.loads(seg)
for key in todo: data[key] = RECTS[key]
newtxt = json.dumps(data) if ', ' in seg[:200] else json.dumps(data, separators=(',', ':'))
open('jeu.html', 'w').write(html[:i] + newtxt + html[j:])
