# Preenche em texto/pt as linhas cujo inglês já foi traduzido em outro arquivo (mesmo texto exato).
import glob, os, sys
def le_fonte(n):
    d={}
    for l in open(f"texto/fonte/{n}.tsv",encoding="utf-8").read().split("\n")[1:]:
        c=l.split("\t")
        if len(c)>=3 and c[0]!="#": d[c[0]]=c[2]
    return d
def le_pt(n):
    p=f"texto/pt/{n}.tsv"; d={}
    if os.path.exists(p):
        for l in open(p,encoding="utf-8").read().split("\n"):
            if "\t" in l: k,v=l.split("\t",1); d[k]=v
    return d
nomes=[os.path.basename(f)[:-4] for f in sorted(glob.glob("texto/fonte/*.tsv"))]
mem={}
for n in nomes:
    f=le_fonte(n); p=le_pt(n)
    for k,v in p.items():
        if k in f: mem.setdefault(f[k],v)
falta=0
for n in nomes:
    f=le_fonte(n); p=le_pt(n); mud=False
    for k,en in f.items():
        if k not in p and en in mem: p[k]=mem[en]; mud=True
    if mud:
        open(f"texto/pt/{n}.tsv","w",encoding="utf-8").write("".join(f"{k}\t{p[k]}\n" for k in f if k in p))
    r=[k for k in f if k not in p]; falta+=len(r)
    if r and (p or len(sys.argv)>1): print(n,"faltam",len(r),"de",len(f))
print("total faltando",falta)
