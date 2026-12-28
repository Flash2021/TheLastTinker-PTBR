# Faixas WELCOME verticais da corrida (sharedassets3 #281 vermelha, sharedassets42 #39 azul) -> BEM-VINDO
import sys, os; sys.path.insert(0,os.path.dirname(__file__))
from placas import *
def faz(src,dst,variante):
    img=carrega(src)
    R,G,B=img[:,:,0],img[:,:,1],img[:,:,2]
    if variante=="vermelha":
        x0,y0,x1,y1=(845,535,947,828); sel=(G<168)&(R>110)&(B<130)
    else:
        x0,y0,x1,y1=(845,535,935,838); sel=(G<150)&(R<160)
    m=np.zeros(img.shape[:2],np.uint8)
    m[y0:y1,x0:x1]=sel[y0:y1,x0:x1].astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
    m=cv2.dilate(m,np.ones((7,7),np.uint8))
    r=img[y0:y1,x0:x1,:3][m[y0:y1,x0:x1]>0]
    lum=r.mean(1)
    fill=np.median(r[lum<np.percentile(lum,40)],0)
    valido=(G>145)&(R>175)&(B<170)
    e=apaga2(img,m,valido.astype(np.uint8),(700,560,840,820),sigma=10)
    borda=fill*0.8
    out,bb=giz2(e,"BEM-VINDO","comicbd.ttf",38,889,690,fill,borda,borda=2,esp=3,jitter=3,rot=5,sy=1.75,
                angulo_total=-90,borda_ruido=0.3,fill_ruido=0.15)
    print(bb,fill)
    salva(out,dst)
if __name__=="__main__":
    faz(sys.argv[1],sys.argv[2],sys.argv[3])
