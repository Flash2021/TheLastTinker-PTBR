import UnityPy, glob, os
G=r"C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors/the last tinker_Data/"
out=[]
for f in sorted(glob.glob(G+"*.assets"))+[G+"mainData"]+sorted(glob.glob(G+"level*")):
    if f.endswith(".resS"): continue
    env=UnityPy.load(f)
    for o in env.objects:
        if o.type.name=="Texture2D":
            try: d=o.read(); out.append(f"{os.path.basename(f)}\t{o.path_id}\t{d.m_Name}\t{d.m_Width}x{d.m_Height}\t{d.m_TextureFormat}")
            except Exception as e: out.append(f"{os.path.basename(f)}\t{o.path_id}\tERRO {e}")
open("analise/texturas.tsv","w",encoding="utf-8").write("\n".join(out)+"\n"); print(len(out))
