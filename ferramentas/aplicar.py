# Grava a tradução PT-BR (slot EN) nos arquivos do jogo.
# Uso: python ferramentas/aplicar.py [pasta_origem] [pasta_destino]
#   origem  = pasta com os originais (padrão: backup/)
#   destino = pasta de saída (padrão: saida/)
import UnityPy, os, sys, re, struct, glob
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIG=sys.argv[1] if len(sys.argv)>1 else os.path.join(RAIZ,"backup")
DEST=sys.argv[2] if len(sys.argv)>2 else os.path.join(RAIZ,"saida")
os.makedirs(DEST,exist_ok=True)
T=lambda *p: os.path.join(RAIZ,"texto",*p)

def le_pt(nome):
    d={}
    for l in open(T("pt",nome+".tsv"),encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k,v=l.split("\t",1); d[k]=v
    return d

def le_creditos():
    d={}
    for l in open(T("pt","_creditos.tsv"),encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k,v=l.split("\t",1); d[k]=v
    return d

def troca_csv(txt,pt,nome):
    linhas=txt.split("\n"); n=0
    for i,l in enumerate(linhas):
        cr=l.endswith("\r"); s=l[:-1] if cr else l
        c=s.split(";")
        if len(c)>=4 and c[0].strip() and i>0:
            if c[0] not in pt: raise SystemExit(f"falta {nome} {c[0]}")
            v=pt[c[0]]
            if ";" in v: raise SystemExit(f"';' em {nome} {c[0]}")
            c[2]=v; n+=1
            linhas[i]=";".join(c)+("\r" if cr else "")
    return "\n".join(linhas),n

def troca_creditos(txt,cr):
    out=[]
    for l in txt.split("\n"):
        r=l.endswith("\r"); s=l[:-1] if r else l
        if s in cr: s=cr[s]
        else:
            for k,v in cr.items():
                if s.startswith(k) and len(k)>30: s=v+s[len(k):]; break
        out.append(s+("\r" if r else ""))
    return "\n".join(out)

def salva(env,nome):
    f=list(env.files.values())[0]
    open(os.path.join(DEST,nome),"wb").write(f.save())

# 1) roteiro + créditos (resources.assets)
env=UnityPy.load(os.path.join(ORIG,"resources.assets")); cr=le_creditos(); tot=0
for o in env.objects:
    if o.type.name!="TextAsset": continue
    d=o.read(); nm=d.m_Name
    if nm.endswith("_loc"):
        d.m_Script,n=troca_csv(d.m_Script,le_pt(nm),nm); tot+=n; d.save()
    elif nm in ("credits","credits_soedesco"):
        d.m_Script=troca_creditos(d.m_Script,cr); d.save()
salva(env,"resources.assets"); print("roteiro:",tot,"falas")

# 2) interface (sharedassets0: TextAssets de idioma)
ui=le_pt("_ui"); env=UnityPy.load(os.path.join(ORIG,"sharedassets0.assets"))
for o in env.objects:
    if o.type.name!="TextAsset": continue
    d=o.read()
    if d.m_Name not in ("en","de","fr","it","es","ja","sc"): continue
    out=[]; n=0
    for l in d.m_Script.split("\n"):
        r=l.endswith("\r"); s=l[:-1] if r else l
        m=re.match(r"(\S+) = ?(.*)",s)
        if m and (d.m_Name=="en" or m[1]=="en"):
            s=f"{m[1]} = {ui[m[1]]}"; n+=1
        out.append(s+("\r" if r else ""))
    d.m_Script="\n".join(out); d.save(); print("ui",d.m_Name,n)
salva(env,"sharedassets0.assets")

# 3) textos fixos nas cenas (MonoBehaviour)
ext={}
for l in open(T("pt","_extras_cenas.tsv"),encoding="utf-8").read().split("\n")[1:]:
    c=l.split("\t")
    if len(c)==5: ext.setdefault(c[0],[]).append((int(c[1]),int(c[2]),c[3],c[4]))
for arq,lst in ext.items():
    env=UnityPy.load(os.path.join(ORIG,arq)); feitos=0
    por={pid:[] for pid,_,_,_ in lst}
    for pid,off,en,pt in lst: por[pid].append((off,en,pt))
    for o in env.objects:
        if o.path_id in por:
            raw=bytearray(o.get_raw_data())
            for off,en,pt in sorted(por[o.path_id],reverse=True):
                L=struct.unpack_from("<i",raw,off)[0]
                antes=bytes(raw[off+4:off+4+L]).decode("utf-8")
                if antes!=en: raise SystemExit(f"{arq} {o.path_id}: esperado {en!r}, achado {antes!r}")
                b=pt.encode("utf-8"); pad=(-len(b))%4
                raw[off:off+4+((L+3)&~3)]=struct.pack("<i",len(b))+b+b"\0"*pad
                feitos+=1
            o.set_raw_data(bytes(raw))
    salva(env,arq); print("cena",arq,feitos)
