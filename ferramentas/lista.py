import UnityPy, sys, collections
G=r"C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors/the last tinker_Data/"
for f in sys.argv[1:]:
    env=UnityPy.load(G+f)
    c=collections.Counter(); ta=[]
    for o in env.objects:
        c[o.type.name]+=1
        if o.type.name=="TextAsset":
            d=o.read(); ta.append((d.m_Name,len(d.m_Script)))
    print(f,dict(c))
    for t in ta: print("  TA",t)
