"""Builds page1.html and page2.html (editable source). Run: python3 build.py"""
import re, os
H = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(H, '..', 'ASSET_RESEARCH', 'LOGO_AND_BRAND')

def svg(name, prefix):
    s = open(os.path.join(LOGO, name), encoding='utf-8').read()
    s = re.sub(r'<\?xml[^>]*\?>', '', s)
    s = s.replace('id="clip-path"', f'id="{prefix}-clip"').replace('url(#clip-path)', f'url(#{prefix}-clip)')
    s = re.sub(r'\swidth="\d+"\s+height="\d+"', ' ', s, count=1)   # let CSS size it
    s = re.sub(r'<text.*?</text>', '', s, flags=re.S)                     # wordmark only (tagline text overflows its frame)
    return s

GREEN = svg('Rent Robots Header Logo.svg', 'g')
WHITE = svg('Rent Robots Footer Logo.svg', 'w')

def L(t):  # Latin run inside Arabic text: isolate so order never flips
    return f'<span class="lat">{t}</span>'

HEAD = '''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>{t}</title><link rel="stylesheet" href="ad.css"></head><body>'''

# ---------------- PAGE 1 ----------------
# hero line-up (artboard mm): x = left edge, b = bottom, h = height
hero = [
    ('scrubber_75', 'Scrubber 75', 18, 241, 112, 1337/1993),
    ('vacuum_40', 'Vacuum 40', 145, 244, 78, 1091/1393),
    ('lucki_pro', 'Lucki Pro', 76.5, 248.5, 150, 590/1420),
]
imgs = []
for f, alt, x, b, h, ar in hero:
    w = h * ar
    imgs.append(f'<div class="floor-shadow" style="left:{x-4:.1f}mm;top:{b-4.5:.1f}mm;width:{w+8:.1f}mm;height:9mm"></div>')
    imgs.append(f'<img class="hero" src="img/{f}.png" alt="{alt}" style="left:{x:.1f}mm;top:{b-h:.1f}mm;height:{h}mm">')

p1 = HEAD.format(t='Rent Robots - Page 1') + f'''
<section class="page p1">
  <div class="abs logo">{GREEN}</div>
  <div class="abs desc">حلول روبوتية للأعمال<span class="lat">ROBOTICS FOR BUSINESS</span></div>
  <div class="abs head">
    <h1>خدمة أذكى. <span class="g">أثر حقيقي.</span></h1>
    <div class="en lat">SMARTER SERVICE. REAL-WORLD IMPACT.</div>
    <p class="sub">روبوتات ذكية للتوصيل والاستقبال والإرشاد والتفاعل مع العملاء،<br>وحلول متكاملة للتنظيف الذاتي.</p>
  </div>
  {''.join(imgs)}
  <div class="abs cap lat">Scrubber 75 &nbsp;·&nbsp; Lucki Pro &nbsp;·&nbsp; Vacuum 40</div>
  <div class="abs band">
    <div class="bar"></div>
    <div class="inner">
      <div class="col rp"><b>تأجير أو شراء</b><span class="lat">RENT OR PURCHASE</span></div>
      <div class="col"><div class="tag">حلول روبوتية للأعمال الحديثة والضيافة والفعاليات</div><div class="web lat">www.rentrobots.ae <i>·</i> 00971505792427</div></div>
    </div>
  </div>
</section></body></html>'''

# ---------------- PAGE 2 ----------------
FAM = [
    ('خدمة العملاء والتوصيل', 'SERVICE &amp; CUSTOMER EXPERIENCE', [
        ('lucki_pro', 'Lucki Pro', 'توصيل وترحيب وإرشاد، حتى 15 كغ لكل صينية'),
        ('lucki', 'Lucki', 'روبوت توصيل وترويج ذكي'),
        ('kettybot', 'KettyBot', 'توصيل واستقبال مع شاشة إعلانية'),
        ('mini', 'GreetingBot Mini', 'استقبال وإرشاد بشاشة 14 بوصة'),
        ('pepper', 'Pepper', 'روبوت اجتماعي بشري للتفاعل'),
    ]),
    ('روبوتات بشرية ومتنقلة', 'HUMANOID &amp; MOBILE', [
        ('g1', 'Unitree G1', 'روبوت بشري للتعليم والبحث'),
        ('go2', 'Unitree Go2', 'روبوت رباعي الأرجل للبيئات المعقدة'),
    ]),
    ('تقنيات تفاعلية', 'INTERACTIVE TECHNOLOGY', [
        ('ai_sketch_bot', 'AI Sketch Bot', 'ذراع روبوتية ترسم بالذكاء الاصطناعي'),
        ('t_oled_navigator', 'T-OLED Navigator', 'شاشة OLED شفافة متنقلة للمعارض'),
    ]),
    ('حلول التنظيف الذاتي', 'AUTONOMOUS CLEANING', [
        ('scrubber_75', 'Scrubber 75', 'غسيل الأرضيات للمساحات الكبيرة'),
        ('scrubber_50', 'Scrubber 50', 'غسيل ذاتي للأرضيات بالذكاء الاصطناعي'),
        ('phantas', 'Phantas', 'تنظيف مدمج بأربعة أوضاع'),
        ('vacuum_40', 'Vacuum 40', 'شفط ذاتي للسجاد والأرضيات'),
        ('sweeper_111', 'Sweeper 111', 'كنس ذاتي داخلي وخارجي'),
    ]),
]
def card(f, n, d):
    d = re.sub(r'(OLED|15 كغ|14 بوصة)', lambda m: L(m.group(1)) if m.group(1) == 'OLED' else m.group(1), d)
    return f'<div class="card"><div class="ph"><img src="img/{f}.png" alt="{n}"></div><div class="nm">{n}</div><div class="ds">{d}</div></div>'
