import UnityPy, glob, os, collections
G=r"C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors/the last tinker_Data/"
for f in sorted(glob.glob(G+"*.assets"))+[G+"mainData"]:
    env=UnityPy.load(f)
    for o in env.objects:
        if o.type.name=="Font":
            d=o.read(); print(os.path.basename(f),o.path_id,"Font",d.m_Name)
        elif o.type.name=="MonoBehaviour":
            try:
                t=o.read_typetree()
            except Exception: continue
            if "mFont" in t and "mAtlas" in t:
                n=len(t["mFont"].get("mSaved",[]))
                print(os.path.basename(f),o.path_id,"UIFont",t.get("m_Name"),n, t["mFont"].get("mSpriteName"), "replacement", t.get("mReplacement"),"dyn",t.get("mDynamicFont"))
