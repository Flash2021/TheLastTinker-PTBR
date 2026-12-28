import UnityPy, os
from fontTools.ttLib import TTFont
G=r"C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors/the last tinker_Data/"
os.makedirs("analise/fontes",exist_ok=True)
for f,ids in [("sharedassets1.assets",[1446,1447]),("sharedassets2.assets",[34])]:
    env=UnityPy.load(G+f)
    for o in env.objects:
        if o.path_id in ids and o.type.name=="Font":
            d=o.read(); data=bytes(d.m_FontData)
            print(d.m_Name,len(data), {k:getattr(d,k,None) for k in ["m_FontSize","m_CharacterSpacing","m_ConvertCase","m_FontRenderingMode"]}, "chars", len(getattr(d,"m_CharacterRects",[]) or []))
            if data:
                p=f"analise/fontes/{d.m_Name}.ttf"; open(p,"wb").write(data)
                cm=TTFont(p).getBestCmap()
                print("  falta:",[c for c in "áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ" if ord(c) not in cm])
            else:
                cr=d.m_CharacterRects; print("  rects", len(cr), "falta:",[c for c in "ãõÃÕçÇ" if ord(c) not in [r.index for r in cr]])
