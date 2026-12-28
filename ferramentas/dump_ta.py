import UnityPy, os
G=r"C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors/the last tinker_Data/"
os.makedirs("analise/ta",exist_ok=True)
env=UnityPy.load(G+"resources.assets")
for o in env.objects:
    if o.type.name=="TextAsset":
        d=o.read()
        b=d.m_Script.encode("utf-8","surrogateescape") if isinstance(d.m_Script,str) else d.m_Script
        open("analise/ta/"+d.m_Name+".txt","wb").write(b)
