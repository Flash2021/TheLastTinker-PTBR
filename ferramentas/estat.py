import glob,os,collections
tot=collections.Counter(); emp=collections.Counter(); same=0; n=0; heads=set()
for f in glob.glob("analise/ta/*_loc.txt"):
    L=open(f,encoding="utf-8-sig").read().split("\n")
    heads.add(L[0].strip())
    for l in L[1:]:
        c=l.rstrip("\r").split(";")
        if len(c)<9 or not c[0].strip(): continue
        n+=1
        for i,k in enumerate(["en","de","it","fr","es","ja","sc"]):
            if not c[2+i].strip(): emp[k]+=1
        if c[2]==c[3]: same+=1
print(n,dict(emp),"en==de",same); print(heads)
