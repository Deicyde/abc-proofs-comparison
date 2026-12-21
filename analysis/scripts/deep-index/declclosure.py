# Approximate declaration-level dependency closure.
# usage: declclosure.py <fullname> [maxdepth] ; prints files and counts by directory
import json, sys, re, os, collections
idx = json.load(open('/private/tmp/claude-501/s/024038009962/scratchpad/myscripts/deep/idx11.json'))
root='/private/tmp/claude-501/s/024038009962/scratchpad/alpoge-repo/projects/11-abc-roth-subspace-class-groups/src/'
# short-name -> list of full names
short = collections.defaultdict(list)
for k in idx: 
    parts = k.split('.')
    for i in range(len(parts)):
        short['.'.join(parts[i:])].append(k)
filecache = {}
def lines_of(f):
    if f not in filecache: filecache[f] = open(root+f, encoding='utf-8').read().split('\n')
    return filecache[f]
start_re = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|public|meta)\s+)*(def|theorem|lemma|abbrev|structure|class|instance|inductive|opaque|axiom)\s|^(namespace|end|section)\b')
def body(f, l):
    L = lines_of(f); out=[L[l-1]]; j=l
    while j < len(L):
        if start_re.match(L[j]): break
        out.append(L[j]); j+=1
    return '\n'.join(out)
tok_re = re.compile(r"[A-Za-z_][A-Za-z0-9_'.]*")
def resolve(tok, f):
    # prefer same-file / exact
    cands = short.get(tok, [])
    if not cands: return []
    if len(cands) <= 3: return cands
    same = [c for c in cands if any(x[0]==f for x in idx[c])]
    return same if same else []
start = sys.argv[1]; maxd = int(sys.argv[2]) if len(sys.argv)>2 else 999
seen = {}
q = collections.deque([(n,0) for n in short.get(start,[]) if n==start or n.endswith('.'+start)][:1])
while q:
    n,d = q.popleft()
    if n in seen: continue
    seen[n]=d
    if d>=maxd: continue
    for (f,l,kind) in idx[n][:1]:
        b = body(f,l)
        for t in set(tok_re.findall(b)):
            for c in resolve(t, f):
                if c not in seen: q.append((c,d+1))
files = collections.Counter()
for n in seen:
    f = idx[n][0][0]; files[f]+=1
dirs = collections.Counter('/'.join(f.split('/')[:3]) for f in files)
print('decls', len(seen), 'files', len(files))
for k,v in dirs.most_common(60): print(v,k)
if len(sys.argv)>3:
    for n in sorted(seen, key=lambda x: seen[x]):
        print(seen[n], n, idx[n][0][0]+':'+str(idx[n][0][1]))