def label(a, e):
    return f'<div class="lbl"><span class="dot"></span><b>{a}</b>{L(e)}</div>'

fa, fb, fc, fd = FAM
TOP = [58, 106, 154]
p2 = HEAD.format(t='Rent Robots - Page 2') + f'''
<section class="page p2">
  <div class="abs logo">{GREEN}</div>
  <div class="flow">
  <div class="head">
    <h2>الروبوت المناسب لكل عمل</h2>
    <div class="en lat">THE RIGHT ROBOT FOR EVERY BUSINESS</div>
    <p class="sub">من التوصيل والاستقبال إلى التنظيف الذاتي: مجموعة متكاملة من الروبوتات للتأجير أو الشراء.</p>
  </div>
  <div class="ind"><span class="k">القطاعات:</span><span>المطاعم · الفنادق · الرعاية الصحية · التجزئة · التعليم · الفعاليات</span></div>
  <div class="fam">{label(fa[0], fa[1])}<div class="row cols5">{''.join(card(*c) for c in fa[2])}</div></div>
  <div class="fam"><div class="split">
     <div>{label(fb[0], fb[1])}<div class="row">{''.join(card(*c) for c in fb[2])}</div></div>
     <div>{label(fc[0], fc[1])}<div class="row">{''.join(card(*c) for c in fc[2])}</div></div>
  </div></div>
  <div class="fam">{label(fd[0], fd[1])}<div class="row cols5">{''.join(card(*c) for c in fd[2])}</div></div>
  <div class="svc">
    <h3>أكثر من روبوتات. دعم متكامل لأعمالك.{L('MORE THAN ROBOTS. COMPLETE BUSINESS SUPPORT.')}</h3>
  </div>
  </div>
  <div class="abs band">
    <div class="bar"></div>
    <div class="inner">
      <div class="top">
        <div class="cta">
          <div class="q">هل أنت مستعد لإدخال الروبوتات إلى أعمالك؟</div>
          <b>احجز عرضك التجريبي المجاني</b>
          <span class="lat">BOOK YOUR FREE DEMONSTRATION</span>
        </div>
        <div class="contact">
          <div class="co">RENT ROBOTS</div>
          <div class="tel"><span class="k">T</span>00971505792427</div>
          <div class="web"><span class="k">W</span>www.rentrobots.ae</div>
          <div class="mail"><span class="k">E</span>info@rentrrobots.ae</div>
        </div>
      </div>
      <div class="adr"><span class="k">A</span>City Gate Tower - Office # 1703 - 17th Floor Al Ittihad St - Al Mamzar - Sharjah - UAE</div>
    </div>
  </div>
</section></body></html>'''

SERVICES = ['تأجير يومي وأسبوعي', 'شراء وإيجار طويل', 'عرض تجريبي مجاني', 'استشارة وتخطيط',
            'إعداد وتخصيص وبرمجة', 'توصيل وتركيب', 'تدريب ودعم فني', 'عقود صيانة سنوية']
p2 = p2.replace('</h3>\n  </div>', '</h3>\n    <ul>' + ''.join(f'<li>{s}</li>' for s in SERVICES) + '</ul>\n  </div>')

open(os.path.join(H, 'page1.html'), 'w', encoding='utf-8').write(p1)
open(os.path.join(H, 'page2.html'), 'w', encoding='utf-8').write(p2)
print('built page1.html page2.html')
