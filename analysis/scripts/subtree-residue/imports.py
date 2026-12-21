import os, re, sys, collections
SRC = sys.argv[1]
start = sys.argv[2]
def path_of(mod):
    return os.path.join(SRC, mod.replace('.', '/') + '.lean')
pat = re.compile(r'^\s*(?:public\s+)?import\s+([\w\.]+)', re.M)
seen = set(); stack = [start]
while stack:
    m = stack.pop()
    if m in seen: continue
    seen.add(m)
    p = path_of(m)
    if not os.path.exists(p): continue
    txt = open(p, encoding='utf-8').read()
    for im in pat.findall(txt):
        if im.startswith(('P.', 'Q.', 'Statements.')) and im not in seen:
            stack.append(im)
cnt = collections.Counter()
for m in seen:
    parts = m.split('.')
    if parts[0] == 'P' and len(parts) > 2:
        if parts[1] == 'Framework':
            cnt['P.Framework.' + parts[2] + ('.' + parts[3] if len(parts) > 4 else '')] += 1
        else:
            cnt['P.' + parts[1]] += 1
    else:
        cnt[parts[0] + '.' + (parts[1] if len(parts)>1 else '')] += 1
print(len(seen))
for k, v in sorted(cnt.items()):
    print(v, k)
