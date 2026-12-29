# Course de l'accueil n° 2 : les 3 images de marche « bas » (de face) d'un perso, agrandies 4 fois (128 -> 512 px), dans assets/cours-<clé>.webp
# à lancer depuis la racine du dépôt : MODELES=<dossier> python3 outils/persos/cours.py [clé ...]   (sans clé : tous ; environ 6 s par perso)
# pip install ncnn opencv-python pillow ; modèles : pip download --no-deps realesrgan-ncnn-py --python-version 3.10 --only-binary=:all:  puis dézipper le .whl (dossier realesrgan_ncnn_py/models/)
import ncnn, numpy as np, cv2, json, sys, os, time
from PIL import Image
M=os.environ['MODELES'].rstrip('/')+'/'
NAME=os.environ.get('NET','realesrgan-x4plus-anime')
net=ncnn.Net(); net.opt.use_vulkan_compute=False; net.opt.num_threads=os.cpu_count()
net.load_param(M+NAME+'.param'); net.load_model(M+NAME+'.bin')
def up(rgb):   # uint8 HxWx3 -> x4
    arr=np.ascontiguousarray(rgb.astype(np.float32).transpose(2,0,1)/255); ex=net.create_extractor(); m=ncnn.Mat(arr).clone()   # arr gardé en vie : ncnn.Mat ne copie pas, sinon le haut de l'image se perd
    ex.input('data',m); r,o=ex.extract('output'); return (np.clip(np.array(o).transpose(1,2,0),0,1)*255+.5).astype(np.uint8)
def bleed(im):   # couleur des bords étalée sous le transparent, pour ne pas faire de liseré
    a=im[...,3]; rgb=im[...,:3].astype(np.float32)*(a[...,None]/255.); w=a.astype(np.float32)/255; out=im[...,:3].astype(np.float32).copy(); hole=a<250
    for s in (3,7,15,41):
        b=cv2.blur(rgb,(s,s)); bw=cv2.blur(w,(s,s)); k=hole&(bw>0.02)&(a<250)
        out[k]=(b[k]/bw[k][:,None]); hole=hole&~(bw>0.02)
    out[hole]=0; return np.clip(out,0,255).astype(np.uint8)
SOFT={'astral'}
def upA(f,soft=False):
    P=10; f=cv2.copyMakeBorder(f,P,P,P,P,cv2.BORDER_CONSTANT,value=(0,0,0,0)); c=up(bleed(f))
    if soft: return np.dstack([c,cv2.resize(f[...,3],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)])[P*4:-P*4,P*4:-P*4]
    a=up(np.repeat(f[...,3:],3,2)).mean(2)
    a=np.clip((a-60)*255/(200-60),0,255).astype(np.uint8); 
    a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(3,3),0)
    # liseré clair laissé par le détourage : près du bord, un pixel bien plus clair que l'intérieur prend la couleur de l'intérieur
    d=cv2.distanceTransform((a>127).astype(np.uint8),cv2.DIST_L2,5); inn=((d>7)&(d<13)).astype(np.float32); s=23
    bw=cv2.blur(inn,(s,s)); b=cv2.blur(c.astype(np.float32)*inn[...,None],(s,s))/np.maximum(bw,1e-4)[...,None]
    k=(d<=8)&(bw>.02)&(c.astype(np.float32).mean(2)>b.mean(2)+38)&(b.mean(2)<95); k=cv2.dilate(k.astype(np.float32),np.ones((3,3)))*(d<=9); k=cv2.GaussianBlur(k,(3,3),0)[...,None]
    c=(c*(1-k)+b*k).astype(np.uint8); return np.dstack([c,a])[P*4:-P*4,P*4:-P*4]
def nettoie(f):   # petits bouts de l'image voisine restés au bord de la case
    n,l,st,_=cv2.connectedComponentsWithStats((f[...,3]>40).astype(np.uint8),connectivity=8); W=f.shape[1]; big=st[1:,4].max()
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if (x<=8 or x+w>=W-8) and a<big*.03: f[cv2.dilate((l==i).astype(np.uint8),np.ones((7,7)))>0]=0
    return f
