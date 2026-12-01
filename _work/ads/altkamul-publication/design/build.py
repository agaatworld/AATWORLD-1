"""ALTKAMUL ROBOTICS publication - builds publication.html from the client's Word file VERBATIM.
All Arabic copy is read programmatically from the .docx; nothing is retyped, shortened or rewritten.
Run: python3 build.py <path-to-docx>"""
import re, sys, os, html, json, zipfile
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(H, 'img')
DOCX = sys.argv[1]

# ---------------- 1. read the source document ----------------
x = zipfile.ZipFile(DOCX).read('word/document.xml').decode('utf8')
paras = []
for p in re.findall(r'<w:p[ >].*?</w:p>', x[x.find('<w:body>'):], re.S):
    t = html.unescape(''.join(re.findall(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', p, re.S))).strip()
    if t: paras.append(t)
HEADS = ['الروبوت البشري (Humanoid Agent) من طراز G1', 'Ketty Bot', 'Lucki Pro', 'AI Sketch Bot', 'Mini', 'بيبر (Pepper)',
         'شاشة T-OLED Navigator: تقنية OLED الشفافة', 'روبوت Go2', 'Scrubber 75', 'Scrubber 50', 'Phantas', 'Vacuum 40', 'مكنسة Sweeper 111']
intro, products, cur, closing = [], [], None, []
for t in paras:
    if t in HEADS:
        cur = {'head': t, 'paras': []}; products.append(cur)
    elif cur is None: intro.append(t)
    else: cur['paras'].append(t)
# closing identity lines sit after the last product (logo, company name, link text)
last = products[-1]['paras']
while last and last[-1] in ('شركة التكامل للروبوتات', 'Altkamul Robotics'): closing.insert(0, last.pop())
assert len(products) == 14, len(products)
used = set()   # completeness audit: every source paragraph must be used exactly once
def P(i):  # product by order in the docx (0..13)
    return products[i]
def esc(s): return html.escape(s, quote=False)
LAT = re.compile(r'[A-Za-z0-9][A-Za-z0-9\-\.+/]*(?:\s+[A-Za-z0-9][A-Za-z0-9\-\.+/]*)*')
def ar(s, mark=True):
    """escape + isolate every Latin/number run so model names never reverse inside Arabic"""
    if mark: used.add(s)
    return LAT.sub(lambda m: f'<span class="lat">{m.group(0)}</span>', esc(s))
def lead_bold(s):
    """source paragraphs that open with 'phrase:' keep the phrase, set in medium weight"""
    used.add(s); m = re.match(r'^([^:：]{4,60}):\s*(.*)$', s, re.S)
    return f'<b>{ar(m.group(1), False)}:</b> {ar(m.group(2), False)}' if m else ar(s, False)

G1, KETTY, LUCKIPRO, SKETCH, MINI, PEPPER, TOLED, GO2, S75, S50, PHANTAS, S50PRO, V40, SW111 = range(14)
MARK = {G1: 'G1', KETTY: 'Ketty Bot', LUCKIPRO: 'Lucki Pro', SKETCH: 'AI Sketch Bot', MINI: 'Mini', PEPPER: 'Pepper',
        TOLED: 'T-OLED Navigator', GO2: 'Go2', S75: 'Scrubber 75', S50: 'Scrubber 50', PHANTAS: 'Phantas',
        S50PRO: 'Scrubber 50 Pro', V40: 'Vacuum 40', SW111: 'Sweeper 111'}
NUM = {LUCKIPRO: 1, KETTY: 2, MINI: 3, PEPPER: 4, G1: 5, GO2: 6, SKETCH: 7, TOLED: 8, S75: 9, S50: 10, S50PRO: 11, PHANTAS: 12, V40: 13, SW111: 14}
SECT = [('01', 'روبوتات الخدمة والتفاعل', 'SERVICE &amp; INTERACTIVE ROBOTICS'),
        ('02', 'الروبوتات البشرية والمتقدمة', 'HUMANOID &amp; ADVANCED ROBOTICS'),
        ('03', 'التقنيات التفاعلية والمتخصصة', 'INTERACTIVE &amp; SPECIALISED TECHNOLOGY'),
        ('04', 'حلول التنظيف الذاتي', 'AUTONOMOUS CLEANING SOLUTIONS')]

def isz(f):
    im = Image.open(os.path.join(IMG, f + '.png')); return im.size
def robot(f, x, bottom, h, shadow=True, cls=''):
    w, hh = isz(f); wmm = h * w / hh
    s = f'<div class="shadow" style="left:{x - 3:.1f}mm;top:{bottom - 3.2:.1f}mm;width:{wmm + 6:.1f}mm;height:6.4mm"></div>' if shadow else ''
    return s + f'<img class="p {cls}" src="img/{f}.png" alt="{f}" style="left:{x:.1f}mm;top:{bottom - h:.1f}mm;height:{h}mm">'
def width_of(f, h): w, hh = isz(f); return h * w / hh
def marks(x, y, w, h):
    return ''.join(f'<span class="mark" style="left:{a - 1.5:.1f}mm;top:{b - 1.5:.1f}mm"></span>' for a, b in ((x, y), (x + w, y), (x, y + h), (x + w, y + h)))
def field(x, y, w, h, cls='chamf'):
    return f'<div class="field {cls}" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm"></div>' + marks(x, y, w, h)
def dim(x, y1, y2): return f'<div class="dim" style="left:{x}mm;top:{y1}mm;height:{y2 - y1}mm"></div>'

def text_block(i, size=40, sub=True, body=True, extra=''):
    p = P(i); head = p['head']; used.add(head)
    mark = MARK[i]; title = '' if (head == mark or i == S50PRO) else f'<div class="ptitle">{ar(head, False)}</div>'
    # S50PRO: source heading reads "Scrubber 50"; its own description names "Scrubber 50 Pro" -> shown as Scrubber 50 Pro, flagged in report
    s = f'<div class="pnum"><span class="L">{NUM[i]:02d}</span><i></i></div><div class="pname" style="font-size:{size}pt">{esc(mark)}</div>{title}'
    if sub: s += f'<div class="psub">{ar(p["paras"][0])}</div>'
    if body: s += '<div class="body">' + ''.join(f'<p>{lead_bold(t)}</p>' for t in p['paras'][1:]) + '</div>'
    return s + extra

def page(n, inner, sec=None, cls=''):
    side = 'odd' if n % 2 else 'even'
    hdr = ftr = ''
    if sec is not None:
        nav = ''.join(f'<span class="{"on" if k == sec else ""}">{SECT[k][0]}</span>' for k in range(4))
        hdr = f'<div class="hdr"><span class="nav">{nav}</span><span class="sec">{SECT[sec][1]}</span></div><div class="rule-top"></div>'
    if cls != 'cover' and cls != 'back':
        ftr = f'<div class="ftr"><span class="pn">{n:02d}</span><span class="tick"></span><span class="brand">ALTKAMUL ROBOTICS</span></div>'
    return f'<section class="page {side} {cls}"><div class="trim">{hdr}{inner}{ftr}</div></section>'

def sec_open(k, right, top):
    n, t, e = SECT[k]
    return f'<div class="sec-open" style="right:{right}mm;top:{top}mm"><div class="num">{n}</div><div class="bar"></div><div><div class="t">{t}</div><div class="e">{e}</div></div></div>'

pages = []
# ---------- 1 COVER (right-hand page; binding on the left) ----------
first = intro[0]; used.add(first)
m = re.match(r'^(شركة)\s*“\s*(التكامل للروبوتات)\s*“\.\.\.\s*(بيع أو تأجير)\s+(روبوتات التوصيل)\s+(وروبوتات الفعاليات)\s*$', first)
co, prop1, prop2, prop3 = f'{m.group(1)} {m.group(2)}', m.group(3), m.group(4), m.group(5)
tag_src = intro[2]; tag = 'الروبوتات المتقدمة تعيد تعريف الابتكار والكفاءة'; assert tag in tag_src
cover = f'''
<img class="a logo" src="img/altkamul_logo_t.png" alt="Altkamul Robotics">
<div class="a" style="right:16mm;top:60mm;width:150mm">
  <div class="co">{co}</div>
  <h1><span class="o">{prop1}</span><br>{prop2}<br>{prop3}</h1>
  <div class="tag" style="width:108mm">{tag}</div>
</div>
{field(16, 150, 178, 110)}
<div class="grid-dots" style="left:18mm;top:152mm;width:174mm;height:40mm;opacity:.7"></div>
{robot('g1_official', 20, 256, 140)}
{robot('lucki_pro', 88, 257, 112)}
{robot('vacuum_40', 140, 258, 66)}
<div class="dots" style="left:60mm;top:262.4mm;width:120mm"></div>
<div class="a cats" style="left:20mm;right:16mm;top:268mm">
  {''.join(f'<div><b>{n}</b>{t}</div>' for n, t, e in SECT)}
</div>'''
pages.append(page(1, cover, cls='cover'))

# ---------- 2 INTRODUCTION + CONTENTS (left-hand; binding right) ----------
used.update(intro[1:3])
toc_rows = [(0, [LUCKIPRO, KETTY, MINI, PEPPER], [3, 4, 5, 5]), (1, [G1, GO2], [6, 7]), (2, [SKETCH, TOLED], [8, 8]),
            (3, [S75, S50, S50PRO, PHANTAS, V40, SW111], [9, 10, 10, 11, 12, 13])]
toc = ''.join(f'''<div class="s"><div class="n">{SECT[k][0]}</div><div class="st">{SECT[k][1]}</div>
  <ul>{''.join(f'<li><span class="L">{esc(MARK[i])}</span><span>{pg:02d}</span></li>' for i, pg in zip(ids, pgs))}</ul></div>''' for k, ids, pgs in toc_rows)
intro_pg = f'''
<div class="a" style="left:16mm;width:174mm;top:30mm">
  <div class="cap" style="text-align:right;color:var(--orange)">ALTKAMUL ROBOTICS</div>
  <div class="lead" style="margin-top:5mm">{ar(intro[1], False)}</div>
  <div class="lead2">{ar(intro[2], False)}</div>
</div>
<div class="toc" style="left:16mm;width:174mm;top:126mm;height:146mm;padding:10mm 12mm">
  <h4>CONTENTS</h4>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:0 14mm">{toc}</div>
</div>'''
pages.append(page(2, intro_pg))

# ---------- 3 LUCKI PRO (R) ----------
lp = f'''{sec_open(0, 16, 25)}
{field(20, 52, 88, 218)}{dim(102, 120, 258)}
{robot('lucki_pro', 35, 258, 138)}
<div class="cap" style="position:absolute;left:24mm;top:262mm">LUCKI PRO</div>
<div class="a" style="left:116mm;width:78mm;top:52mm;height:218mm;display:flex;flex-direction:column;justify-content:space-between">
  <div>{text_block(LUCKIPRO, 38)}</div>
  <div style="border-top:.25mm solid var(--hair);padding-top:3mm;display:flex;align-items:baseline;gap:3mm">
    <span class="L" style="font-weight:300;font-size:40pt;line-height:1;color:var(--orange)">15</span>
    <span style="font-family:var(--f-display);font-weight:500;font-size:12pt">كجم في كل طبقة</span></div>
</div>'''
pages.append(page(3, lp, sec=0))

# ---------- 4 KETTY BOT (L) ----------
kb = f'''{field(16, 26, 84, 244, 'chamf-r')}<div class="grid-dots" style="left:20mm;top:30mm;width:76mm;height:120mm;opacity:.6"></div>
{dim(30, 170, 258)}
{robot('kettybot_yellow', 44, 258, 88)}
<div class="cap" style="position:absolute;left:20mm;top:262mm">KETTY BOT</div>
<div class="a" style="left:108mm;width:82mm;top:26mm;height:244mm;display:flex;flex-direction:column;justify-content:space-between">
  <div>{text_block(KETTY, 44, body=False)}</div>
  <div class="L" style="font-weight:300;font-size:120pt;line-height:.8;color:var(--mist);text-align:right">02</div>
  <div class="body" style="margin:0">{''.join(f'<p>{lead_bold(t)}</p>' for t in P(KETTY)['paras'][1:])}</div>
</div>'''
pages.append(page(4, kb, sec=0))

# ---------- 5 MINI + PEPPER (R) ----------
mp = f'''{field(20, 24, 80, 118)}
{robot('mini_side', 34, 134, 84)}{robot('mini_front', 62, 134, 92)}
<div class="cap" style="position:absolute;left:24mm;top:136.5mm">MINI</div>
<div class="a" style="left:108mm;width:86mm;top:24mm">{text_block(MINI, 34)}</div>
<div class="a" style="left:20mm;right:16mm;top:150mm;height:.25mm;background:var(--hair)"></div>
{field(114, 158, 80, 112, 'chamf-r')}
{robot('pepper_2', 121, 262, 58)}{robot('pepper_1', 143, 262, 58)}{robot('pepper_3', 164, 262, 60)}
<div class="cap" style="position:absolute;left:118mm;top:264.5mm">PEPPER</div>
<div class="a" style="left:20mm;width:86mm;top:158mm">{text_block(PEPPER, 34)}</div>'''
pages.append(page(5, mp, sec=0))

# ---------- 6 G1 (L) ----------
g1 = f'''<div class="a L" style="left:10mm;top:40mm;font-weight:700;font-size:250pt;line-height:.8;color:var(--mist)">G1</div>
{dim(86, 96, 262)}
{robot('g1_official', 30, 262, 168)}
<div class="cap" style="position:absolute;left:20mm;top:266mm">UNITREE G1 · HUMANOID AGENT</div>
{sec_open(1, 20, 25)}
<div class="a" style="left:100mm;width:90mm;top:60mm">{text_block(G1, 50)}</div>'''
pages.append(page(6, g1, sec=1))

# ---------- 7 GO2 (R) ----------
go2 = f'''{field(20, 24, 174, 142)}<div class="grid-dots" style="left:24mm;top:28mm;width:166mm;height:60mm;opacity:.55"></div>
{robot('go2_official', 70, 158, 118)}
<div class="cap" style="position:absolute;left:24mm;top:160mm">GO2 · QUADRUPED</div>
<div class="a" style="right:16mm;width:80mm;top:176mm">{text_block(GO2, 44, body=False)}</div>
<div class="a body" style="left:20mm;width:82mm;top:176mm;margin:0">{''.join(f'<p>{lead_bold(t)}</p>' for t in P(GO2)['paras'][1:])}</div>'''
pages.append(page(7, go2, sec=1))

# ---------- 8 AI SKETCH BOT + T-OLED (L) ----------
sk = f'''{sec_open(2, 20, 25)}
{field(16, 52, 92, 96, 'chamf-r')}
<img class="p mult" src="img/ai_sketch_bot.png" style="left:20mm;top:60mm;width:84mm">
<div class="cap" style="position:absolute;left:20mm;top:150.5mm">AI SKETCH BOT</div>
<div class="a" style="left:116mm;width:74mm;top:52mm">{text_block(SKETCH, 30)}</div>
<div class="a" style="left:16mm;right:20mm;top:160mm;height:.25mm;background:var(--hair)"></div>
{field(124, 168, 66, 102)}
{robot('toled_a', 134, 262, 82)}{robot('toled_b', 158, 262, 80)}
<div class="cap" style="position:absolute;left:128mm;top:264.5mm">T-OLED NAVIGATOR · RK-O55-LTPA</div>
<div class="a" style="left:16mm;width:100mm;top:168mm">{text_block(TOLED, 30)}</div>'''
pages.append(page(8, sk, sec=2))

# ---------- 9 SCRUBBER 75 (R) ----------
s75 = f'''{sec_open(3, 16, 25)}
{field(20, 52, 88, 218)}{dim(104, 134, 258)}
{robot('scrubber_75', 22, 258, 124)}
<div class="cap" style="position:absolute;left:24mm;top:262mm">SCRUBBER 75</div>
<div class="a" style="left:114mm;width:80mm;top:52mm">{text_block(S75, 36)}</div>'''
pages.append(page(9, s75, sec=3))

# ---------- 10 SCRUBBER 50 + SCRUBBER 50 PRO (L) ----------
s50 = f'''{field(16, 24, 84, 122, 'chamf-r')}
{robot('scrubber_50_front', 24, 138, 74)}{robot('scrubber_50_side', 58, 138, 74)}
<div class="cap" style="position:absolute;left:20mm;top:140.5mm">SCRUBBER 50</div>
<div class="a" style="left:108mm;width:82mm;top:24mm">{text_block(S50, 34)}</div>
<div class="a" style="left:16mm;width:174mm;top:156mm;height:114mm;background:var(--mist)"></div>{marks(16, 156, 174, 114)}
<div class="a" style="left:28mm;width:150mm;top:166mm">{text_block(S50PRO, 34)}</div>'''
pages.append(page(10, s50, sec=3))

# ---------- 11 PHANTAS (R) ----------
ph = f'''{field(20, 24, 174, 128)}
{robot('phantas', 84, 146, 112)}{dim(70, 34, 146)}
<div class="cap" style="position:absolute;left:24mm;top:148mm">PHANTAS</div>
<div class="a" style="right:16mm;width:80mm;top:164mm">{text_block(PHANTAS, 44, body=False)}</div>
<div class="a body" style="left:20mm;width:82mm;top:164mm;margin:0">{''.join(f'<p>{lead_bold(t)}</p>' for t in P(PHANTAS)['paras'][1:])}</div>'''
pages.append(page(11, ph, sec=3))

# ---------- 12 VACUUM 40 (L) - text above, image below (mirrors Phantas across the spread) ----------
v4 = f'''<div class="a" style="right:20mm;width:84mm;top:26mm">{text_block(V40, 44, body=False)}</div>
<div class="a body" style="left:16mm;width:84mm;top:26mm;margin:0">{''.join(f'<p>{lead_bold(t)}</p>' for t in P(V40)['paras'][1:])}</div>
{field(16, 124, 174, 146, 'chamf-r')}<div class="grid-dots" style="left:20mm;top:128mm;width:166mm;height:30mm;opacity:.55"></div>
{robot('vacuum_40', 58, 262, 118)}{dim(48, 144, 262)}
<div class="cap" style="position:absolute;left:20mm;top:264.5mm">VACUUM 40</div>'''
pages.append(page(12, v4, sec=3))

# ---------- 13 SWEEPER 111 (R) ----------
sw = f'''{field(20, 24, 100, 246)}{dim(110, 78, 196)}
{robot('sweeper_111', 26, 196, 118)}
{robot('sweeper_111_side', 60, 262, 52)}
<div class="cap" style="position:absolute;left:24mm;top:264.5mm">SWEEPER 111</div>
<div class="a" style="left:128mm;width:66mm;top:24mm">{text_block(SW111, 30)}</div>'''
pages.append(page(13, sw, sec=3))

# ---------- 14 BACK COVER (L) ----------
used.update(closing)
bk = f'''<img class="logo" src="img/altkamul_logo_t.png" alt="Altkamul Robotics">
<div class="id"><div class="ar">{closing[0]}</div><div class="en">{closing[1].upper()}</div></div>
<div class="a" style="left:99mm;top:154mm;width:12mm;height:.4mm;background:var(--orange)"></div>
<div class="contact">
  <div><small>TELEPHONE</small>00971505792427</div>
  <div><small>WEBSITE</small>www.rentrobots.ae</div>
  <div><small>EMAIL</small>info@rentrrobots.ae</div>
  <div><small>FACEBOOK</small>Altkamul Robotics</div>
  <div class="wide"><small>ADDRESS</small>City Gate Tower - Office # 1703 - 17th Floor Al Ittihad St - Al Mamzar - Sharjah - UAE</div>
</div>'''
pages.append(page(14, bk, cls='back'))

doc = '<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Altkamul Robotics</title><link rel="stylesheet" href="pub.css"></head><body>' + '\n'.join(pages) + '</body></html>'
open(os.path.join(H, 'publication.html'), 'w', encoding='utf-8').write(doc)

# ---------------- completeness audit ----------------
src = [t for t in paras]
missing = [t for t in src if t not in used]
json.dump({'source_paragraphs': len(src), 'used': len([t for t in src if t in used]), 'missing': missing},
          open(os.path.join(H, '..', 'report', 'completeness.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pages', len(pages), '| source paragraphs', len(src), '| missing', len(missing), missing[:3])
