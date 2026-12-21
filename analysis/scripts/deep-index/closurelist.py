import os, re, sys
root = sys.argv[1]; start = sys.argv[2]
imp_re = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w\.]+)', re.M)
seen=set(); stack=[start]
while stack:
    m=stack.pop()
    if m in seen: continue
    p=os.path.join(root,*m.split('.'))+'.lean'
    if not os.path.exists(p): continue
    seen.add(m)
    for im in imp_re.findall(open(p,encoding='utf-8',errors='replace').read()): stack.append(im)
for m in sorted(seen): print(os.path.join(root,*m.split('.'))+'.lean')
