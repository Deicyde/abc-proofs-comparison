import os, re, sys, json
root = sys.argv[1]  # lean dir
start = sys.argv[2:]
imp_re = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w\.]+)', re.M)
seen = {}
missing = set()
stack = list(start)
while stack:
    m = stack.pop()
    if m in seen or m in missing: continue
    if not m.startswith('OAI') and not m.startswith('ComparatorChallenges'):
        continue
    path = os.path.join(root, *m.split('.')) + '.lean'
    if not os.path.exists(path):
        missing.add(m); continue
    txt = open(path, encoding='utf-8').read()
    imps = imp_re.findall(txt)
    seen[m] = (imps, txt.count('\n'))
    for i in imps: stack.append(i)
out = {'present': sorted(seen), 'missing': sorted(missing), 'lines': sum(v[1] for v in seen.values())}
print(json.dumps(out, indent=0))
