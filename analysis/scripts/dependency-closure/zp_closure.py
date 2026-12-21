import os, re, sys, collections
root = sys.argv[1]
entries = sys.argv[2:]
imp_re = re.compile(r'^\s*(?:public\s+)?import\s+(\S+)', re.M)
def path_of(mod):
    return os.path.join(root, *mod.split('.')) + '.lean'
seen = set(); stack = list(entries)
while stack:
    m = stack.pop()
    if m in seen: continue
    seen.add(m)
    p = path_of(m)
    if not os.path.exists(p): continue
    with open(p, encoding='utf-8', errors='replace') as f:
        txt = f.read(20000)
    for im in imp_re.findall(txt):
        if im.startswith('Mathlib') or im.startswith('Init') or im.startswith('Lean') or im.startswith('Std') or im.startswith('Batteries') or im.startswith('Aesop') or im.startswith('Qq') or im.startswith('ProofWidgets') or im.startswith('Plausible') or im.startswith('LeanSearchClient') or im.startswith('ImportGraph'):
            continue
        stack.append(im)
cnt = collections.Counter()
for m in seen:
    if os.path.exists(path_of(m)):
        parts = m.split('.')
        cnt['.'.join(parts[:2])] += 1
tot = sum(cnt.values())
print("total local modules in closure:", tot)
for k, v in cnt.most_common():
    print(f"{v:6d} {k}")
