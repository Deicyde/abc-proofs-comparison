import re, sys, os, json
def clean(s):
    s = re.sub(r'%.*', '', s)
    # href{url}{text} -> text <url>
    def href(m):
        return m.group(2) + ' <' + m.group(1) + '>'
    for _ in range(3):
        s = re.sub(r'\\href\{([^{}]*)\}\{((?:[^{}]|\{[^{}]*\})*)\}', href, s)
    s = re.sub(r'\\url\{([^{}]*)\}', r'<\1>', s)
    s = re.sub(r'\\textcolor\[rgb\]\{[^}]*\}', '', s)
    s = re.sub(r'\\fontsize\{[^}]*\}\{[^}]*\}\\selectfont', '', s)
    s = re.sub(r'\\(emph|textbf|textit|texttt|mbox|textsc)\b', '', s)
    s = re.sub(r'\\raggedright|\\par\b|\\newblock', '', s)
    s = s.replace('~', ' ').replace('--', '-')
    s = re.sub(r'[{}]', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s
def main(path, outpath):
    t = open(path, encoding='utf-8', errors='replace').read()
    m = re.search(r'\\begin\{thebibliography\}.*?\\end\{thebibliography\}', t, re.S)
    if not m:
        print('NO BIB', path); return
    bib = m.group(0)
    body = t[:m.start()] + t[m.end():]
    items = re.split(r'\\bibitem', bib)[1:]
    # cites
    counts = {}
    firstline = {}
    lines = body.split('\n')
    # section tracking
    sec = 'preamble'
    for i, ln in enumerate(lines):
        ms = re.search(r'\\(part|section)\*?\{([^}]*)', ln)
        if ms: sec = ms.group(2)[:50]
        for c in re.finditer(r'\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}', ln):
            for k in c.group(1).split(','):
                k = k.strip()
                counts[k] = counts.get(k, 0) + 1
                firstline.setdefault(k, []).append(sec)
    out = []
    for it in items:
        mm = re.match(r'\s*(?:\[([^\]]*)\])?\{([^}]*)\}(.*)', it, re.S)
        if not mm: continue
        label, key, txt = mm.group(1), mm.group(2), mm.group(3)
        txt = txt.replace('\\end{thebibliography}', '')
        secs = firstline.get(key, [])
        # unique sections preserving order, up to 4
        us = []
        for s in secs:
            if s not in us: us.append(s)
        out.append('[%s] (cited %d; in: %s) %s' % (key, counts.get(key, 0), ' | '.join(us[:4]), clean(txt)))
    with open(outpath, 'w') as f:
        f.write('# %s\n# %d entries\n' % (path, len(out)))
        f.write('\n'.join(out) + '\n')
    print(outpath, len(out))
main(sys.argv[1], sys.argv[2])
