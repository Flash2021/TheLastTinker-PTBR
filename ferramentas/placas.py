# Ferramentas para refazer textos de placas/cartazes em estilo giz de cera
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FONTS="C:/Windows/Fonts/"
rng=np.random.default_rng(7)

def carrega(p): return np.array(Image.open(p).convert("RGBA")).astype(np.float32)
def salva(a,p): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(p)

def mascara_cor(img,box,fundo_box,thr=40,dil=4):
    """pixels dentro de box cuja cor difere da mediana do fundo (amostrada em fundo_box)"""
    x0,y0,x1,y1=box; fx0,fy0,fx1,fy1=fundo_box
    med=np.median(img[fy0:fy1,fx0:fx1,:3].reshape(-1,3),axis=0)
    m=np.zeros(img.shape[:2],np.uint8)
    d=np.linalg.norm(img[y0:y1,x0:x1,:3]-med,axis=2)
    m[y0:y1,x0:x1]=(d>thr).astype(np.uint8)*255
    if dil: m=cv2.dilate(m,np.ones((dil*2+1,dil*2+1),np.uint8))
    return m

def apaga(img,m,limpo_box,raio=9):
    """preenche a máscara: inpaint (baixa frequência) + textura copiada de região limpa"""
    rgb=img[:,:,:3].astype(np.uint8)
    base=cv2.inpaint(rgb,m,raio,cv2.INPAINT_TELEA).astype(np.float32)
    base=cv2.GaussianBlur(base,(0,0),3)*(m[...,None]>0)+base*(m[...,None]==0)
    x0,y0,x1,y1=limpo_box
    patch=img[y0:y1,x0:x1,:3]
    hp=patch-cv2.GaussianBlur(patch,(0,0),4)
    H,W=img.shape[:2]
    reps=(H//hp.shape[0]+2,W//hp.shape[1]+2,1)
    tile=np.tile(hp,reps)
    oy=rng.integers(0,hp.shape[0]); tile=tile[oy:oy+H,:W]
    sel=(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)/255.0)[...,None]
    out=img.copy()
    out[:,:,:3]=img[:,:,:3]*(1-sel)+(base+tile)*sel
    return out

def texto_mascara(txt,fonte,tam,largura_traco=0,esp=0,linhas_esp=1.0):
    f=ImageFont.truetype(FONTS+fonte,tam)
    linhas=txt.split("\n")
    # mede
    tmp=Image.new("L",(10,10)); d=ImageDraw.Draw(tmp)
    ws=[]; 
    for l in linhas:
        w=sum(d.textlength(c,font=f)+esp for c in l)-esp; ws.append(w)
    W=int(max(ws))+tam; H=int(len(linhas)*tam*linhas_esp)+tam
    im=Image.new("L",(W,H),0); d=ImageDraw.Draw(im)
    y=tam//2
    for l,w in zip(linhas,ws):
        x=(W-w)/2
        for c in l:
            d.text((x,y),c,font=f,fill=255,stroke_width=largura_traco,stroke_fill=255)
            x+=d.textlength(c,font=f)+esp
        y+=tam*linhas_esp
    a=np.array(im)
    ys,xs=np.where(a>0)
    return a[ys.min():ys.max()+1,xs.min():xs.max()+1]

def aspero(m,forca=1.5,escala=1.2):
    """deixa a borda irregular como giz"""
    m=m.astype(np.float32)/255
    n=rng.random(m.shape).astype(np.float32)
    n=cv2.GaussianBlur(n,(0,0),escala)
    b=cv2.GaussianBlur(m,(0,0),forca)
    return np.clip((b+ (n-0.5)*0.9 -0.5)*6+0.5,0,1)

def granulado(shape,vertical=True,forca=0.35):
    n=rng.random(shape).astype(np.float32)
    if vertical: n=cv2.GaussianBlur(n,(1,7),0)
    return 1-forca+forca*2*n

def giz(img,mask_letra,x,y,cor_fill,cor_borda=None,borda=0,angulo=0,alfa=1.0,grao=0.35):
    """aplica letras (máscara 0..255) com preenchimento e borda opcionais"""
    m=mask_letra
    if angulo:
        m=np.array(Image.fromarray(m).rotate(angulo,expand=True,resample=Image.BICUBIC))
    h,w=m.shape; H,W=img.shape[:2]
    out=img.copy()
    camadas=[]
    if borda and cor_borda is not None:
        mb=cv2.dilate(m,np.ones((borda*2+1,borda*2+1),np.uint8))
        camadas.append((aspero(mb),cor_borda))
    camadas.append((aspero(m),cor_fill))
    for a,cor in camadas:
        a=a*alfa*np.clip(granulado(a.shape,forca=grao),0,1.3)
        a=np.clip(a,0,1)[...,None]
        reg=out[y:y+h,x:x+w,:3]
        out[y:y+h,x:x+w,:3]=reg*(1-a)+np.array(cor,np.float32)*a
    return out

