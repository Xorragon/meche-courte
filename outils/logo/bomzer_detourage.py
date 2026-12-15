# Logo Bomzer (2026-12-15) : détourage de l'image du joueur (fond de sol et briques retiré) par GrabCut avec repères (bombe, plaque, losange, corde, étoile ; sol gris bleuté et briques = fond).
# Image d'origine : /mnt/user-data/uploads/558bdbc0-image.png (1024 × 1024). Sortie : cut.png (RGBA) ; puis assets/logo.webp (720 px), favicon.png et assets/icon-180.png (bombe seule).
import cv2, numpy as np
im = cv2.imread('/mnt/user-data/uploads/558bdbc0-image.png'); h, w = im.shape[:2]
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); H, S, V = [hsv[..., i].astype(int) for i in range(3)]
hull = np.array([(80,330),(150,200),(300,170),(430,150),(530,80),(680,30),(830,50),(810,200),(950,240),(975,400),(1010,470),(975,720),(890,770),(660,800),(525,900),(465,890),(395,805),(170,770),(50,730),(35,470),(85,420)], np.int32)
inside = np.zeros((h, w), np.uint8); cv2.fillPoly(inside, [hull], 1); inside = inside.astype(bool)
mask = np.full((h, w), cv2.GC_BGD, np.uint8)
floor = (H >= 100) & (H <= 135) & (S < 150) & (V > 85) & (V < 190)
mask[inside] = cv2.GC_PR_FGD
mask[inside & floor] = cv2.GC_PR_BGD
fgd = np.zeros((h, w), np.uint8)
cv2.circle(fgd, (500, 330), 150, 1, -1)                                       # bombe
cv2.fillPoly(fgd, [np.array([(90,460),(960,460),(930,690),(110,690)], np.int32)], 1)   # plaque du texte
cv2.fillPoly(fgd, [np.array([(500,640),(560,640),(520,850)], np.int32)], 1)    # losange
gold = (H > 12) & (H < 35) & (S > 110) & (V > 150); cyan = (H > 85) & (H < 108) & (S > 140) & (V > 170)
rope_box = np.zeros((h, w), bool); rope_box[90:200, 530:715] = True
star_box = np.zeros((h, w), bool); star_box[40:200, 670:815] = True
rope = rope_box & ~floor & (V > 60)
star = star_box & (V > 200) & (H > 15) & (H < 40)
mask[fgd.astype(bool)] = cv2.GC_FGD
mask[inside & (gold | cyan)] = cv2.GC_FGD
mask[rope | star] = cv2.GC_FGD
corner = np.zeros((h, w), bool); corner[0:150, 690:860] = True
brick = corner & (((H < 14) | (H > 170)) & (S > 110) | ((H > 80) & (H < 112) & (S > 90) & (V < 200)) | floor)
mask[brick & ~star] = cv2.GC_BGD
redb = ((H < 12) | (H > 165)) & (S > 100); edge = np.zeros((h, w), bool); edge[:, :120] = True; edge[:, 900:] = True
mask[edge & redb] = cv2.GC_BGD
mask[floor & ~fgd.astype(bool) & ~rope] = cv2.GC_BGD
b = np.zeros((1, 65)); f = np.zeros((1, 65))
cv2.grabCut(im, mask, None, b, f, 8, cv2.GC_INIT_WITH_MASK)
fg = np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(fg)
keep = np.zeros_like(fg); big = 1 + np.argmax(st[1:, 4])
for i in range(1, n):
    if i == big or st[i, 4] > 1500: keep[lab == i] = 255
fg = keep
inv = 255 - fg; n, lab, st, _ = cv2.connectedComponentsWithStats(inv)
for i in range(1, n):
    x, y, ww, hh, a = st[i]
    if a < 3000 and x > 0 and y > 0: fg[lab == i] = 255
fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
a = cv2.GaussianBlur(fg, (3, 3), 0)
cv2.imwrite('cut.png', np.dstack([im, a]))
for nm, col in (('prev', (60, 110, 50)), ('prev2', (40, 25, 15))):
    bg = np.full_like(im, col); al = a[..., None] / 255.0; cv2.imwrite(nm + '.png', cv2.resize((im * al + bg * (1 - al)).astype(np.uint8), (512, 512)))
