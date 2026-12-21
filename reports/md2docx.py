"""Minimal Markdown -> .docx converter (stdlib only) for the comparison report.

Handles: #/##/### headings, paragraphs, nested bullet and numbered lists,
pipe tables, **bold**, *italic*, `code`, [text](url) links.
Usage: python3 -I md2docx.py input.md output.docx
"""
import re
import sys
import zipfile
from xml.sax.saxutils import escape

W_NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')

INLINE = re.compile(
    r'`(?P<code>[^`]+)`'
    r'|\[(?P<ltext>(?:[^\[\]]|\[[^\[\]]*\])+)\]\((?P<url>https?://[^\s()]+(?:\([^\s()]*\)[^\s()]*)*)\)'
    r'|\*\*(?P<bold>.+?)\*\*'
    r'|(?<![\w*])\*(?![\s*])(?P<ital>.+?)(?<![\s*])\*(?![\w*])'
)


class Doc:
    def __init__(self):
        self.body = []
        self.links = {}      # url -> rId
        self.nums = []       # (numId, abstractId)

    def rid(self, url):
        if url not in self.links:
            self.links[url] = f'rIdL{len(self.links) + 1}'
        return self.links[url]

    def new_num(self, abstract):
        num_id = len(self.nums) + 1
        self.nums.append((num_id, abstract))
        return num_id


def parse_inline(s, fmt=(), url=None):
    runs, pos = [], 0
    for m in INLINE.finditer(s):
        if m.start() > pos:
            runs.append((s[pos:m.start()], fmt, url))
        if m.group('code') is not None:
            runs.append((m.group('code'), fmt + ('code',), url))
        elif m.group('url') is not None:
            runs += parse_inline(m.group('ltext'), fmt, m.group('url'))
        elif m.group('bold') is not None:
            runs += parse_inline(m.group('bold'), fmt + ('b',), url)
        else:
            runs += parse_inline(m.group('ital'), fmt + ('i',), url)
        pos = m.end()
    if pos < len(s):
        runs.append((s[pos:], fmt, url))
    return runs


def run_xml(text, fmt, link):
    props = []
    if link:
        props.append('<w:rStyle w:val="Hyperlink"/>')
    if 'code' in fmt:
        props.append('<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>')
    if 'b' in fmt:
        props.append('<w:b/>')
    if 'i' in fmt:
        props.append('<w:i/>')
    rpr = f'<w:rPr>{"".join(props)}</w:rPr>' if props else ''
    return f'<w:r>{rpr}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def runs_xml(doc, s, extra=()):
    out, i = [], 0
    runs = parse_inline(s, tuple(extra))
    while i < len(runs):
        text, fmt, url = runs[i]
        if url:
            group = []
            while i < len(runs) and runs[i][2] == url:
                group.append(run_xml(runs[i][0], runs[i][1], True))
                i += 1
            out.append(f'<w:hyperlink r:id="{doc.rid(url)}" w:history="1">{"".join(group)}</w:hyperlink>')
        else:
            out.append(run_xml(text, fmt, False))
            i += 1
    return ''.join(out)


def para(doc, text, style=None, num=None, level=0, extra=()):
    ppr = []
    if style:
        ppr.append(f'<w:pStyle w:val="{style}"/>')
    if num is not None:
        ppr.append(f'<w:numPr><w:ilvl w:val="{level}"/><w:numId w:val="{num}"/></w:numPr>')
    p = f'<w:pPr>{"".join(ppr)}</w:pPr>' if ppr else ''
    return f'<w:p>{p}{runs_xml(doc, text, extra)}</w:p>'


def split_row(line):
    cells, cur, in_code = [], '', False
    for ch in line.strip().strip('|'):
        if ch == '`':
            in_code = not in_code
        if ch == '|' and not in_code:
            cells.append(cur.strip())
            cur = ''
        else:
            cur += ch
    cells.append(cur.strip())
    return cells


def table(doc, rows):
    header, body = rows[0], rows[2:]
    ncols = len(header)
    width = 9000 // ncols
    grid = ''.join(f'<w:gridCol w:w="{width}"/>' for _ in range(ncols))
    out = ['<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="5000" w:type="pct"/></w:tblPr>',
           f'<w:tblGrid>{grid}</w:tblGrid>']
    for r, cells in enumerate([header] + body):
        cells = (cells + [''] * ncols)[:ncols]
        trpr = '<w:trPr><w:tblHeader/></w:trPr>' if r == 0 else ''
        tcs = ''.join(
            f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/></w:tcPr>'
            f'{para(doc, c, extra=("b",) if r == 0 else ())}</w:tc>' for c in cells)
        out.append(f'<w:tr>{trpr}{tcs}</w:tr>')
    out.append('</w:tbl>')
    return ''.join(out)


ITEM = re.compile(r'^( *)([-*]|\d+\.) (.*)$')


