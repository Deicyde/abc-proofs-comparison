import sys, os, re, collections
root='/private/tmp/claude-501/s/024038009962/scratchpad/alpoge-repo/projects/11-abc-roth-subspace-class-groups/src/'
imp_re = re.compile(r'^\s*(?:public\s+)?import\s+([\w.]+)', re.M)
def deps(mod):
    p = root + mod.replace('.','/') + '.lean'
    if not os.path.exists(p): return []
    return [m for m in imp_re.findall(open(p,encoding='utf-8').read()) if m.startswith(('P.','Q.'))]
def clos(start):
    seen=set(); st=[start]
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m); st.extend(deps(m))
    return seen
U=set()
for s in sys.argv[1:]: U|=clos(s)
c=collections.Counter('/'.join(m.split('.')[:2]) for m in U)
print(len(U))
for k,v in c.most_common(): print(v,k)
