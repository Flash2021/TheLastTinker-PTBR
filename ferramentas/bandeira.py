# Troca a bandeira do Reino Unido (ui_menu_symbol_language_en_00) pela do Brasil, mantendo o recorte pincelado
import sys, os; sys.path.insert(0,os.path.dirname(__file__))
from placas import *
def brasil(w,h):
    s=4; W,H=w*s,h*s
    im=Image.new("RGB",(W,H),(46,140,72)); d=ImageDraw.Draw(im)
    mx,my=W*0.085,H*0.12
    d.polygon([(W/2,my),(W-mx,H/2),(W/2,H-my),(mx,H/2)],fill=(238,204,64))
    r=H*0.25; cx,cy=W/2,H/2
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(34,58,112))
    # faixa branca curva
    d.arc((cx-r*2.1,cy-r*0.55,cx+r*2.1,cy+r*3.6),start=233,end=307,fill=(236,226,196),width=int(r*0.22))
    # estrelinhas
    for (dx,dy) in [(-0.35,0.45),(0.1,0.6),(0.4,0.35),(-0.05,0.3),(0.25,0.75),(-0.5,0.2)]:
        x,y=cx+dx*r,cy+dy*r; d.ellipse((x-s,y-s,x+s,y+s),fill=(236,226,196))
    return np.array(im.resize((w,h),Image.LANCZOS)).astype(np.float32)
def troca(img,rect):
    x,y,w,h=rect
    reg=img[y:y+h,x:x+w].copy()
    a=reg[:,:,3]
    ys,xs=np.where(a>40); bx0,bx1,by0,by1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    lum=reg[:,:,:3].mean(2)
    # textura de pincel: variação horizontal fina do original, sem o desenho da bandeira
    hp=lum-cv2.GaussianBlur(lum,(0,0),2.0)
    streak=cv2.GaussianBlur(np.random.default_rng(3).random((h,w)).astype(np.float32),(9,1),0)
    streak=(streak-streak.mean())/streak.std()
    flag=np.zeros((h,w,3),np.float32)
    flag[by0:by1,bx0:bx1]=brasil(bx1-bx0,by1-by0)
    fator=1+0.10*streak[...,None]+0.0012*hp[...,None]
    flag=flag*fator
    out=img.copy()
    out[y:y+h,x:x+w,:3]=np.where(a[...,None]>0,flag,reg[:,:,:3])
    return out
if __name__=="__main__":
    src,dst=sys.argv[1],sys.argv[2]; rect=tuple(int(v) for v in sys.argv[3].split(","))
    img=carrega(src); salva(troca(img,rect),dst)
