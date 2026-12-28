# Grava as imagens traduzidas (placas + bandeira) nos assets.
# Uso: python aplicar_imagens.py   (lê de saida/ se o arquivo já existir lá, senão de backup/; grava em saida/)
import sys, os, tempfile, shutil
sys.path.insert(0,os.path.dirname(__file__))
import UnityPy
from PIL import Image
import placa_welcome, placa_corrida, placa_keep_unite, placa_money, placa_june, bandeira
from placas import carrega, salva
R=os.path.join(os.path.dirname(__file__),"..")
def band(rect):
    return lambda s,d: salva(bandeira.troca(carrega(s),rect),d)
TRABALHO={
 "sharedassets42.assets":{47:placa_welcome.faz, 39:lambda s,d: placa_corrida.faz(s,d,"azul")},
 "sharedassets3.assets":{281:lambda s,d: placa_corrida.faz(s,d,"vermelha"), 278:placa_keep_unite.unite},
 "sharedassets22.assets":{99:placa_keep_unite.keep2},
 "sharedassets1.assets":{271:placa_money.faz, 334:placa_june.faz},
 "sharedassets0.assets":{146:band((1886,730,83,70))},
 "resources.assets":{44:band((2152,171,83,70)), 99:band((1198,9,83,70))},
}
from UnityPy.export import Texture2DConverter
import numpy as np
def comprime(img,fmt,tem_mip,orig_img,orig_dados):
    """DXT com cadeia completa de mipmaps até 1x1 (como o Unity 4 espera).
    Só os blocos 4x4 que mudaram em relação ao original são recomprimidos; o resto fica byte a byte igual."""
    bs={10:8,12:16}[fmt]
    w,h=img.size; dados=b""; pos=0; nivel_n,nivel_o=img,orig_img
    while True:
        bw,bh=max(4,w),max(4,h)
        n=nivel_n if (bw,bh)==nivel_n.size else nivel_n.resize((bw,bh),Image.Resampling.BICUBIC)
        o=nivel_o if (bw,bh)==nivel_o.size else nivel_o.resize((bw,bh),Image.Resampling.BICUBIC)
        novo=Texture2DConverter.image_to_texture2d(n,fmt)[0]
        tam=len(novo); velho=orig_dados[pos:pos+tam]; pos+=tam
        # máscara de blocos mudados, na orientação dos dados (de baixo para cima)
        dif=(np.array(n,np.int16)!=np.array(o,np.int16)).any(2)[::-1]
        nbx,nby=(bw+3)//4,(bh+3)//4
        dif=np.pad(dif,((0,nby*4-bh),(0,nbx*4-bw)))
        mud=dif.reshape(nby,4,nbx,4).any((1,3)).ravel()
        out=bytearray(velho)
        for k in np.nonzero(mud)[0]: out[k*bs:(k+1)*bs]=novo[k*bs:(k+1)*bs]
        dados+=bytes(out)
        if not tem_mip or (w==1 and h==1): break
        w,h=max(1,w//2),max(1,h//2)
        nivel_n=img.resize((w,h),Image.Resampling.LANCZOS); nivel_o=orig_img.resize((w,h),Image.Resampling.LANCZOS)
    assert pos==len(orig_dados),(pos,len(orig_dados))
    return dados
tmp=tempfile.mkdtemp()
os.makedirs(os.path.join(R,"imagens","pt"),exist_ok=True); os.makedirs(os.path.join(R,"imagens","original"),exist_ok=True)
for arq,itens in TRABALHO.items():
    src=os.path.join(R,"saida",arq)
    if not os.path.exists(src): src=os.path.join(R,"backup",arq)
    env=UnityPy.load(src)
    for o in env.objects:
        if o.path_id in itens and o.type.name=="Texture2D":
            t=o.read()
            nome=f"{arq}_{o.path_id}_{t.m_Name}"
            orig=os.path.join(R,"imagens","original",nome+".png")
            # sempre parte da textura ORIGINAL do backup (para poder rodar de novo)
            if not os.path.exists(orig): t.image.save(orig)
            novo=os.path.join(R,"imagens","pt",nome+".png")
            itens[o.path_id](orig,novo)
            tem_mip=bool(t.m_MipMap); tam0=len(t.image_data)
            t.image_data=comprime(Image.open(novo).convert("RGBA"),t.m_TextureFormat,tem_mip,Image.open(orig).convert("RGBA"),bytes(t.image_data))
            t.m_CompleteImageSize=len(t.image_data)
            assert len(t.image_data)==tam0,(len(t.image_data),tam0)
            t.save()
            print(arq,o.path_id,t.m_Name,"fmt",t.m_TextureFormat,"mip",tem_mip,"bytes",tam0)
    dst=os.path.join(R,"saida",arq)
    out=os.path.join(tmp,arq)
    with open(out,"wb") as f: f.write(list(env.files.values())[0].save())
    shutil.move(out,dst)
    print("gravado",dst)
