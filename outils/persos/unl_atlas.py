# Image de déblocage assets/unlock-<clé>.jpg faite à partir de la planche du jeu (pose « big » de CHAR_RECTS),
# quand la planche d'origine du joueur n'est plus là. À lancer depuis la racine du dépôt :
#   python3 outils/persos/unl_atlas.py faucheur 40,70,90 8,12,24
# (clé du perso, puis couleur du centre et du bord du fond, facultatives)
import sys, re, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

key = sys.argv[1]
c1 = tuple(int(v) for v in (sys.argv[2] if len(sys.argv) > 2 else '96,112,128').split(','))
c2 = tuple(int(v) for v in (sys.argv[3] if len(sys.argv) > 3 else '22,28,36').split(','))
src = open('jeu.html', encoding='utf-8').read()
R = json.loads(re.search(r'const CHAR_RECTS = (\{.*?\});\n', src).group(1))[key]
x, y, w, h = R['big'][0][:4]
sheet = Image.open(f'assets/perso-{key}.png').convert('RGBA')
pose = sheet.crop((x, y, x + w, y + h))
W, H = 400, 500
yy, xx = np.mgrid[0:H, 0:W]
d = np.clip(np.sqrt((xx - W / 2) ** 2 + ((yy - H * .45) * .9) ** 2) / 320, 0, 1)[..., None]
bg = Image.fromarray((np.array(c1) * (1 - d) + np.array(c2) * d).astype(np.uint8), 'RGB').convert('RGBA')
rays = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(rays)
for k in range(14):
    a = k * np.pi / 7
    dr.polygon([(W / 2, H * .45), (W / 2 + 600 * np.cos(a - .09), H * .45 + 600 * np.sin(a - .09)), (W / 2 + 600 * np.cos(a + .09), H * .45 + 600 * np.sin(a + .09))], fill=(255, 240, 190, 34))
bg.alpha_composite(rays.filter(ImageFilter.GaussianBlur(3)))
s = min(380 / pose.height, 340 / pose.width)
p = pose.resize((round(pose.width * s), round(pose.height * s)), Image.LANCZOS)
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((W / 2 - 120, H - 70, W / 2 + 120, H - 30), fill=(0, 0, 0, 90))
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
bg.alpha_composite(p, ((W - p.width) // 2, H - 40 - p.height))
bg.convert('RGB').save(f'assets/unlock-{key}.jpg', quality=86)
print(key, pose.size, '→', p.size)
