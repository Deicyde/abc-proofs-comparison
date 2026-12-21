import sys, os, re, collections
root, start, target = sys.argv[1], sys.argv[2], sys.argv[3]
def imps(m):
    p=os.path.join(root, m.replace('.','/')+'.lean')
    if not os.path.exists(p): return []
    return [mm.group(1) for line in open(p,encoding='utf-8') for mm in [re.match(r'import\s+(\S+)', line)] if mm]
par={start:None}; q=collections.deque([start])
while q:
    m=q.popleft()
    if re.search(target, m):
        path=[]
        while m: path.append(m); m=par[m]
        print(' <- '.join(path)); break
    for n in imps(m):
        if n not in par: par[n]=m; q.append(n)