def convert(md):
    doc = Doc()
    lines = md.split('\n')
    i = 0
    bullet_num = None
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        h = re.match(r'^(#{1,3}) (.*)$', line)
        if h:
            doc.body.append(para(doc, h.group(2), style=f'Heading{len(h.group(1))}'))
            i += 1
            continue
        if line.lstrip().startswith('|'):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                rows.append(split_row(lines[i]))
                i += 1
            doc.body.append(table(doc, rows))
            continue
        if ITEM.match(line):
            stack = []            # (indent, kind, numId)
            while i < len(lines) and ITEM.match(lines[i]):
                ind, marker, text = ITEM.match(lines[i]).groups()
                ind = len(ind)
                kind = 'bullet' if marker in '-*' else 'ordered'
                while stack and stack[-1][0] > ind:
                    stack.pop()
                if not stack or stack[-1][0] < ind or stack[-1][1] != kind:
                    if stack and stack[-1][0] == ind:
                        stack.pop()
                    if kind == 'bullet':
                        if bullet_num is None:
                            bullet_num = doc.new_num(0)
                        num = bullet_num
                    else:
                        num = doc.new_num(1)
                    stack.append((ind, kind, num))
                level = len(stack) - 1
                doc.body.append(para(doc, text, style='ListParagraph', num=stack[-1][2], level=level))
                i += 1
            continue
        buf = [line.strip()]
        i += 1
        while (i < len(lines) and lines[i].strip() and not lines[i].startswith('#')
               and not lines[i].lstrip().startswith('|') and not ITEM.match(lines[i])):
            buf.append(lines[i].strip())
            i += 1
        doc.body.append(para(doc, ' '.join(buf)))
    return doc


def styles_xml():
    def heading(n, size):
        return (f'<w:style w:type="paragraph" w:styleId="Heading{n}"><w:name w:val="heading {n}"/>'
                f'<w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>'
                f'<w:pPr><w:keepNext/><w:spacing w:before="240" w:after="80"/><w:outlineLvl w:val="{n - 1}"/></w:pPr>'
                f'<w:rPr><w:b/><w:sz w:val="{size}"/></w:rPr></w:style>')
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {W_NS}>'
            '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/>'
            '<w:pPr><w:spacing w:after="120"/></w:pPr></w:style>'
            + heading(1, 36) + heading(2, 30) + heading(3, 26) +
            '<w:style w:type="paragraph" w:styleId="ListParagraph"><w:name w:val="List Paragraph"/>'
            '<w:basedOn w:val="Normal"/><w:pPr><w:ind w:left="720"/></w:pPr></w:style>'
            '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/>'
            '<w:rPr><w:color w:val="0563C1"/><w:u w:val="single"/></w:rPr></w:style>'
            '<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/><w:tblPr><w:tblBorders>'
            + ''.join(f'<w:{b} w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
                      for b in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV')) +
            '</w:tblBorders></w:tblPr></w:style></w:styles>')


def numbering_xml(doc):
    def levels(fmt):
        out = []
        for lvl in range(4):
            text = '•' if fmt == 'bullet' else f'%{lvl + 1}.'
            out.append(f'<w:lvl w:ilvl="{lvl}"><w:start w:val="1"/><w:numFmt w:val="{fmt}"/>'
                       f'<w:lvlText w:val="{text}"/><w:lvlJc w:val="left"/>'
                       f'<w:pPr><w:ind w:left="{720 * (lvl + 1)}" w:hanging="360"/></w:pPr></w:lvl>')
        return ''.join(out)
    abstracts = (f'<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/>{levels("bullet")}</w:abstractNum>'
                 f'<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="hybridMultilevel"/>{levels("decimal")}</w:abstractNum>')
    nums = ''.join(
        f'<w:num w:numId="{n}"><w:abstractNumId w:val="{a}"/>'
        + (f'<w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride>' if a == 1 else '')
        + '</w:num>' for n, a in doc.nums)
    return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering {W_NS}>{abstracts}{nums}</w:numbering>'


def write_docx(doc, path):
    rel = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    doc_rels = [f'<Relationship Id="rIdS" Type="{rel}/styles" Target="styles.xml"/>',
                f'<Relationship Id="rIdN" Type="{rel}/numbering" Target="numbering.xml"/>']
    doc_rels += [f'<Relationship Id="{r}" Type="{rel}/hyperlink" Target="{escape(u, {chr(34): "&quot;"})}" TargetMode="External"/>'
                 for u, r in doc.links.items()]
    document = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {W_NS}><w:body>'
                + ''.join(doc.body) +
                '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
                '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/></w:sectPr></w:body></w:document>')
    ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/>'
          '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
          '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
          '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
          '</Types>')
    root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                 '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                 f'<Relationship Id="rId1" Type="{rel}/officeDocument" Target="word/document.xml"/></Relationships>')
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', ct)
        z.writestr('_rels/.rels', root_rels)
        z.writestr('word/document.xml', document)
        z.writestr('word/styles.xml', styles_xml())
        z.writestr('word/numbering.xml', numbering_xml(doc))
        z.writestr('word/_rels/document.xml.rels',
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                   '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   + ''.join(doc_rels) + '</Relationships>')


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, encoding='utf-8') as f:
        d = convert(f.read())
    write_docx(d, dst)
    print(f'paragraphs+tables: {len(d.body)}, links: {len(d.links)}, lists: {len(d.nums)}')
