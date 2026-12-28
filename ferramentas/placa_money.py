# We want your money! (sharedassets1 #271) -> Queremos seu dinheiro!
import sys, os; sys.path.insert(0,os.path.dirname(__file__))
from placas import *
def faz(src,dst):
    img=carrega(src); R,G,B=img[:,:,0],img[:,:,1],img[:,:,2]
    x0,y0,x1,y1=(80,360,400,497)
    sel=(B>118)&(B-R>-75)
    m=np.zeros(img.shape[:2],np.uint8); m[y0:y1,x0:x1]=sel[y0:y1,x0:x1].astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((7,7),np.uint8))
    valido=(B<105)
    e=apaga2(img,m,valido.astype(np.uint8),(40,440,90,500),sigma=6)
    r=img[y0:y1,x0:x1,:3][(B>170)[y0:y1,x0:x1]]; cor=np.median(r[r.mean(1)>np.percentile(r.mean(1),50)],0)
    print("cor",cor)
    e,b1=giz2(e,"Queremos","Inkfree.ttf",54,210,390,cor,cor,borda=0,esp=1,traco=1,suave=0.8,jitter=2,rot=4,sy=1.0,angulo_total=2,borda_ruido=0.1,fill_ruido=0.08)
    e,b2=giz2(e,"seu dinheiro!","Inkfree.ttf",50,245,446,cor,cor,borda=0,esp=1,traco=1,suave=0.8,jitter=2,rot=4,sy=1.0,angulo_total=3,borda_ruido=0.1,fill_ruido=0.08)
    print(b1,b2)
    salva(e,dst)
if __name__=="__main__": faz(sys.argv[1],sys.argv[2])
