# exporta texturas (arquivo path_id ...) para analise/tex
import UnityPy, sys, os
G=r"C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors/the last tinker_Data/"
os.makedirs("analise/tex",exist_ok=True)
pedidos={}
for l in open(sys.argv[1],encoding="utf-8"):
    c=l.rstrip("\n").split("\t")
    if len(c)>=3: pedidos.setdefault(c[0],set()).add(int(c[1]))
for f,ids in pedidos.items():
    env=UnityPy.load(G+f)
    for o in env.objects:
        if o.path_id in ids:
            d=o.read()
            try: d.image.save(f"analise/tex/{f}_{o.path_id}_{d.m_Name}.png")
            except Exception as e: print("erro",f,o.path_id,e)