t=open('jeu.html').read(); j=t.index('CHAR_RECTS = ')+13; rects=json.JSONDecoder().raw_decode(t[j:])[0]
# planches aux cases trop étroites (chapeau, orbe coupés) : ce qui manque à gauche vient de l'image 0, à droite de l'image 2 ; {clé: (dernière ligne recollée à gauche, à droite)}
COUPES={'mage':(52,64),'sorciere':(84,72)}
def recolle(fr,bg,bd):
    E=30; W=[cv2.copyMakeBorder(f,0,0,E,E,cv2.BORDER_CONSTANT,value=(0,0,0,0)) for f,_,_ in fr]; out=[]
    def cale(i,j):   # décalage (dx, dy) de l'image j vers l'image i, d'après le visage
        f=fr[j][0]; h0,w0=30,f.shape[1]//2; x0=(f.shape[1]-w0)//2; r=cv2.matchTemplate(W[i][20:90,:,:3],f[40:40+h0,x0:x0+w0,:3],cv2.TM_CCOEFF_NORMED); _,_,_,(x,y)=cv2.minMaxLoc(r); return x-(x0+E),y+20-40
    for i,(f,ax,b) in enumerate(fr):
        o=W[i].copy(); L=E+(5 if i else 0); Rr=E+f.shape[1]-(0 if i==2 else 5)
        for j,(a,z),lim in ((0,(0,L),bg),(2,(Rr,o.shape[1]),bd)):
            if i==j: continue
            dx,dy=cale(i,j); d=cv2.warpAffine(W[j],np.float32([[1,0,dx],[0,1,dy]]),(o.shape[1],o.shape[0]),flags=cv2.INTER_NEAREST); o[:lim,a:z]=d[:lim,a:z]
        out.append((o,ax+E,b))
    return out
# persos à planche de 6 x 4 cases (SHEET_FR4) : 4 images de course, cases de 448 px
SHEETS={'clown':'npc-clown','mime':'npc-mime','brasimir':'boss-demon'}
def sheet(k):
    im=cv2.imread(f'assets/{SHEETS[k]}.png',-1); o=np.zeros((448,448*4,4),np.uint8); bas=0
    for i in range(4):
        f=im[1*224:2*224,i*224:(i+1)*224].copy(); n,l,st,_=cv2.connectedComponentsWithStats((f[...,3]>40).astype(np.uint8),connectivity=8); j=1+st[1:,4].argmax(); x0,w0=st[j][0],st[j][2]
        for m in range(1,n):   # poussières et bouts des cases voisines : hors de la largeur du perso, ou minuscules
            x,y,w,h,a=st[m]
            if m!=j and (x+w<x0+3 or x>x0+w0-3 or a<12 or y>150): f[l==m]=0
        f[~(cv2.dilate((f[...,3]>40).astype(np.uint8),np.ones((5,5)))>0)]=0
        g=(f[...,3]>40).astype(np.uint8); f[(g&~cv2.dilate(cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((6,6))),np.ones((3,3))))>0]=0
        # bas du corps : on garde les grosses formes (pas la poussière du sol) et on bouche les trous du détourage
        g=cv2.morphologyEx((f[...,3]>165).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))); cs,_=cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); full=cv2.drawContours(np.zeros_like(g),cs,-1,1,-1) if k!='brasimir' else g
        full=full&cv2.dilate(cv2.morphologyEx(full,cv2.MORPH_OPEN,np.ones((7,7))),np.ones((5,5))); low=f[165:]; w=bleed(f)[165:]; m=full[165:]>0; hole=m&(low[...,3]<200); low[hole,:3]=w[hole]; low[hole,3]=255; low[~m]=0
        g=(f[...,3]>40).astype(np.uint8); g[:2]=0
        bas=max(bas,np.where(g.any(1))[0].max()+1)
        c=upA(f); c[cv2.resize(cv2.dilate(g,np.ones((3,3))),None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST)==0]=0
        o[:,i*448:(i+1)*448]=cv2.resize(c,(448,448),interpolation=cv2.INTER_AREA)
    d=(214-int(bas))*2; o=np.roll(o,d,0); o[:max(d,0)]=0; o[448+min(d,0):]=0   # les pieds à 214 / 224 de la case, comme dans le jeu
    Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA)).save(f'assets/cours-{k}.webp',quality=80,method=6,alpha_quality=90)
if __name__=='__main__':
    for k in (sys.argv[1:] or [*rects,*SHEETS]):
        if k in SHEETS: sheet(k); print(k,flush=True); continue
        t=time.time(); im=cv2.imread(f'assets/perso-{k}.png',-1); fr=[(im[y:y+h,x:x+w],ax,b) for x,y,w,h,ax,b in rects[k]['down']]
        if k in COUPES: fr=recolle(fr,*COUPES[k])
        fr=[(nettoie(upA(f,k in SOFT)),ax*4,b*4) for f,ax,b in fr]
        # trois cases égales : l'axe du perso au milieu de la case, les pieds à H = le plus grand « bas » de CHAR_RECTS × 4 (jeu.html, h2Run)
        L=max(a for _,a,_ in fr); Rr=max(f.shape[1]-a for f,a,_ in fr); L=Rr=max(L,Rr); H=max(b for *_,b in fr); below=max(f.shape[0]-b for f,_,b in fr); cw=int(L+Rr)+4; o=np.zeros((int(H+below),cw*len(fr),4),np.uint8)
        for i,(f,a,b) in enumerate(fr): x=i*cw+int(L-a)+2; y=int(H-b); o[y:y+f.shape[0],x:x+f.shape[1]]=f
        Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA)).save(f'assets/cours-{k}.webp',quality=80,method=6,alpha_quality=90); print(k,round(time.time()-t,1),'s',flush=True)
