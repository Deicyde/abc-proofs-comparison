import sys, os, re, collections
root='/private/tmp/claude-501/s/024038009962/scratchpad/alpoge-repo/projects/11-abc-roth-subspace-class-groups/src/'
imp_re = re.compile(r'^\s*(?:public\s+)?import\s+([\w.]+)', re.M)
def deps(mod):
    p = root + mod.replace('.','/') + '.lean'
    if not os.path.exists(p): return []
    return [m for m in imp_re.findall(open(p,encoding='utf-8').read()) if m.startswith(('P.','Q.'))]
start = sys.argv[1]
seen=set(); st=[start]
while st:
    m=st.pop()
    if m in seen: continue
    seen.add(m); st.extend(deps(m))
c=collections.Counter('/'.join(m.split('.')[:3]) for m in seen)
print(len(seen))
for k,v in c.most_common(int(sys.argv[2]) if len(sys.argv)>2 else 80): print(v,k)
