# Relê os arquivos gravados em saida/ e confere com texto/pt
import UnityPy, os, sys, glob, struct
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=sys.argv[1] if len(sys.argv)>1 else os.path.join(RAIZ,"saida")
def le_pt(n): return dict(l.split("\t",1) for l in open(os.path.join(RAIZ,"texto","pt",n+".tsv"),encoding="utf-8").read().split("\n") if "\t" in l)
err=0; ok=0
env=UnityPy.load(os.path.join(S,"resources.assets"))
for o in env.objects:
    if o.type.name=="TextAsset":
        d=o.read()
        if d.m_Name.endswith("_loc"):
            pt=le_pt(d.m_Name)
            for l in d.m_Script.split("\n")[1:]:
                c=l.rstrip("\r").split(";")
                if len(c)>=4 and c[0].strip():
                    if c[2]!=pt[c[0]]: err+=1; print("dif",d.m_Name,c[0])
                    else: ok+=1
        if d.m_Name=="credits": print(d.m_Script[:200].replace("\n","|"))
ui=le_pt("_ui"); env=UnityPy.load(os.path.join(S,"sharedassets0.assets"))
for o in env.objects:
    if o.type.name=="TextAsset" and o.read().m_Name=="en":
        for l in o.read().m_Script.split("\n"):
            if " = " in l:
                k,v=l.rstrip("\r").split(" = ",1)
                if ui.get(k)!=v: err+=1; print("ui dif",k)
                else: ok+=1
print("ok",ok,"erros",err)
