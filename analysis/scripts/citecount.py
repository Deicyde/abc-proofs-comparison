import re, sys, glob, os
d = sys.argv[1]
bib = open(os.path.join(d, 'references.bib'), encoding='utf-8').read()
keys = re.findall(r'@\w+\{([^,]+),', bib)
tex = ''
for f in sorted(glob.glob(os.path.join(d, '*.tex'))):
    tex += open(f, encoding='utf-8', errors='replace').read()
cites = re.findall(r'\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}', tex)
cnt = {k: 0 for k in keys}
for c in cites:
    for k in c.split(','):
        k = k.strip()
        if k in cnt: cnt[k] += 1
print(len(keys), 'entries')
print(' '.join(f'{k}={v}' for k, v in cnt.items()))
