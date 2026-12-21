import os, re, sys, collections
root = sys.argv[1]   # src root
start = sys.argv[2]  # module name
pref = int(sys.argv[3]) if len(sys.argv) > 3 else 2
imp_re = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w\.]+)', re.M)
seen = set(); stack = [start]; missing = set()
while stack:
    m = stack.pop()
    if m in seen: continue
    path = os.path.join(root, *m.split('.')) + '.lean'
    if not os.path.exists(path):
        missing.add(m.split('.')[0]); continue
    seen.add(m)
    txt = open(path, encoding='utf-8', errors='replace').read()
    for im in imp_re.findall(txt):
        stack.append(im)
cnt = collections.Counter('.'.join(x.split('.')[:pref]) for x in seen)
print("modules in closure:", len(seen), "external roots:", sorted(missing))
for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]):
    print(f"{v:6d} {k}")
