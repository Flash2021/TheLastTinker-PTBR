# Cartaz COLOR JUNE / DATE (sharedassets1 #334) -> JUNHO DAS CORES / DATA
import sys, os; sys.path.insert(0,os.path.dirname(__file__))
from placas import *
def faz(src,dst):
    img=carrega(src); R,G,B=img[:,:,0],img[:,:,1],img[:,:,2]
    # título azul
    x0,y0,x1,y1=(165,45,800,200)
    sel=(B-R>-20)
    m=np.zeros(img.shape[:2],np.uint8); m[y0:y1,x0:x1]=sel[y0:y1,x0:x1].astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); m=cv2.dilate(m,np.ones((7,7),np.uint8))
    m[150:,560:]=np.where((R[150:,560:]-G[150:,560:])>70,0,m[150:,560:])  # não apagar a moldura vermelha
    r=img[y0:y1,x0:x1,:3][sel[y0:y1,x0:x1]]; l=r.mean(1)
    claro=np.median(r[l>np.percentile(l,60)],0); escuro=np.median(r[l<np.percentile(l,15)],0)
    print("azuis",claro,escuro)
    valido=(B-R<-60)&((R-G)<70)
    e=apaga2(img,m,valido.astype(np.uint8),(100,250,200,330),sigma=8)
    e,bb=giz2(e,"JUNHO DAS CORES","comicbd.ttf",53,482,116,claro,escuro,borda=0,esp=4,traco=1,suave=1.0,jitter=6,rot=9,sy=1.25,sombra=(-5,5),angulo_total=4,borda_ruido=0.3,fill_ruido=0.1)
    print(bb)
    # DATE amarelo no vermelho
    x0,y0,x1,y1=(388,875,532,942)
    sel=(G>110)
    m=np.zeros(img.shape[:2],np.uint8); m[y0:y1,x0:x1]=sel[y0:y1,x0:x1].astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((5,5),np.uint8))
    r=img[y0:y1,x0:x1,:3][(G>150)[y0:y1,x0:x1]]; am=np.median(r,0); print("amarelo",am)
    valido=(G<90)&(R>150)
    e=apaga2(e,m,valido.astype(np.uint8),(560,960,700,1000),sigma=6)
    e,bb=giz2(e,"DATA","comicbd.ttf",40,458,908,am,am,borda=0,esp=6,traco=0,suave=0.9,jitter=3,rot=6,sy=1.2,borda_ruido=0.1,fill_ruido=0.1)
    print(bb)
    salva(e,dst)
if __name__=="__main__": faz(sys.argv[1],sys.argv[2])
