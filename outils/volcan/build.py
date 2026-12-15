# Défi du volcan (campagne 1, défi 4) : découpe des 3 planches du joueur (2026-12-15)
#   volcan (1 image), bombes de lave (4 images en 2 × 2), éclaboussure de lave (6 images en 3 × 2)
# Usage : python3 build.py <volcan.png> <bombes.png> <lave.png>   → assets/volcan*.png + tailles affichées
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage
OUT = '/home/claude/meche-courte/assets/'
vol, bom, lav = [Image.open(p).convert('RGBA') for p in sys.argv[1:4]]

def bbox(a, thr=8):
    ys, xs = np.where(a[:, :, 3] > thr); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1

# 1) volcan : recadré, 340 px de large (2× la taille affichée)
a = np.array(vol); x0, y0, x1, y1 = bbox(a)
v = vol.crop((x0, y0, x1, y1)); W = 340; v = v.resize((W, round(v.height * W / v.width)), Image.LANCZOS); v.save(OUT + 'volcan.png')
info = {'volcan': [v.width, v.height]}

# 2) bombes : 4 images, alignées sur le centre et le bas du rocher (plus grosse tache opaque)
q = bom.width // 2; frames = []
for j in range(4):
    cell = bom.crop(((j % 2) * q, (j // 2) * q, (j % 2 + 1) * q, (j // 2 + 1) * q)); a = np.array(cell)
    lab, n = ndimage.label(a[:, :, 3] > 128); sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1)); k = 1 + int(np.argmax(sizes))
    ys, xs = np.where(lab == k); cx = (xs.min() + xs.max()) / 2; by = ys.max(); d = xs.max() - xs.min()
    frames.append((cell, cx, by, d))
D = max(f[3] for f in frames); FW, FH = int(D * 1.15), int(D * 1.55)
sheet = Image.new('RGBA', (FW * 4, FH))
for j, (cell, cx, by, d) in enumerate(frames):
    box = (int(cx - FW / 2), int(by + D * 0.06 - FH), int(cx - FW / 2) + FW, int(by + D * 0.06))
    sheet.alpha_composite(cell.crop(box), (j * FW, 0))
S = 100 / FW; sheet = sheet.resize((round(sheet.width * S), round(sheet.height * S)), Image.LANCZOS); sheet.save(OUT + 'volcan-bombe.png')
info['bombe'] = [sheet.width // 4, sheet.height, round(D * S / (sheet.width // 4), 3)]   # largeur, hauteur d'une image ; diamètre du rocher / largeur

# 3) lave : 6 images de 512 × 512, alignées sur la ligne du sol (le bas de chaque image)
cw, ch = lav.width // 3, lav.height // 2; cells = []
for j in range(6):
    cell = lav.crop(((j % 3) * cw, (j // 3) * ch, (j % 3 + 1) * cw, (j // 3 + 1) * ch)); a = np.array(cell)
    ys = np.where((a[:, :, 3] > 60).any(axis=1))[0]; cells.append((cell, ys.max()))
top = min(int(np.where((np.array(c)[:, :, 3] > 8).any(axis=1))[0].min() - (b - max(bb for _, bb in cells))) for c, b in cells)
base = max(b for _, b in cells)
FW2, FH2 = cw, base + 14 - top
strip = Image.new('RGBA', (FW2 * 6, FH2))
for j, (cell, b) in enumerate(cells):
    dy = base - b
    strip.alpha_composite(cell.crop((0, top - dy, cw, top - dy + FH2)), (j * FW2, 0))
# la flaque (image 1) fait ~210 px de large : on la veut à peu près de la largeur d'une case (≈ 44 px affichés, 88 en 2×)
pw = np.where((np.array(strip.crop((0, 0, FW2, FH2)))[:, :, 3] > 60).any(axis=0))[0]; pw = pw.max() - pw.min()
S2 = 88 / pw; strip = strip.resize((round(strip.width * S2), round(strip.height * S2)), Image.LANCZOS); strip.save(OUT + 'volcan-lave.png')
info['lave'] = [strip.width // 6, strip.height, round(14 * S2)]   # largeur, hauteur d'une image ; marge sous la ligne du sol
print(json.dumps(info))
