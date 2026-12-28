# Placa WELCOME azul (sharedassets42 #47) -> BEM-VINDO
import sys, os; sys.path.insert(0,os.path.dirname(__file__))
from placas import *
def faz(src,dst):
    img=carrega(src)
    x0,y0,x1,y1=(50,470,950,675)
    br=img[:,:,2]-img[:,:,0]
    m=np.zeros(img.shape[:2],np.uint8)
    m[y0:y1,x0:x1]=(br[y0:y1,x0:x1]>-95).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    m=cv2.dilate(m,np.ones((9,9),np.uint8))
    valido=(br<-105)&(img[:,:,1]>80)
    e=apaga2(img,m,valido.astype(np.uint8),(100,720,900,830),sigma=14)
    out,bb=giz2(e,"BEM-VINDO","comicbd.ttf",104,497,566,(96,155,182),(33,73,99),borda=7,esp=8,jitter=9,rot=6,sy=1.3)
    for (px,py) in [(80,520),(925,605)]:
        cv2.circle(out,(px,py),9,(33.,73.,99.,255.),-1)
    salva(out,dst)
if __name__=="__main__":
    faz(sys.argv[1],sys.argv[2])
