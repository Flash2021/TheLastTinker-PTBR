# Confere marcas e quebras entre original e PT; procura sobras em inglês e formas PT-PT
import glob, os, re, collections
tag=re.compile(r"<[^>]*>|\{\d\}")
prob=0; letras=0
pt_pt=re.compile(r"\b(tu|teu|tua|vós|convosco|estás|és|fazes|queres|podes|sabes|tens|vais|dá-me|diz-me|deixa-me|ajuda-me)\b",re.I)
for f in sorted(glob.glob("texto/fonte/*.tsv")):
    n=os.path.basename(f)
    src={}
    for l in open(f,encoding="utf-8").read().split("\n")[1:]:
        c=l.split("\t")
        if len(c)>=3 and c[0]!="#": src[c[0]]=c[2]
    pt={}
    for l in open("texto/pt/"+n,encoding="utf-8").read().split("\n"):
        if "\t" in l: k,v=l.split("\t",1); pt[k]=v
    for k,en in src.items():
        p=pt.get(k)
        if p is None: print("FALTA",n,k); prob+=1; continue
        letras+=len(p)
        if collections.Counter(tag.findall(en))!=collections.Counter(tag.findall(p)):
            print("TAG",n,k,tag.findall(en),tag.findall(p)); prob+=1
        if en.startswith(" ")!=p.startswith(" ") or en.endswith(" ")!=p.endswith(" "):
            print("ESPACO",n,k,repr(en[-3:]),repr(p[-3:]))
        if pt_pt.search(p): print("PTPT?",n,k,p[:80])
        if p==en and len(en)>3 and not re.fullmatch(r"[A-Za-z.!? zZ\-]*",en)==None and n!="_ui.tsv": pass
    for k in pt:
        if k not in src: print("SOBRA",n,k)
print("problemas",prob,"letras PT",letras)
