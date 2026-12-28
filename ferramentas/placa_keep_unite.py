# KEEP OUT! (sharedassets22 #99) -> NÃO ENTRE! ; UNITE! (sharedassets3 #278) -> UNAM-SE!
import sys, os; sys.path.insert(0,os.path.dirname(__file__))
from placas import *
def keep(src,dst):
    img=carrega(src); R,G,B=img[:,:,0],img[:,:,1],img[:,:,2]
    x0,y0,x1,y1=(276,208,365,282)
    lum=img[:,:,:3].mean(2)
    sel=(lum<95)|((R>190)&(G>180)&(B<120))   # letras escuras + realce amarelado
    m=np.zeros(img.shape[:2],np.uint8); m[y0:y1,x0:x1]=sel[y0:y1,x0:x1].astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((3,3),np.uint8))
    valido=(lum>=95)&~((R>190)&(G>180)&(B<120))
    e=apaga2(img,m,valido.astype(np.uint8),(380,300,480,400),sigma=4)
    dark=(38,52,18); hi=(205,190,95)
    for txt,cy in (("NÃO",230),("ENTRE!",259)):
        e,_=giz2(e,txt,"comicbd.ttf",22,320,cy,hi,hi,borda=0,esp=1,jitter=1.5,rot=6,sy=1.25,sombra=(-1,-1),borda_ruido=0.2,fill_ruido=0.1)
    # desenha de novo por cima a cor escura (realce fica 1px deslocado)
    img2=e
    salva(img2,dst)
def keep2(src,dst):
    img=carrega(src); R,G,B=img[:,:,0],img[:,:,1],img[:,:,2]
    x0,y0,x1,y1=(276,208,365,282)
    lum=img[:,:,:3].mean(2)
    sel=(lum<72)|((R>185)&(G>175)&(B<130))
    m=np.zeros(img.shape[:2],np.uint8); m[y0:y1,x0:x1]=sel[y0:y1,x0:x1].astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((3,3),np.uint8))
    verde=(G-R>-12)&(lum>=72)
    valido=verde.astype(np.uint8)
    e=apaga2(img,m,valido,(288,262,330,280),sigma=3)
    dark=(36,50,16); hi=(214,196,100)
    for txt,cy in (("NÃO",230),("ENTRE!",258)):
        e,_=giz2(e,txt,"comicbd.ttf",19,321,cy,dark,hi,borda=1,esp=1,traco=0,suave=0.6,jitter=1.5,rot=6,sy=1.35,sombra=(-1,-1),borda_ruido=0.2,fill_ruido=0.08)
    salva(e,dst)
def unite(src,dst):
    img=carrega(src); R,G,B=img[:,:,0],img[:,:,1],img[:,:,2]
    x0,y0,x1,y1=(68,215,398,368)
    sel=((R-G)>75)&(B<110)
    m=np.zeros(img.shape[:2],np.uint8); m[y0:y1,x0:x1]=sel[y0:y1,x0:x1].astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); m=cv2.dilate(m,np.ones((5,5),np.uint8))
    valido=~sel
    e=apaga2(img,m,valido.astype(np.uint8),(430,150,560,300),sigma=8)
    r=img[y0:y1,x0:x1,:3][m[y0:y1,x0:x1]>0]; lum=r.mean(1)
    fill=np.array([216.,98.,33.]); dark=np.array([173.,65.,24.])
    print("unite cores",fill,dark)
    e,bb=giz2(e,"UNAM-SE","comicbd.ttf",42,222,298,fill,dark,borda=0,esp=4,traco=1,suave=0.9,jitter=7,rot=8,sy=1.6,sombra=(-3,2),borda_ruido=0.25,fill_ruido=0.12)
    e,_=giz2(e,"!","ariblk.ttf",46,bb[0]+bb[2]+14,288,fill,dark,borda=0,esp=0,traco=0,suave=0.9,jitter=0,rot=0,sy=1.5,sombra=(-3,2),angulo_total=-8,borda_ruido=0.25,fill_ruido=0.12)
    print(bb)
    salva(e,dst)
if __name__=="__main__":
    t="analise/tex/"
    keep2(t+"sharedassets22.assets_99_unique_sign_00_tex.png","analise/k_pt.png")
    unite(t+"sharedassets3.assets_278_deco_citizen_asset_sign_00_tex.png","analise/u_pt.png")