def cores_texto(img,m,claro=70,escuro=8):
    px=img[m>0][:,:3]
    lum=px.mean(1)
    return np.percentile(px[lum>=np.percentile(lum,50)],claro,axis=0), np.percentile(px[lum<=np.percentile(lum,30)],50,axis=0)

def apaga2(img,m,valido,limpo_box,sigma=18):
    """preenche a máscara com média ponderada só dos pixels válidos (fundo limpo) + textura"""
    v=(valido>0).astype(np.float32)*(m==0)
    num=cv2.GaussianBlur(img[:,:,:3]*v[...,None],(0,0),sigma)
    den=cv2.GaussianBlur(v,(0,0),sigma)[...,None]+1e-6
    base=num/den
    x0,y0,x1,y1=limpo_box
    patch=img[y0:y1,x0:x1,:3]
    hp=patch-cv2.GaussianBlur(patch,(0,0),4)
    H,W=img.shape[:2]
    tile=np.tile(hp,(H//hp.shape[0]+2,W//hp.shape[1]+2,1))
    oy=rng.integers(0,hp.shape[0]); tile=tile[oy:oy+H,:W]
    sel=(cv2.GaussianBlur(m.astype(np.float32),(0,0),2)/255.0)[...,None]
    out=img.copy()
    out[:,:,:3]=img[:,:,:3]*(1-sel)+(base+tile)*sel
    return out

def letra_mascara(c,fonte,tam,traco=0):
    f=ImageFont.truetype(FONTS+fonte,tam)
    im=Image.new("L",(tam*2,tam*2),0); d=ImageDraw.Draw(im)
    d.text((tam//2,tam//4),c,font=f,fill=255,stroke_width=traco,stroke_fill=255)
    a=np.array(im); ys,xs=np.where(a>0)
    if len(xs)==0: return None,int(d.textlength(c,font=f))
    return a[:,xs.min():xs.max()+1], xs.max()-xs.min()+1

def estrias(shape,forca,comp=9):
    n=rng.random(shape).astype(np.float32)
    n=cv2.GaussianBlur(n,(1,comp|1),0)
    n=(n-n.mean())/ (n.std()+1e-6)
    return n*forca

def giz2(img,texto,fonte,tam,cx,cy,cor_fill,cor_borda,borda=5,esp=6,jitter=6,rot=5,
         traco=0,angulo_total=0,borda_ruido=0.55,fill_ruido=0.18,espessura_vertical=False,sy=1.0,sombra=None,suave=1.5):
    """desenha texto letra a letra, com borda granulada, estrias de giz e letras tortas"""
    letras=[]; total=0
    for c in texto:
        if c==" ": letras.append((None,int(tam*0.35))); total+=int(tam*0.35)+esp; continue
        m,w=letra_mascara(c,fonte,tam,traco)
        r=rng.uniform(-rot,rot); dy=rng.uniform(-jitter,jitter)
        m=np.array(Image.fromarray(m).rotate(r,expand=True,resample=Image.BICUBIC))
        letras.append((m,w,dy)); total+=m.shape[1]+esp
    total-=esp
    Hc=tam*3; Wc=total+borda*4+20
    canvas=np.zeros((Hc,Wc),np.float32)
    x=borda*2+10
    for item in letras:
        if item[0] is None: x+=item[1]+esp; continue
        m,w,dy=item; h,ww=m.shape
        y=int(Hc/2-h/2+dy)
        canvas[y:y+h,x:x+ww]=np.maximum(canvas[y:y+h,x:x+ww],m.astype(np.float32))
        x+=ww+esp
    ys,xs=np.where(canvas>0); canvas=canvas[max(ys.min()-borda*2,0):ys.max()+borda*2,:]
    m8=canvas.astype(np.uint8)
    if sy!=1.0: m8=cv2.resize(m8,(m8.shape[1],int(m8.shape[0]*sy)),interpolation=cv2.INTER_CUBIC)
    if angulo_total:
        m8=np.array(Image.fromarray(m8).rotate(angulo_total,expand=True,resample=Image.BICUBIC))
    mb=cv2.dilate(m8,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(borda*2+1,borda*2+1)))
    if sombra:
        dx,dy=sombra; mb=np.roll(np.roll(m8,dy,0),dx,1)
    aB=aspero(mb,min(1.2,suave),1.0); aF=aspero(m8,suave,1.0)
    aB=np.clip(aB*(1+estrias(aB.shape,borda_ruido)),0,1)
    h,w=m8.shape; x0=int(cx-w/2); y0=int(cy-h/2)
    out=img.copy(); reg=out[y0:y0+h,x0:x0+w,:3]
    reg=reg*(1-aB[...,None])+np.array(cor_borda,np.float32)*aB[...,None]
    fcol=np.array(cor_fill,np.float32)[None,None,:]*(1+estrias(aF.shape,fill_ruido,15)[...,None])
    reg=reg*(1-aF[...,None])+fcol*aF[...,None]
    out[y0:y0+h,x0:x0+w,:3]=reg
    return out,(x0,y0,w,h)
