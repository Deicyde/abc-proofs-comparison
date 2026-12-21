# show declaration body: name [maxlines]
import json, sys, re
idx = json.load(open('/private/tmp/claude-501/s/024038009962/scratchpad/myscripts/deep/idx11.json'))
root='/private/tmp/claude-501/s/024038009962/scratchpad/alpoge-repo/projects/11-abc-roth-subspace-class-groups/src/'
q = sys.argv[1]; mx = int(sys.argv[2]) if len(sys.argv)>2 else 60
hits = [(k,v) for k,v in idx.items() if k == q or k.endswith('.'+q)]
start_re = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|public|meta)\s+)*(def|theorem|lemma|abbrev|structure|class|instance|inductive|opaque|axiom)\s|^(namespace|end|section|open|variable)\b')
for k,v in hits:
    for (f,l,kind) in v:
        lines = open(root+f, encoding='utf-8').read().split('\n')
        out=[lines[l-1]]
        j=l
        while j < len(lines) and len(out)<mx:
            if start_re.match(lines[j]) : break
            out.append(lines[j]); j+=1
        print(f"=== {k}  {f}:{l}")
        print('\n'.join(out))
