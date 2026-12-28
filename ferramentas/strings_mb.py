# Lista strings serializadas (int32 tamanho + UTF-8, alinhado a 4) dentro de MonoBehaviours de todas as cenas/assets
import UnityPy, glob, os, struct, re, json, sys
G=r"C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors/the last tinker_Data/"
def strings(raw):
    i=0; n=len(raw); out=[]
    while i+4<=n:
        L=struct.unpack_from("<i",raw,i)[0]
        if 3<=L<=2000 and i+4+L<=n:
            b=raw[i+4:i+4+L]
            try: s=b.decode("utf-8")
            except: i+=4; continue
            if all(c.isprintable() or c in "\n\r\t" for c in s):
                out.append((i,s)); i+=4+((L+3)&~3); continue
        i+=4
    return out
res=[]
arqs=sorted(glob.glob(G+"level*"))+sorted(glob.glob(G+"*.assets"))+[G+"mainData"]
for f in arqs:
    if f.endswith(".resS"): continue
    env=UnityPy.load(f)
    for o in env.objects:
        if o.type.name!="MonoBehaviour": continue
        raw=o.get_raw_data()
        for off,s in strings(raw):
            if re.search(r"[A-Za-z]{2,}[ !?.]",s) and re.search(r"[a-z]",s):
                res.append([os.path.basename(f),o.path_id,off,s])
json.dump(res,open("analise/strings_mb.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
print(len(res))
