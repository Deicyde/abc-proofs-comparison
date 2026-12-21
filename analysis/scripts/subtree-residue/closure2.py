# Stricter declaration closure: resolve tokens using namespaces + opens of the file.
import json, sys, re, collections
idx = json.load(open('/private/tmp/claude-501/s/024038009962/scratchpad/myscripts/deep/idx11.json'))
root='/private/tmp/claude-501/s/024038009962/scratchpad/alpoge-repo/projects/11-abc-roth-subspace-class-groups/src/'
names = set(idx)
lastcomp = collections.defaultdict(list)
for k in idx: lastcomp[k.split('.')[-1]].append(k)
filecache = {}; ctxcache = {}
def lines_of(f):
    if f not in filecache: filecache[f] = open(root+f, encoding='utf-8').read().split('\n')
    return filecache[f]
def ctx(f):
    if f in ctxcache: return ctxcache[f]
    L = lines_of(f); nss=set(['']); opens=set()
    cur=[]
    for line in L:
        m = re.match(r'^\s*namespace\s+([\w\.]+)', line)
        if m:
            cur.append(m.group(1)); full='.'.join(cur)
            parts=full.split('.')
            for i in range(1,len(parts)+1): nss.add('.'.join(parts[:i]))
        m = re.match(r'^\s*end\s+([\w\.]+)\s*$', line)
        if m and cur: cur.pop()
        m = re.match(r'^\s*open\s+(?:scoped\s+)?(.*)$', line)
        if m:
            rest = m.group(1)
            # handle "open A (x y)" and "open A B"
            for grp in re.finditer(r'([\w\.]+)\s*(\(([^)]*)\))?', rest):
                base = grp.group(1)
                if base in ('in','hiding','renaming'): continue
                if grp.group(3):
                    for x in grp.group(3).split():
                        opens.add(base + '.' + x)
                else:
                    opens.add(base)
    ctxcache[f]=(nss,opens); return ctxcache[f]
start_re = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|public|meta)\s+)*(def|theorem|lemma|abbrev|structure|class|instance|inductive|opaque|axiom)\s|^(namespace|end|section)\b')
def body(f, l):
    L = lines_of(f); out=[L[l-1]]; j=l
    while j < len(L):
        if start_re.match(L[j]): break
        out.append(L[j]); j+=1
    return '\n'.join(out)
tok_re = re.compile(r"[A-Za-z_][A-Za-z0-9_'.₀-₉]*")
def resolve(tok, f, nss, opens):
    out=set()
    t = tok.rstrip('.')
    for ns in nss | opens:
        c = (ns + '.' + t) if ns else t
        if c in names: out.add(c)
    for o in opens:  # open X (y) form: o ends with .y
        if o.endswith('.'+t) and o in names: out.add(o)
    if not out and '.' in t:
        # dot-notation: try last component if unique-ish
        lc = t.split('.')[-1]
        c = lastcomp.get(lc, [])
        if 0 < len(c) <= 2: out |= set(c)
    return out
start = sys.argv[1]
seen = {}
q = collections.deque([(start,0,None)])
parent = {}
while q:
    n,d,par = q.popleft()
    if n in seen or n not in idx: continue
    seen[n]=d; parent[n]=par
    f,l,kind = idx[n][0]
    nss, opens = ctx(f)
    # also add the decl's own namespace prefixes
    parts = n.split('.')
    nss2 = set(nss) | {'.'.join(parts[:i]) for i in range(1,len(parts))}
    b = body(f,l)
    for t in set(tok_re.findall(b)):
        for c in resolve(t, f, nss2, opens):
            if c not in seen: q.append((c,d+1,n))
files = collections.Counter()
for n in seen: files[idx[n][0][0]]+=1
level = int(sys.argv[2]) if len(sys.argv)>2 else 3
dirs = collections.Counter('/'.join(f.split('/')[:level]) for f in files)
print('decls', len(seen), 'files', len(files))
for k,v in sorted(dirs.items()): print(v,k)
if len(sys.argv)>3:
    pat = sys.argv[3]
    for n in seen:
        f = idx[n][0][0]
        if pat in f: print(seen[n], n, f+':'+str(idx[n][0][1]))
if len(sys.argv)>4:
    shown=0
    for n in seen:
        f = idx[n][0][0]
        if sys.argv[4] in f and shown < 6:
            shown+=1
            path=[n]; x=n
            while parent.get(x): x=parent[x]; path.append(x)
            print('PATH:', ' <- '.join(path[:12]))
