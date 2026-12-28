# Extrai o roteiro (CSV *_loc) e a UI (en.txt) para texto/fonte/*.tsv
import glob, os, re
os.makedirs("texto/fonte",exist_ok=True)
def esc(s): return s.replace("\t","\\t")
tot=0; letras=0; ordem=[]
for f in sorted(glob.glob("analise/ta/*_loc.txt")):
    nome=os.path.basename(f)[:-4]
    L=open(f,encoding="utf-8",errors="surrogateescape").read().split("\n")
    out=["id\tfalante\ten\tde"]
    for l in L[1:]:
        c=l.rstrip("\r").split(";")
        if len(c)<4: continue
        if not c[0].strip():
            if c[1].strip(): out.append(f"#\t{c[1]}\t\t")
            continue
        out.append("\t".join(esc(x) for x in [c[0],c[1],c[2],c[3].encode("utf-8","surrogateescape").decode("utf-8","replace")]))
        tot+=1; letras+=len(c[2])
    open(f"texto/fonte/{nome}.tsv","w",encoding="utf-8").write("\n".join(out)+"\n")
ui=open(glob.glob("analise/ta2/*_353_en.txt")[0],encoding="utf-8").read().split("\n")
de=dict(re.match(r"(\S+) = ?(.*)",l.rstrip("\r")).groups() for l in open(glob.glob("analise/ta2/*_352_de.txt")[0],encoding="utf-8").read().split("\n") if " = " in l)
out=["id\ten\tde"]
for l in ui:
    l=l.rstrip("\r")
    m=re.match(r"(\S+) = ?(.*)",l)
    if m: out.append(f"{m[1]}\t{m[2]}\t{de.get(m[1],'')}"); tot+=1; letras+=len(m[2])
open("texto/fonte/_ui.tsv","w",encoding="utf-8").write("\n".join(out)+"\n")
print(tot,"linhas",letras,"letras")
