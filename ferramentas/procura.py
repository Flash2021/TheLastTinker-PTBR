import UnityPy, glob, os, sys
G=r"C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors/the last tinker_Data/"
pat=sys.argv[1].encode()
for f in sorted(glob.glob(G+"*.assets"))+[G+"mainData"]:
    env=UnityPy.load(f)
    for o in env.objects:
        try: raw=o.get_raw_data()
        except Exception as e: continue
        if pat in raw:
            nm=""
            try:
                d=o.read(); nm=getattr(d,"m_Name","")
            except Exception: pass
            print(os.path.basename(f),o.path_id,o.type.name,nm,len(raw))
