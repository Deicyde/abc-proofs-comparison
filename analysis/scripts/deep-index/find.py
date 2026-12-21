import json, sys
idx = json.load(open('/private/tmp/claude-501/s/024038009962/scratchpad/myscripts/deep/idx11.json'))
for q in sys.argv[1:]:
    hits = [(k,v) for k,v in idx.items() if k == q or k.endswith('.'+q)]
    if not hits: print(q, 'NOT FOUND')
    for k,v in hits:
        for (f,l,kind) in v: print(f"{kind} {k}  {f}:{l}")
