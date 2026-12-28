import UnityPy, glob, os
G=r"C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors/the last tinker_Data/"
os.makedirs("analise/ta2",exist_ok=True)
for f in sorted(glob.glob(G+"*.assets")):
    env=UnityPy.load(f)
    for o in env.objects:
        if o.type.name=="TextAsset":
            d=o.read(); s=d.m_Script
            b=s.encode("utf-8","surrogateescape") if isinstance(s,str) else bytes(s)
            print(os.path.basename(f),o.path_id,d.m_Name,len(b))
            if "resources" not in f: open(f"analise/ta2/{os.path.basename(f)}_{o.path_id}_{d.m_Name}.txt","wb").write(b)
