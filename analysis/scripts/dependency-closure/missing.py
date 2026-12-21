import os, re, sys
root, start = sys.argv[1], sys.argv[2]
imp_re = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w\.]+)', re.M)
seen=set(); stack=[start]; miss=set(); tot=0
while stack:
    m=stack.pop()
    if m in seen: continue
    seen.add(m)
    path=os.path.join(root,*m.split('.'))+'.lean'
    if not os.path.exists(path):
        if not m.startswith('Mathlib'): miss.add(m)
        continue
    txt=open(path,encoding='utf-8',errors='replace').read(); tot+=txt.count('\n')
    stack+=imp_re.findall(txt)
print("missing:", sorted(miss)); print("total lines:", tot)
