import sys, os, re, collections
root, start = sys.argv[1], sys.argv[2]
depth = int(sys.argv[3]) if len(sys.argv)>3 else 3
seen=set(); stack=[start]
while stack:
    m=stack.pop()
    if m in seen: continue
    p=os.path.join(root, m.replace('.','/')+'.lean')
    if not os.path.exists(p): continue
    seen.add(m)
    for line in open(p, encoding='utf-8'):
        mm=re.match(r'\s*(?:public\s+)?(?:meta\s+)?import\s+(\S+)', line)
        if mm: stack.append(mm.group(1))
c=collections.Counter('.'.join(m.split('.')[:depth]) for m in seen)
print(len(seen))
for k,v in sorted(c.items(), key=lambda x:-x[1])[:40]: print(v,k)
