"""ALTKAMUL ROBOTICS — 6-page advertising feature. All Arabic copy is read VERBATIM from the client's .docx.
Run: python3 build_ad.py <docx>   ->  ad.html"""
import re, sys, os, html, json, zipfile
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(H, 'img')
x = zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode('utf8')
paras = [html.unescape(''.join(re.findall(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', p, re.S))).strip()
         for p in re.findall(r'<w:p[ >].*?</w:p>', x[x.find('<w:body>'):], re.S)]
paras = [p for p in paras if p]
HEADS = ['الروبوت البشري (Humanoid Agent) من طراز G1', 'Ketty Bot', 'Lucki Pro', 'AI Sketch Bot', 'Mini', 'بيبر (Pepper)',
         'شاشة T-OLED Navigator: تقنية OLED الشفافة', 'روبوت Go2', 'Scrubber 75', 'Scrubber 50', 'Phantas', 'Vacuum 40', 'مكنسة Sweeper 111']
intro, prods, cur = [], [], None
for t in paras:
    if t in HEADS: cur = {'head': t, 'paras': []}; prods.append(cur)
    elif cur is None: intro.append(t)
    else: cur['paras'].append(t)
closing = [t for t in prods[-1]['paras'] if t in ('شركة التكامل للروبوتات', 'Altkamul Robotics')]
prods[-1]['paras'] = [t for t in prods[-1]['paras'] if t not in closing]
assert len(prods) == 14
G1, KETTY, LUCKIPRO, SKETCH, MINI, PEPPER, TOLED, GO2, S75, S50, PHANTAS, S50PRO, V40, SW111 = range(14)
used = set()
LAT = re.compile(r'[A-Za-z0-9][A-Za-z0-9\-\.+/]*(?:\s+[A-Za-z0-9][A-Za-z0-9\-\.+/]*)*')
def ar(s):
    return LAT.sub(lambda m: f'<span class="lat">{m.group(0)}</span>', html.escape(s, quote=False))
def para(s):
    used.add(s); m = re.match(r'^([^:：]{4,60}):\s*(.*)$', s, re.S)
    return f'<p><b>{ar(m.group(1))}:</b> {ar(m.group(2))}</p>' if m else f'<p>{ar(s)}</p>'
def name_of(i):
    # Second "Scrubber 50" entry: its own description names "Scrubber 50 Pro" (discrepancy flagged in the report)
    return 'Scrubber 50 Pro' if i == S50PRO else prods[i]['head']
def text(i, two_col=False):
    p = prods[i]; used.add(p['head']); used.add(p['paras'][0])
    bd = ''.join(para(t) for t in p['paras'][1:])
    return (f'<div class="txt"><div class="nm">{ar(name_of(i))}</div><div class="sb">{ar(p["paras"][0])}</div>'
            f'<div class="bd{" two-col" if two_col else ""}">{bd}</div></div>')
def wmm(f, h):
    w, hh = Image.open(os.path.join(IMG, f + '.png')).size; return h * w / hh
def stage(items, cap, cls='', style='', ticks=True):
    """items: [(file, height_mm)] standing on the stage floor with natural contact shadows"""
    rob = ''.join(f'<span style="position:relative;display:block"><img src="img/{f}.png" alt="{f}" style="height:{h}mm">'
                  f'<i class="sh" style="left:-3mm;right:-3mm;bottom:-2mm"></i></span>' for f, h in items)
    tk = ''.join(f'<span class="tick" style="{a}"></span>' for a in ('top:3mm;right:3mm', 'bottom:3mm;left:3mm')) if ticks else ''
    capx = 13 if 'ch-l' in cls else 5
    return f'<div class="stage {cls}" style="{style}">{tk}<span class="cap" style="left:{capx}mm">{cap}</span><div class="rob">{rob}</div></div>'
def mod(i, st, st_w, stage_first=False, two_col=False, style=''):
    cols = f'{st_w}mm 1fr' if stage_first else f'1fr {st_w}mm'
    inner = (st + text(i, two_col)) if stage_first else (text(i, two_col) + st)
    return f'<div class="mod" style="grid-template-columns:{cols};{style}">{inner}</div>'
LOGO = '<img src="img/altkamul_logo_t.png" alt="Altkamul Robotics">'
def brand(): return f'<div class="brand">{LOGO}<span>شركة التكامل للروبوتات</span><span class="e">ALTKAMUL ROBOTICS</span></div>'
def page(n, body): return f'<section class="page {"odd" if n % 2 else "even"}"><div class="trim"><div class="live">{body}</div></div></section>'

pages = []
# ---------- PAGE 1 — opening advertisement: identity, proposition, introduction, Lucki Pro ----------
first = intro[0]; used.add(first)
m = re.match(r'^(شركة)\s*“\s*(التكامل للروبوتات)\s*“\.\.\.\s*(بيع أو تأجير)\s+(روبوتات التوصيل)\s+(وروبوتات الفعاليات)\s*$', first)
used.update(intro[1:3])
p1 = f'''
<div class="open-top"><div><div class="co">{m.group(1)} {m.group(2)}</div>
  <h1><span class="o">{m.group(3)}</span><br>{m.group(4)}<br>{m.group(5)}</h1></div>
  <img class="logo" src="img/altkamul_logo_t.png" alt="Altkamul Robotics"></div>
<div class="intro"><div class="l1">{ar(intro[1])}</div><div class="l2">{ar(intro[2])}</div></div>
<div class="mod grow" style="grid-template-columns:1fr 100mm">{text(LUCKIPRO)}
  {stage([('g1_official', 126), ('lucki_pro', 118)], 'G1 · LUCKI PRO', 'ch-l')}</div>'''
pages.append(page(1, p1))

# ---------- PAGE 2 — Ketty Bot · Mini (two columns, stage above text) ----------
p2 = f'''
<div class="row2 grow">
  <div class="col">{stage([('kettybot_yellow', 96)], 'KETTY BOT', 'ch-r', 'height:112mm')}{text(KETTY)}</div>
  <div class="col">{stage([('mini_side', 84), ('mini_front', 88)], 'MINI', 'ch-l', 'height:112mm')}{text(MINI)}</div>
</div>{brand()}'''
pages.append(page(2, p2))

# ---------- PAGE 3 — G1 · Pepper (stacked, alternating sides) ----------
p3 = f'''
{mod(G1, stage([('g1_official', 134)], 'UNITREE G1', 'ch-l'), 78, style='flex:1;min-height:146mm')}
{mod(PEPPER, stage([('pepper_2', 74), ('pepper_1', 74), ('pepper_3', 77)], 'PEPPER', 'ch-r'), 100, stage_first=True, style='min-height:98mm')}
{brand()}'''
pages.append(page(3, p3))

# ---------- PAGE 4 — Go2 (wide stage) · AI Sketch Bot ----------
p4 = f'''
{stage([('go2_official', 88)], 'GO2', 'ch-l', 'height:100mm')}
{text(GO2, two_col=True)}
{mod(SKETCH, stage([('ai_sketch_bot', 58)], 'AI SKETCH BOT', 'ch-r', ticks=False), 92, stage_first=True, style='flex:1')}
{brand()}'''
pages.append(page(4, p4))

# ---------- PAGE 5 — T-OLED Navigator · Scrubber 75 ----------
p5 = f'''
{mod(TOLED, stage([('toled_a', 84), ('toled_b', 82)], 'T-OLED NAVIGATOR · RK-O55-LTPA', 'ch-r'), 72, stage_first=True)}
{mod(S75, stage([('scrubber_75', 112)], 'SCRUBBER 75', 'ch-l'), 84, style='flex:1')}
{brand()}'''
pages.append(page(5, p5))

# ---------- PAGE 6 — Scrubber 50 · Scrubber 50 Pro (flagged: same copy, Pro named only in its description) ----------
p6 = f'''
{stage([('scrubber_50_front', 98), ('scrubber_50_side', 98)], 'SCRUBBER 50', 'ch-l', 'height:112mm')}
<div class="row2 grow">{text(S50)}{text(S50PRO)}</div>
{brand()}'''
pages.append(page(6, p6))

# ---------- PAGE 7 — Phantas · Vacuum 40 (two columns) ----------
p7 = f'''
<div class="row2 grow">
  <div class="col">{stage([('phantas', 100)], 'PHANTAS', 'ch-r', 'height:116mm')}{text(PHANTAS)}</div>
  <div class="col">{stage([('vacuum_40', 100)], 'VACUUM 40', 'ch-l', 'height:116mm')}{text(V40)}</div>
</div>{brand()}'''
pages.append(page(7, p7))

# ---------- PAGE 8 — Sweeper 111 + contact ----------
used.update(closing)
p8 = f'''
{mod(SW111, stage([('sweeper_111', 150), ], 'SWEEPER 111', 'ch-l'), 112, style='flex:1')}
<div class="contact">{LOGO}<div><div class="id">{closing[0]}<small>{closing[1].upper()}</small></div>
  <dl><dt>TEL</dt><dd>00971505792427</dd><dt>EMAIL</dt><dd>info@rentrrobots.ae</dd><dt>WEB</dt><dd>www.rentrobots.ae</dd>
      <dt>ADDRESS</dt><dd class="adr">City Gate Tower - Office # 1703 - 17th Floor Al Ittihad St - Al Mamzar - Sharjah - UAE</dd></dl></div></div>'''
pages.append(page(8, p8))

doc = ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Altkamul Robotics — advertising feature</title>'
       '<link rel="stylesheet" href="ad.css"></head><body>' + '\n'.join(pages) + '</body></html>')
open(os.path.join(H, 'ad.html'), 'w', encoding='utf-8').write(doc)
missing = [t for t in paras if t not in used]
print('pages', len(pages), '| paragraphs', len(paras), '| missing', missing)
