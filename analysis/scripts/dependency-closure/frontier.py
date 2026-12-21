import os, re, sys, collections
root, start = sys.argv[1], sys.argv[2]
targets = sys.argv[3].split(',')
imp_re = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w\.]+)', re.M)
seen=set(); stack=[start]; imports={}
while stack:
    m=stack.pop()
    if m in seen: continue
    seen.add(m)
    path=os.path.join(root,*m.split('.'))+'.lean'
    if not os.path.exists(path): imports[m]=[]; continue
    ims=imp_re.findall(open(path,encoding='utf-8',errors='replace').read())
    imports[m]=ims; stack+=ims
for t in targets:
    print("== importers (outside target tree) of", t)
    c=collections.Counter()
    for m,ims in imports.items():
        if m.startswith(t) : continue
        for im in ims:
            if im.startswith(t):
                print("  ", m, "->", im)
