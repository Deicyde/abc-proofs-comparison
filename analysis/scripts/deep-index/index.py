# Build declaration index: full name -> (file, line). Simple namespace tracking.
import os, re, sys, json
root = sys.argv[1]; out = sys.argv[2]
decl_re = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe|nonrec|public|meta)\s+)*(def|theorem|lemma|abbrev|structure|class|instance|inductive|opaque|axiom)\s+([^\s:({\[⦃]+)')
ns_re = re.compile(r'^\s*namespace\s+(\S+)')
sec_re = re.compile(r'^\s*section\b\s*(\S*)')
end_re = re.compile(r'^\s*end\b\s*(\S*)')
idx = {}
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith('.lean'): continue
        p = os.path.join(dp, f); rel = os.path.relpath(p, root)
        stack = []
        try:
            lines = open(p, encoding='utf-8', errors='replace').read().split('\n')
        except Exception: continue
        for i, line in enumerate(lines, 1):
            m = ns_re.match(line)
            if m: stack.append(('ns', m.group(1))); continue
            m = sec_re.match(line)
            if m and not line.strip().startswith('section_'): stack.append(('sec', m.group(1))); continue
            m = end_re.match(line)
            if m and stack:
                stack.pop(); continue
            m = decl_re.match(line)
            if m:
                name = m.group(2)
                if m.group(1) == 'instance' and name.startswith(':'): continue
                pref = '.'.join(x[1] for x in stack if x[0]=='ns')
                full = (pref + '.' + name) if pref else name
                if name.startswith('_root_.'): full = name[7:]
                idx.setdefault(full, []).append((rel, i, m.group(1)))
json.dump(idx, open(out,'w'))
print(len(idx))
