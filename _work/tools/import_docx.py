"""Import the owner's Word files (articles / news) into assets/js/data/extra2.js.

   python3 _work/tools/import_docx.py <plan.json>
   plan.json: [{"kind": "arnews"|"ennews"|"arart", "id": "arn26"|"enn14"|"ar26-29", "docx": path, "imgs": [paths], "fix": {old: new}, "bullets": [first, last]}]
   - text: invisible direction marks removed, lines broken in the middle of a sentence joined, repeated paragraphs dropped
   - first paragraph = title; short lines without end punctuation = sub-headings ("## ")
   - pictures -> assets/img/<id>.jpg (news) or assets/img/art/<id>.jpg (articles), extra article pictures -> assets/img/art/<id>-<n>.jpg
     and an "img:" paragraph in the text
   - new items go FIRST in their list (newest first), as in earlier updates."""
import json, re, sys, zipfile, os
from xml.etree import ElementTree as ET
from PIL import Image

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); os.chdir(R)
Wn = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
END = tuple('.!؟?»”"):؛…')

def raw(p):
    root = ET.fromstring(zipfile.ZipFile(p).read('word/document.xml')); out = []
    for para in root.iter(Wn + 'p'):
        st = para.find(Wn + 'pPr/' + Wn + 'pStyle'); style = st.get(Wn + 'val') if st is not None else ''
        t = ''.join(x.text or '' for x in para.iter(Wn + 't'))
        t = re.sub(r'[​-‏‪-‮⁦-⁩]', '', t).replace('\xa0', ' ')
        t = re.sub(r'\s+', ' ', t).strip()
        if t: out.append([t, style])
    return out

def clean(ps, keep=None, join=()):
    if keep: ps = [ps[i] for i in keep]                # the owner's file may hold the text twice: keep only the listed paragraphs
    ps = [[t, s, i in join] for i, (t, s) in enumerate(ps)]
    seen, res = set(), []
    for t, s, j in ps:                                 # drop repeated paragraphs
        if t in seen: continue
        seen.add(t); res.append([t, s, j])
    out = []
    for t, s, j in res:                                # join a sentence that Word broke over two paragraphs
        if out:
            p = out[-1][0]
            if t[0] in '،,.:؛)' or p.endswith('،') or p.count('(') > p.count(')') or out[-1][2]:
                out[-1][0] = (p + ('' if t[0] in '،,.:؛)' else ' ') + t).strip(); out[-1][2] = j; continue
        out.append([t, s, j])
    return [[t, s] for t, s, j in out]

def heading(t, s, nxt):
    if s in ('1', '2', '3', '4', 'Heading1', 'Heading2', 'Heading3'): return True
    return len(t) <= 70 and not t.endswith(END) and not t.endswith('،') and nxt is not None and len(nxt) > 90

def pic(src, dst, w=1200):
    im = Image.open(src).convert('RGB')
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True); im.save(dst, quality=86, optimize=True); return im.size

def build(item):
    ps = clean(raw(item['docx']), item.get('keep'), item.get('join', ())); title = ps[0][0]; body = []
    for k, v in item.get('fix', {}).items(): title = title.replace(k, v)
    rest = ps[1:]
    for i, (t, s) in enumerate(rest):
        for k, v in item.get('fix', {}).items(): t = t.replace(k, v)
        nxt = rest[i + 1][0] if i + 1 < len(rest) else None
        if t.startswith('بقلم'): body.append(t)
        elif t in item.get('heads', []) or heading(t, s, nxt): body.append('## ' + t.rstrip(':'))
        elif t.endswith(END) or t.endswith(':') or len(t) < 40 or re.search(r'[A-Za-z0-9]$', t): body.append(t)
        else: body.append(t + '.')                     # a body paragraph without a full stop gets one
    # contact lines "label:" + value on one line
    j = []
    for t in body:
        if j and j[-1].endswith(':') and len(j[-1]) < 40 and (t.startswith('http') or re.match(r'^[\w.+-]+@', t) or re.match(r'^[A-Za-z0-9]', t)):
            j[-1] = j[-1] + ' ' + t
        else: j.append(t)
    body = [t for t in j if t]
    if 'bullets' in item:
        a, b = item['bullets']
        body = [('• ' + t if a <= i <= b else t) for i, t in enumerate(body)]
    pre = 'art/' if item['kind'] == 'arart' else ''
    sz = pic(item['imgs'][0], 'assets/img/%s%s.jpg' % (pre, item['id']))
    for n, extra in enumerate(item['imgs'][1:], 2):
        pic(extra, 'assets/img/art/%s-%d.jpg' % (item['id'], n))
        at = item.get('img_at', {}).get(str(n), len(body)); body.insert(min(at + n - 2, len(body)), 'img:art/%s-%d.jpg' % (item['id'], n))
    print(item['id'], sz, '|', title); [print('   ', x[:110]) for x in body]
    return title, body

def main():
    plan = json.load(open(sys.argv[1])); arn, enn, art = [], [], []
    for it in plan:
        title, body = build(it)
        if it['kind'] == 'arnews': arn.append({'img': it['id'], 'title': title, 'body': body})
        elif it['kind'] == 'ennews': enn.append({'img': it['id'], 'title': title, 'body': body})
        else:
            first = next(x for x in body if not x.startswith(('##', 'img:', '•')))
            s = first if len(first) <= 160 else first[:first.rfind(' ', 0, 155)] + '…'
            art.append({'id': it['id'], 'lang': 'ar', 'fresh': True, 'custom': True, 'img': 'art/%s.jpg' % it['id'], 'pages': [1], 'title': {'ar': title}, 'sum': {'ar': s}, 'body': {'ar': body}})
    p = 'assets/js/data/extra2.js'; L = open(p, encoding='utf-8').read().split('\n')
    def put(marker, items):
        if not items: return
        i = next(k for k, l in enumerate(L) if l.startswith(marker)); pre = '(function (W) { var X = ['
        assert L[i].startswith(pre)
        new = ', '.join(json.dumps(x, ensure_ascii=False) for x in items)
        L[i] = pre + new + ', ' + L[i][len(pre):]
    def find_after(comment):
        k = next(k for k, l in enumerate(L) if l.startswith(comment)); return L[k + 1][:40]
    put(find_after('/* Arabic-only news'), arn); put(find_after('/* English news'), enn); put(find_after("/* this month's Arabic articles"), art)
    open(p, 'w', encoding='utf-8').write('\n'.join(L))

if __name__ == '__main__': main()
