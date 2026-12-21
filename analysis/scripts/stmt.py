import sys, re
def blocks(text):
    lines = text.split('\n'); out = {}; i = 0
    while i < len(lines):
        m = re.match(r'^(def|abbrev|structure)\s+([^\s:({\[]+)', lines[i])
        if m:
            j = i + 1
            while j < len(lines) and lines[j].strip() != '' and not re.match(r'^(def|abbrev|theorem|structure|end|namespace|section|open|variable|noncomputable|@\[)', lines[j]):
                j += 1
            out.setdefault(m.group(2).split('.')[-1], '\n'.join(lines[i:j])); i = j
        else:
            i += 1
    return out
for path in sys.argv[2:]:
    t = open(path, encoding='utf-8').read(); b = blocks(t); depth = int(sys.argv[1])
    print('=' * 20, path.split('/')[-1])
    todo = ['Statement']; seen = set(); lvl = 0
    while todo and lvl <= depth:
        nxt = []
        for name in todo:
            if name in seen or name not in b: continue
            seen.add(name); blk = b[name]
            print(blk[:1500]); print('--')
            for tok in set(re.findall(r'[A-Za-z_][A-Za-z0-9_\']*', blk.split(':=', 1)[-1])):
                if tok in b and tok not in seen and (tok[0].isupper() or 'Bound' in tok or 'bound' in tok): nxt.append(tok)
        todo = nxt; lvl += 1
