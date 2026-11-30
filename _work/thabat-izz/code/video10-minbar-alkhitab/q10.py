# VIDEO 10 «منبرُ الخطاب», vertical 1080x1920, 30 fps (owner's brief, 30 Nov). Source: 1280x720 at 15 fps, fixed camera, one take.
# Portrait crop (600 source px wide, x1.8) of the preacher fills the canvas from y 300 down; above and below, the same mosque
# continues as a soft, darkened, colour-matched layer with a fine lattice geometry. The head-top is the zoom anchor, so slow
# push-ins grow the preacher downward and never push him into the words. Words live in the wall space above his head (checked per
# frame against his head and raised hands); safe region x 8-82 %, y 10-82 %. 15 fps frames are held (no interpolation).
# Sections: A warning · B reliance · C THE OATH (peak) · D questions · E conclusion. Uncertain words are not shown (lines10.py {...}).
import sys, os, json, re, difflib
sys.path.insert(0, '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/brand')
_a = list(sys.argv); sys.argv = [_a[0], 'B']
from km import *
sys.argv = _a; A = _a
import mg, subprocess
S = '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/'
Q = os.path.dirname(os.path.abspath(__file__)) + '/'
exec(open(Q + 'lines10.py', encoding='utf-8').read())
W, H, FPS = 1080, 1920, 30; CX = 540
SAFE = (86, 192, 886, 1574)
mg.FONTS['hail'] = S + 'fonts_user/HailElastic-Light.ttf'
mg.FONTS['thm_disp'] = '/home/user/final/handoff/private/fonts/thmanyahserifdisplay-Black.ttf'
IVORY = C('F6F0E2'); INK2 = C('080D18'); STEEL = C('B9C0C8')
BR_T, BR_M, BR_B = C('EED9A8'), C('A97E3C'), C('D9B46E')
NSRC = 1336; SFPS = 15.0
TE = 89.45                                                  # the close starts after the last word has settled (speech ends 88.9)
NF = int((TE + 5.0 + 0.3) * FPS)

class _Src:
    def __init__(s, f): s.f = f; s.cap = None; s.k = -1; s.img = None
    def __getitem__(s, k):
        if k == s.k: return s.img
        if s.cap is None or k < s.k: s.cap = cv2.VideoCapture(s.f); s.k = -1
        while s.k < k:
            ok, im = s.cap.read()
            if not ok: break
            s.k += 1; s.img = im
        return s.img
SRC = _Src(S + 'v1013/h10.mp4')
OPEN = _Src('/home/user/final/Kalima_Muqawama_Brand_Kit/Deliverables/Logo_Animation/KM_Intro_Logo_Opener_5s.mp4')

# ---------------------------------------------------------------- framing: anchor = his head-top (source 620,266) → canvas (540,779)
AX, AY, CY_A, S0 = 620.0, 266.0, 779.0, 1.8
ZK = [(0.0, 1.00), (20.0, 1.05), (22.0, 1.05), (27.0, 1.00), (41.0, 1.00), (46.5, 1.12), (49.8, 1.12), (53.0, 1.06), (71.5, 1.06),
      (88.9, 1.11), (91.0, 1.13)]
def zoom(t):
    for (t0, z0), (t1, z1) in zip(ZK, ZK[1:]):
        if t0 <= t <= t1: return z0 + (z1 - z0) * eio((t - t0) / (t1 - t0))
    return ZK[-1][1]
def to_canvas(t, xs, ys):
    s = S0 * zoom(t); return CX + (np.asarray(xs, float) - AX) * s, CY_A + (np.asarray(ys, float) - AY) * s

def grade(f):
    x = f.astype(np.float32) / 255
    L = (0.114 * x[..., 0] + 0.587 * x[..., 1] + 0.299 * x[..., 2])[..., None]
    x = x + (1 - x) * 0.07 * (1 - L) ** 2                  # keep the dark minbar readable, the wood warm
    x = np.clip((x - 0.5) * 1.04 + 0.5, 0, 1)
    x = np.where(x > 0.9, 0.9 + (x - 0.9) * 0.6, x)        # soft shoulder on the paper and the lit wall
    return x * 255

# lattice geometry: an 8-point star grid (two squares per cell, joined), drawn once
def lattice(w, h, cell=96, r=0.40):
    m = np.zeros((h, w), np.float32)
    for gy in range(-1, h // cell + 2):
        for gx in range(-1, w // cell + 2):
            cx, cy = gx * cell + (cell // 2 if gy % 2 else 0), gy * cell
            for rot in (0, 45):
                th = np.deg2rad(rot + np.array([45, 135, 225, 315])); pts = np.stack([cx + cell * r * np.cos(th), cy + cell * r * np.sin(th)], 1)
                cv2.polylines(m, [(pts * 8).astype(np.int32)], True, 1.0, 1, cv2.LINE_AA, shift=3)
    return cv2.GaussianBlur(m, (0, 0), 0.6)
LAT = lattice(W, H)
yv = np.arange(H, dtype=np.float32)[:, None]
LAT_W = (np.clip((330 - yv) / 140, 0, 1) + np.clip((yv - 1560) / 160, 0, 1)) * 0.20           # only in the extension bands

def plate(t, k):
    kk = min(int(k / FPS * SFPS), NSRC - 1)
    g = grade(SRC[kk])
    # background: the same mosque, enlarged, soft, a little darker, colour kept
    crop = g[:, 418:822]
    bg = cv2.resize(cv2.GaussianBlur(cv2.resize(crop, (68, 120), interpolation=cv2.INTER_AREA), (0, 0), 2.2), (W, H), interpolation=cv2.INTER_CUBIC)
    bg = bg * 0.62 + C('140D0A') * 0.12
    bg = bg + (BR_T - bg) * (LAT * LAT_W)[..., None]
    s = S0 * zoom(t)
    M = np.float32([[s, 0, CX - s * AX], [0, s, CY_A - s * AY]])
    fg = cv2.warpAffine(g, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    top = CY_A - s * AY; bot = CY_A + s * (720 - AY)
    a = (np.clip((yv - top) / 46, 0, 1) * np.clip((bot - yv) / 46, 0, 1))[..., None]
    return bg * (1 - a) + fg * a

# ---------------------------------------------------------------- words and timing
WS = [w for s_ in json.load(open(S + 'v1013/asr/t10.json')) for w in s_['words']]
HAR = re.compile('[ً-ْٰ]')
def norm(w):
    w = HAR.sub('', w); w = re.sub(r'[،,:!؟?.()«»\[\]{}]', '', w); w = re.sub('[أإآ]', 'ا', w); return w.replace('ة', 'ه').replace('ى', 'ي')
TOK = []
for ui, (sec, sty, txt) in enumerate(UNITS):
    _br = False
    for w in txt.split():
        if w == '|': _br = True; continue
        TOK.append(dict(u=ui, w=w.strip('{}'), hide=w.startswith('{'), brk=_br)); _br = False
_a1 = [norm(t_['w']) for t_ in TOK]; _b1 = [norm(w[0]) for w in WS]
_st = [None] * len(TOK)
for blk in difflib.SequenceMatcher(None, _a1, _b1, autojunk=False).get_matching_blocks():
    for k in range(blk.size): _st[blk.a + k] = WS[blk.b + k][1]
_known = [(i, s_) for i, s_ in enumerate(_st) if s_ is not None]
_v = np.interp(range(len(TOK)), [i for i, _ in _known], [s_ for _, s_ in _known])
for i in range(1, len(_v)): _v[i] = max(_v[i], _v[i - 1] + 0.05)
for t_, s_ in zip(TOK, _v): t_['st'] = float(s_)
def vis(ui): return [t_ for t_ in TOK if t_['u'] == ui and not t_['hide']]

# ---------------------------------------------------------------- type
def metal(w, fk, size, top=BR_T, mid=BR_M, bot=BR_B):
    a = rtl_line([(w, (255, 255, 255))], fk, size); al = a[..., 3]; h = al.shape[0]
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    col = np.where(y < 0.5, top + (mid - top) * (y / 0.5), mid + (bot - mid) * ((y - 0.5) / 0.5))
    return np.dstack([np.broadcast_to(col, al.shape + (3,)).copy(), al])
_I = {}
def img(w, fk, size, kind='ivory'):
    key = (w, fk, size, kind)
    if key not in _I:
        if kind == 'bronze': _I[key] = metal(w, fk, size)
        elif kind == 'steel': _I[key] = metal(w, fk, size, C('EEF1F4'), C('8E97A2'), C('C6CCD3'))
        else: _I[key] = rtl_line([(w, IVORY if kind == 'ivory' else kind)], fk, size)
    return _I[key]
_HL = {}
def halo(im, strength=0.70):
    key = (id(im), strength)
    if key not in _HL or _HL[key][0] is not im:
        P = 32; a = np.pad(im[..., 3].astype(np.float32), P)
        g = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))), (0, 0), 13) * strength
        st = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), 1.0) * 0.8
        _HL[key] = (im, np.dstack([np.ones(a.shape + (3,), np.float32) * INK2, np.clip(np.maximum(g, st), 0, 1)]))
    return _HL[key][1]
def put(c, im, x, y, a=1.0, s=1.0, wipe=None, blur=0.0, hs=0.70, shadow=0.0):
    if a <= 0.01: return c
    if shadow > 0:
        c = mg.put(c, np.dstack([np.zeros(im.shape[:2] + (3,), np.float32), im[..., 3]]), x + 5, y + 7, s, a * shadow, blur=3)
    c = mg.put(c, halo(im, hs), x, y, s, a)
    return mg.put(c, im, x, y, s, a, wipe=wipe, blur=blur)
def wl(im): return im.shape[1] - 32
SMALL = {'من', 'في', 'ان', 'الى', 'لا', 'على', 'علي', 'عن', 'يا', 'او', 'ما', 'هل', 'لو', 'قد', 'ثم', 'هذا', 'هذه', 'لك', 'وهو', 'سبيل'}
GLUE = {('في', 'سبيل'), ('سبيل', 'الله'), ('سبيل', 'من'), ('رجل', 'الكهف'), ('تجلب', 'لك'), ('هذا', 'او'), ('او', 'هذا'), ('سبحانه', 'وتعالي'),
        ('بغير', 'حق'), ('في', 'الارض'), ('بإذن', 'الله'), ('باذن', 'الله'), ('رب', 'العالمين'), ('علي', 'راسك'), ('ما', 'شئت')}
def brk_pen(prev, nxt):
    a_, b_ = norm(prev), norm(nxt); p = 0.0
    if a_ in SMALL: p += 3
    if (a_, b_) in GLUE: p += 4
    if b_.startswith('ال') and not a_.startswith(('ال', 'وال')) and prev[-1] not in '،.؟:!': p += 1.2
    if prev[-1] in '،:؟.!': p -= 2.0
    return p
def rows_of(items, maxw, sp):
    forced = [i for i, it in enumerate(items) if it.get('brk') and i > 0]
    if forced: return [items[:forced[0]], items[forced[0]:]]
    L_ = [wl(it['img']) for it in items]; tot = sum(L_) + sp * (len(L_) - 1)
    if tot <= maxw or len(items) < 2: return [items]
    best = None
    for k in range(1, len(items)):
        a_ = sum(L_[:k]) + sp * (k - 1); b_ = sum(L_[k:]) + sp * (len(L_) - k - 1)
        if a_ > maxw or b_ > maxw: continue
        pen = abs(a_ - b_) + 160 * brk_pen(items[k - 1]['w'], items[k]['w'])
        if best is None or pen < best[0]: best = (pen, k)
    k = best[1] if best else len(items) // 2
    return [items[:k], items[k:]]
def lay(row, y, sp, cx=CX):
    tot = sum(wl(it['img']) for it in row) + sp * (len(row) - 1); x = cx + tot / 2
    for it in row: it['x'] = x - wl(it['img']) / 2; it['y'] = y; x -= wl(it['img']) + sp
    return tot
MAXW = 680
def mk(toks, fk, size, kinds=None, sp=None):
    sp = sp if sp is not None else int(size * 0.26)
    return [dict(w=t_['w'], st=t_['st'], brk=t_.get('brk', False), fk=fk, size=size, kind=(kinds or {}).get(i, 'ivory'), img=img(t_['w'], fk, size, (kinds or {}).get(i, 'ivory'))) for i, t_ in enumerate(toks)], sp
def fit_line(toks, fk, size, kinds=None, maxw=MAXW):
    while True:
        its, sp = mk(toks, fk, size, kinds)
        if sum(wl(i['img']) for i in its) + sp * (len(its) - 1) <= maxw or size < 52: return its, sp
        size -= 4

# ---------------------------------------------------------------- units → lines
# each line: dict(items, y, enter, t_in, t_out, extra...)
UN = []
for ui, (sec, sty, txt) in enumerate(UNITS):
    v = vis(ui); L = []
    if sty in ('plain', 'quiet'):
        for size in ((72,) if sty == 'quiet' else (80, 74, 68, 62)):       # a smaller size before a bad line break
            its, sp = mk(v, 'hail', size); rows = rows_of(its, MAXW, sp)
            if len(rows) == 1 or brk_pen(rows[0][-1]['w'], rows[1][0]['w']) <= 0.5: break
        ys = [455] if len(rows) == 1 else [395, 500]
        for r, y in zip(rows, ys): lay(r, y, sp); L.append(dict(items=r, y=y, enter='words'))
    elif sty == 'powder':
        a, sp = mk(v[:5], 'hail', 80); lay(a, 380, sp); L.append(dict(items=a, y=380, enter='words'))
        b, sp = mk(v[5:], 'thm_disp', 116, {0: 'bronze', 1: 'bronze'}); w_ = lay(b, 505, 30); L.append(dict(items=b, y=505, enter='iris', dur=0.7, hair=w_))
    elif sty == 'unjust':
        a, sp = mk(v[:3], 'thm_disp', 92); lay(a, 380, sp); L.append(dict(items=a, y=380, enter='wipe', dur=0.8))
        b, sp = mk(v[3:], 'thm_disp', 96, {1: 'bronze', 3: 'bronze'}); lay(b, 505, 26)
        for it in b:
            if it['w'].startswith('لأنك'): it.update(fk='hail', size=78, kind='ivory'); it['img'] = img(it['w'], 'hail', 78)
        L.append(dict(items=b, y=505, enter='cut'))
    elif sty == 'taiz':
        a, sp = mk(v[:3], 'hail', 80); lay(a, 385, sp); L.append(dict(items=a, y=385, enter='words'))
        b, sp = mk(v[3:], 'thm_disp', 116); w_ = lay(b, 505, 30); L.append(dict(items=b, y=505, enter='settle', dur=0.9, rule=w_))
    elif sty == 'whom':
        a, sp = mk(v[:1], 'thm_disp', 128); lay(a, 400, sp); L.append(dict(items=a, y=400, enter='pop', lift=-30))
        b, sp = mk(v[1:], 'thm_disp', 108, {1: 'bronze', 2: 'bronze'}); lay(b, 515, sp); L.append(dict(items=b, y=515, enter='strong'))
    elif sty == 'rely':
        a, sp = mk(v[:5], 'thm_disp', 96, {4: 'bronze'}); lay(a, 400, sp); L.append(dict(items=a, y=400, enter='calm', dur=0.9))
        b, sp = mk(v[5:], 'hail', 66); lay(b, 500, sp); L.append(dict(items=b, y=500, enter='calm', dur=0.9))
    elif sty == 'four':
        for j, (y, mot) in enumerate(((345, 'slide'), (445, 'recede'), (545, 'still'))):
            its, sp = mk(v[2 * j:2 * j + 2], 'thm_disp', 84, {1: 'bronze'}); lay(its, y, 24); L.append(dict(items=its, y=y, enter=mot, dur=0.6))
    elif sty == 'withus':
        a, sp = mk(v[:3], 'thm_disp', 104, {2: 'bronze'}); lay(a, 410, sp); L.append(dict(items=a, y=410, enter='calm', dur=0.7))
        b, sp = mk(v[3:], 'hail', 66); lay(b, 510, sp); L.append(dict(items=b, y=510, enter='calm', dur=0.7))
    elif sty == 'oath':                                      # «أقسم بالله» stays; three large beats follow one another
        hd, sp = mk(v[:2], 'thm_disp', 92, {0: 'bronze', 1: 'bronze'}); lay(hd, 285, sp); L.append(dict(items=hd, y=285, enter='iris', dur=0.6, star=True))
        beats = [((2, 5), (5, 7), 100, 108), ((7, 10), (10, 12), 100, 108), ((12, 17), (17, 19), 92, 120)]
        for j, ((a0, a1), (b0, b1), sa, sb) in enumerate(beats):
            nxt = v[beats[j + 1][0][0]]['st'] - 0.14 if j < 2 else None
            ra, sp = fit_line(v[a0:a1], 'thm_disp', sa); lay(ra, 405, sp)
            rb, sp = fit_line(v[b0:b1], 'thm_disp', sb, {1: 'bronze'}); lay(rb, 518, sp)
            L.append(dict(items=ra, y=405, enter='oath', dur=0.5, t_out=nxt, exit='recede', beat=j))
            L.append(dict(items=rb, y=518, enter='oath', dur=0.5, t_out=nxt, exit='recede', beat=j))
    elif sty == 'cause':
        anc, sp = mk(v[:3], 'thm_disp', 84, {0: 'bronze', 1: 'bronze', 2: 'bronze'}); lay(anc, 375, sp)
        q2 = v[4:7]
        L.append(dict(items=anc, y=375, enter='calm', dur=0.5, pulse=q2[0]['st']))
        c1, sp = mk(v[3:4], 'thm_disp', 108); lay(c1, 495, sp)
        c2, sp = fit_line(v[7:11], 'thm_disp', 88); lay(c2, 495, sp)
        c3, sp = fit_line(v[11:15], 'thm_disp', 84); lay(c3, 495, sp)
        L.append(dict(items=c1, y=495, enter='rise', dur=0.45, t_out=c2[0]['st'] - 0.12))
        L.append(dict(items=c2, y=495, enter='rise', dur=0.45, t_out=c3[0]['st'] - 0.12))
        L.append(dict(items=c3, y=495, enter='rise', dur=0.45))
    elif sty == 'master':
        a = v[:9]; b = v[9:]
        ia, sp = mk(a, 'hail', 76);
        for it in ia:
            if norm(it['w']) == 'سيدا': it.update(fk='thm_disp', size=92, kind='bronze'); it['img'] = img(it['w'], 'thm_disp', 92, 'bronze')
        rows = rows_of(ia, MAXW, sp)
        for r, y in zip(rows, (390, 490)): lay(r, y, sp); L.append(dict(items=r, y=y, enter='words', t_out=b[0]['st'] - 0.1))
        ib, sp = mk(b[:4], 'hail', 76)
        for it in ib:
            if norm(it['w']) == 'سيدا': it.update(fk='thm_disp', size=96, kind='bronze'); it['img'] = img(it['w'], 'thm_disp', 96, 'bronze')
        lay(ib, 385, sp); L.append(dict(items=ib, y=385, enter='words'))
        ic, sp = mk(b[4:], 'hail', 72, {1: 'steel'}); ic[1].update(fk='thm_disp', size=80, kind='steel'); ic[1]['img'] = img(ic[1]['w'], 'thm_disp', 80, 'steel'); lay(ic, 520, sp)
        L.append(dict(items=ic, y=520, enter='sinkin', dur=0.6))
    elif sty == 'subhan':
        a, sp = mk(v, 'thm_disp', 104); lay(a, 450, sp); L.append(dict(items=a, y=450, enter='calm', dur=0.5))
    elif sty == 'paths':
        a, sp = mk(v[:6], 'hail', 66); lay(a, 300, sp); L.append(dict(items=a, y=300, enter='words'))
        g, sp = mk(v[6:9], 'thm_disp', 104, {0: 'bronze', 1: 'bronze', 2: 'bronze'}); w_ = lay(g, 395, sp); L.append(dict(items=g, y=395, enter='iris', dur=0.6, hair=w_))
        f, sp = mk(v[9:11], 'hail', 64); lay(f, 488, sp); L.append(dict(items=f, y=488, enter='words'))
        parts = [v[11:14], v[14:17], v[17:22]]
        for j, p in enumerate(parts):
            its, sp = fit_line(p, 'thm_disp', 80, {i: 'steel' for i in range(2, len(p))}); lay(its, 568, sp)
            L.append(dict(items=its, y=568, enter='rise', dur=0.4, t_out=(parts[j + 1][0]['st'] - 0.1) if j < 2 else None))
    elif sty == 'final':
        hd, sp = mk(v[:2], 'thm_disp', 108); lay(hd, 290, sp); L.append(dict(items=hd, y=290, enter='iris', dur=0.7, star=True))
        for (i0, i1), y, size in (((2, 4), 395, 90), ((4, 6), 487, 90), ((6, 11), 575, 72)):
            ks = {1: 'bronze'} if i1 - i0 == 2 else {1: 'bronze', 2: 'bronze'}
            its, sp = fit_line(v[i0:i1], 'thm_disp', size, ks); lay(its, y, sp); L.append(dict(items=its, y=y, enter='oath', dur=0.5, depth=True))
    for l in L:                                              # keep every line inside the safe width (shrink, never wrap a designed line)
        for _ in range(8):
            x0_ = min(it['x'] - wl(it['img']) / 2 for it in l['items']); x1_ = max(it['x'] + wl(it['img']) / 2 for it in l['items'])
            if x1_ - x0_ <= MAXW: break
            f_ = MAXW / (x1_ - x0_) * 0.98
            for it in l['items']:
                if 'fk' in it:
                    it['size'] = int(it['size'] * f_); it['img'] = img(it['w'], it['fk'], it['size'], it['kind'])
                else: it['img'] = cv2.resize(it['img'], None, fx=f_, fy=f_, interpolation=cv2.INTER_AREA)
            lay(l['items'], l['y'], max(14, int(np.median([it.get('size', 80) for it in l['items']]) * 0.26)))
    t0 = min(it['st'] for l in L for it in l['items']) - 0.1
    for l in L: l['t_in'] = min(it['st'] for it in l['items']) - 0.08
    UN.append(dict(sec=sec, sty=sty, lines=L, t0=t0))
for i, u in enumerate(UN):
    nxt = UN[i + 1]['t0'] if i + 1 < len(UN) else TE + 0.6
    last = max(it['st'] for l in u['lines'] for it in l['items'])
    u['t1'] = min(nxt - 0.06, max(last + 2.4, last + 0.8)) if i + 1 < len(UN) else TE + 0.6
    if i + 1 < len(UN): u['t1'] = max(u['t1'], min(last + 0.45, nxt - 0.06))
    for l in u['lines']:
        if l.get('t_out') is None: l['t_out'] = u['t1']

# ---------------------------------------------------------------- effects
def star_iris(im, p):
    h, w = im.shape[:2]; r = (np.hypot(w, h) / 2 + 20) * ease(p); m = np.zeros((h, w), np.float32)
    for rot in (0, 45):
        th = np.deg2rad(rot + np.array([45, 135, 225, 315])); pts = np.stack([w / 2 + r * np.cos(th), h / 2 + r * np.sin(th)], 1)
        cv2.fillConvexPoly(m, (pts * 4).astype(np.int32), 1.0, cv2.LINE_AA, shift=2)
    m = cv2.GaussianBlur(m, (0, 0), 2.0); out = im.copy(); out[..., 3] = im[..., 3] * m; return out
def star(c, x, y, r, col, a):
    m = np.zeros(c.shape[:2], np.float32)
    for rot in (0, 45):
        th = np.deg2rad(rot + np.array([45, 135, 225, 315])); pts = np.stack([x + r * np.cos(th), y + r * np.sin(th)], 1)
        cv2.fillConvexPoly(m, (pts * 4).astype(np.int32), 1.0, cv2.LINE_AA, shift=2)
    return c + (col - c) * (m * a)[..., None]
def sheen(im, p):
    w = im.shape[1]; band = np.exp(-((np.arange(w, dtype=np.float32) - w * (1.2 - 1.4 * p)) / (w * 0.10)) ** 2)
    return np.dstack([np.ones(im.shape[:2] + (3,), np.float32) * C('FFF3D6'), im[..., 3] * band[None, :]])
def cutmask(im, p):
    """the word rises out of a hard horizontal edge (deliberate, not floating)"""
    h = im.shape[0]; edge = h * (1 - ease(np.clip(p, 0, 1))); out = np.zeros_like(im)
    sh = int(round(edge))
    if sh < h: out[:h - sh] = im[sh:]
    return out
def line_box(l):
    xs0 = [it['x'] - wl(it['img']) / 2 for it in l['items']]; xs1 = [it['x'] + wl(it['img']) / 2 for it in l['items']]
    hh = max(it['img'].shape[0] for it in l['items']) / 2 - 14
    return min(xs0), l['y'] - hh, max(xs1), l['y'] + hh

def draw_line(c, l, t, sec):
    fo = 1 - ease(seg(t, l['t_out'], l['t_out'] + 0.22))
    if fo <= 0.01 or t < l['t_in'] - 0.05: return c
    if l.get('exit') == 'recede' and t > l['t_out']:
        p = ease(seg(t, l['t_out'], l['t_out'] + 0.22)); s_ = 1 - 0.1 * p
        for it in l['items']: c = put(c, it['img'], CX + (it['x'] - CX) * s_, it['y'] - 18 * p, 1 - p, s_)
        return c
    en = l['enter']; q0 = t - l['t_in']; dur = l.get('dur', 0.5)
    if en in ('words', 'rise'):
        for it in l['items']:
            q = t - it['st'] + 0.08 if en == 'words' else q0
            if q <= 0: continue
            p = ease(q / (0.25 if en == 'words' else dur)); c = put(c, it['img'], it['x'], it['y'] + 12 * (1 - p), min(1, q / 0.18) * fo)
    elif en == 'iris':
        for it in l['items']:
            p = q0 / dur; im = star_iris(it['img'], p) if p < 1 else it['img']; c = put(c, im, it['x'], it['y'], fo, hs=0.75)
        if l.get('hair'):
            hw = (l['hair'] / 2 + 30) * ease(seg(t, l['t_in'] + 0.2, l['t_in'] + 0.9)); yh = l['y'] + 64
            if hw > 3: c = hair(c, CX - hw, yh, CX - 14, yh, BR_M, 0.85 * fo, 2); c = hair(c, CX + 14, yh, CX + hw, yh, BR_M, 0.85 * fo, 2); c = star(c, CX, yh, 6, BR_T, 0.9 * fo)
        if l.get('star'):
            p = ease(seg(t, l['t_in'], l['t_in'] + 0.8)); x0, y0, x1, y1 = line_box(l)
            for sg in (-1, 1):
                xe = CX + sg * ((x1 - x0) / 2 + 36); c = star(c, xe, l['y'] + 4, 7 * p, BR_T, 0.95 * fo)
                c = hair(c, xe + sg * 14, l['y'] + 4, xe + sg * (14 + 70 * p), l['y'] + 4, BR_M, 0.8 * fo, 2)
    elif en == 'wipe':
        for it in l['items']: c = put(c, it['img'], it['x'], it['y'], fo, wipe=ease(q0 / dur))
    elif en == 'cut':
        for it in l['items']:
            q = t - it['st'] + 0.08
            if q <= 0: continue
            strong = it['img'].shape[0] > 140
            if strong:
                c = put(c, cutmask(it['img'], q / 0.28), it['x'], it['y'], fo)
                p = seg(q, 0.0, 0.28); hw = wl(it['img']) / 2 + 8
                if p < 1: c = hair(c, it['x'] - hw, it['y'] + 44, it['x'] + hw, it['y'] + 44, BR_T, 0.9 * (1 - p) * fo, 2)
            else: c = put(c, it['img'], it['x'], it['y'], min(1, q / 0.2) * fo)
    elif en == 'settle':
        p = ease(q0 / dur); s = 1.05 - 0.05 * p
        for it in l['items']: c = put(c, it['img'], CX + (it['x'] - CX) * s, it['y'], min(1, q0 / 0.4) * fo, s)
        if l.get('rule'):
            hw = (l['rule'] / 2 + 34) * ease(seg(t, l['t_in'] + 0.3, l['t_in'] + 1.1)); yh = l['y'] + 66
            if hw > 3: c = hair(c, CX - hw, yh, CX + hw, yh, BR_M, 0.85 * fo, 2)
            c = star(c, CX, l['y'] - 84, 8 * ease(seg(t, l['t_in'] + 0.5, l['t_in'] + 1.0)), BR_T, 0.9 * fo)
    elif en == 'pop':
        p = ease(q0 / 0.3); lift = l.get('lift', 0) * ease(seg(t, l.get('lift_t', 0), l.get('lift_t', 0) + 0.4)) if l.get('lift_t') else 0
        for it in l['items']: c = put(c, it['img'], it['x'], it['y'] + lift, min(1, q0 / 0.12) * fo, 1.14 - 0.14 * p, hs=0.8)
    elif en == 'strong':
        p = ease(q0 / 0.4)
        for it in l['items']: c = put(c, it['img'], it['x'], it['y'] + 22 * (1 - p), min(1, q0 / 0.2) * fo, 1.0, hs=0.8, shadow=0.35 * p)
    elif en == 'calm':
        p = ease(q0 / dur)
        for it in l['items']: c = put(c, it['img'], it['x'], it['y'] + 8 * (1 - p), min(1, q0 / dur) * fo)
        if l.get('pulse') and t >= l['pulse']:
            pu = np.exp(-((t - l['pulse'] - 0.2) / 0.22) ** 2)
            for it in l['items']: c = mg.put(c, sheen(it['img'], seg(t, l['pulse'], l['pulse'] + 0.6)), it['x'], it['y'], 1.0, 0.5 * pu * fo)
    elif en in ('slide', 'recede', 'still'):
        p = ease(q0 / dur)
        for it in l['items']:
            if en == 'slide': c = put(c, it['img'], it['x'] + 50 * (1 - p), it['y'], min(1, q0 / 0.3) * fo)
            elif en == 'recede': c = put(c, it['img'], CX + (it['x'] - CX) * (1.08 - 0.08 * p), it['y'], min(1, q0 / 0.3) * fo * (1 - 0.12 * p), 1.08 - 0.08 * p)
            else: c = put(c, it['img'], it['x'], it['y'], min(1, q0 / 0.5) * fo * 0.94)
    elif en == 'sinkin':
        p = ease(q0 / dur)
        for it in l['items']: c = put(c, it['img'], it['x'], it['y'] - 16 * (1 - p) + 6 * ease(seg(q0, 0.6, 1.4)), min(1, q0 / 0.25) * fo)
    elif en == 'oath':
        p = ease(q0 / dur)
        for it in l['items']:
            q = t - it['st'] + 0.08
            if q <= 0: continue
            pw = ease(q / 0.32); c = put(c, it['img'], it['x'], it['y'] + 10 * (1 - pw), min(1, q / 0.2) * fo, 1.0, hs=0.78, shadow=0.42 * pw)
    return c

def deco(c, u, t):
    sty = u['sty']
    if sty == 'oath':                                       # the third beat is the fullest: a fine gold frame draws around it, light passes on «اليوم»
        L = u['lines']; fo = 1 - ease(seg(t, u['t1'], u['t1'] + 0.3)); b2 = [l for l in L if l.get('beat') == 2]
        p = ease(seg(t, b2[0]['t_in'] + 0.2, b2[0]['t_in'] + 1.4))
        if p > 0.01:
            bx = [line_box(l) for l in b2]; x0 = max(min(b[0] for b in bx) - 40, SAFE[0] + 12); x1 = min(max(b[2] for b in bx) + 40, SAFE[2] - 12)
            y0, y1 = 348, 600; hh = (y1 - y0) * p
            c = hair(c, x0, y1, x0, y1 - hh, BR_M, 0.85 * fo, 2); c = hair(c, x1, y1, x1, y1 - hh, BR_M, 0.85 * fo, 2)
            c = hair(c, x0, y1, x0 + (x1 - x0) / 2 * p, y1, BR_M, 0.85 * fo, 2); c = hair(c, x1, y1, x1 - (x1 - x0) / 2 * p, y1, BR_M, 0.85 * fo, 2)
            c = star(c, CX, y1, 7 * p, BR_T, 0.95 * fo)
        for l in L:
            if l.get('beat') is None or l['y'] != 518: continue
            it = l['items'][-1]; ps = seg(t, it['st'] + 0.25, it['st'] + 0.95)
            if 0 < ps < 1 and t < l['t_out']: c = mg.put(c, sheen(it['img'], ps), it['x'], it['y'], 1.0, 0.6)
    if sty == 'final':
        L = u['lines']; p = ease(seg(t, L[3]['t_in'] + 0.4, L[3]['t_in'] + 1.6)); fo = 1 - ease(seg(t, TE + 0.3, TE + 0.9))
        if p > 0.01:
            c = hair(c, CX - 300 * p, 640, CX - 16, 640, BR_M, 0.85 * fo, 2); c = hair(c, CX + 16, 640, CX + 300 * p, 640, BR_M, 0.85 * fo, 2)
            c = star(c, CX, 640, 8 * p, BR_T, 0.95 * fo)
    return c

CREDIT = rtl_line([('المصدر: المقطع المتداول', C('E2D5BC'))], 'plex', 28)
LOGO = logo_rgba(108)
def frame(k, cover=None):
    t = k / FPS
    c = plate(t, k)
    if cover is None:
        for u in UN:
            if not (u['t0'] - 0.2 <= t < u['t1'] + 0.4): continue
            for l in u['lines']:
                c = draw_line(c, l, t, u['sec'])
                if l is u['lines'][0] and u['sty'] == 'whom' and t >= u['lines'][1]['t_in']: pass
            c = deco(c, u, t)
    # credit fades while the oath and the final question use the top of the wall
    busy = max([ease(seg(t, u['t0'] - 0.4, u['t0'])) * (1 - ease(seg(t, u['t1'], u['t1'] + 0.4))) for u in UN if u['sec'] in 'CE'] + [0.0])
    ca = ease(seg(t, 0.5, 1.2)) * (1 - busy) * (1 - ease(seg(t, TE, TE + 0.5)))
    if cover is not None: ca = 0.0
    if ca > 0.01: c = put(c, CREDIT, 226 + wl(CREDIT) / 2, 262, ca * 0.92, hs=0.6)
    la = 1 - ease(seg(t, TE, TE + 0.6))
    if la > 0.01: c = mg.put(c, LOGO, 152, 262, 1.0, la)
    if t >= TE:
        p = ease(seg(t, TE, TE + 1.3)); op = OPEN[int(np.clip((t - TE) * 30, 0, 149))].astype(np.float32)
        c = cv2.GaussianBlur(c, (0, 0), 0.1 + 6 * p) * (1 - p) + op * p if p < 1 else op
    return c

NOISE = [np.random.default_rng(i).standard_normal((H, W, 1)).astype(np.float32) * 1.4 for i in range(4)]
def final_frame(k): return np.clip(frame(k) + NOISE[k % 4], 0, 255).astype(np.uint8)

# whom: «ممّن؟» lifts when the answer comes
for u in UN:
    if u['sty'] == 'whom': u['lines'][0]['lift_t'] = u['lines'][1]['t_in'] - 0.1

OCC = json.load(open(Q + 'occ.json'))                      # per source frame, per 40-px column: top of head/arms (source y)
def check():
    bad = []; worst = 1e9
    for k in range(0, int(TE * FPS), 2):
        t = k / FPS; kk = min(int(t * SFPS), NSRC - 1); occ = OCC[kk]
        for u in UN:
            if not (u['t0'] <= t < u['t1']): continue
            for l in u['lines']:
                if not (l['t_in'] <= t < l['t_out']): continue
                x0, y0, x1, y1 = line_box(l)
                for b in range(32):
                    if occ[b] >= 720: continue
                    sx0, sx1 = b * 40, b * 40 + 40
                    cx0, _ = to_canvas(t, sx0, 0); cx1, _ = to_canvas(t, sx1, 0)
                    if cx1 < x0 or cx0 > x1: continue
                    _, cy = to_canvas(t, 0, occ[b]); gap = cy - y1; worst = min(worst, gap)
                    if gap < 12: bad.append((round(t, 2), u['sty'], int(l['y']), int(cy)))
                if x0 < SAFE[0] or x1 > SAFE[2] or y0 < SAFE[1]: bad.append((round(t, 2), u['sty'], 'outside safe', int(x0), int(x1), int(y0)))
    return worst, bad

if __name__ == '__main__':
    if A[1] == 'plan':
        for u in UN: print(round(u['t0'], 2), round(u['t1'], 2), u['sec'], u['sty'], ' | '.join(' '.join(it['w'] for it in l['items']) for l in u['lines']))
    elif A[1] == 'check':
        w, b = check(); print('closest text-to-head/hand gap', round(w, 1), 'px; problems:', len(b)); print(b[:30])
    elif A[1] == 'still':
        os.makedirs(Q + 'st', exist_ok=True); tiles = []
        for ts in [float(x) for x in A[2:]]:
            im = final_frame(int(round(ts * FPS))); cv2.imwrite(Q + f'st/s_{ts:05.2f}.jpg', im); tiles.append(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA))
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(Q + 'st/sheet.jpg', np.vstack([np.hstack(tiles[i:i + 8]) for i in range(0, len(tiles), 8)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    elif A[1] == 'render':
        part, n = int(A[2]), int(A[3]); a = part * NF // n; b = (part + 1) * NF // n
        os.makedirs(Q + 'parts', exist_ok=True)
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-pix_fmt', 'yuv420p', Q + f'parts/p{part}.mp4'], stdin=subprocess.PIPE)
        for k in range(a, b):
            pr.stdin.write(final_frame(k).tobytes())
            if (k - a) % 300 == 0: print(part, k - a, '/', b - a, flush=True)
        pr.stdin.close(); pr.wait(); print('done', part)

# ---------------------------------------------------------------- covers (real frames; his own words; inside the safe region)
def _row(words, fk, size, kinds, y, cx=CX):
    toks = [dict(w=w, st=0) for w in words]; its, sp = fit_line(toks, fk, size, kinds); lay(its, y, sp, cx); return its
def _draw(c, its, hs=0.78, shadow=0.35):
    for it in its: c = put(c, it['img'], it['x'], it['y'], 1.0, hs=hs, shadow=shadow)
    return c
def make_cover(kind):
    if kind == 'C2':                                        # architectural: the preacher inside a pointed arch cut from the lattice
        c = cv2.resize(archive_ground(H // 4, W // 4), (W, H), interpolation=cv2.INTER_CUBIC) * 0.95
        c = c + (BR_T - c) * (LAT * 0.16)[..., None]
        f = plate(37.5, int(37.5 * FPS)); m = np.zeros((H, W), np.float32)
        x0, x1, ys, yb = 170, 910, 860, 1570; xm = (x0 + x1) / 2; r = (x1 - x0) * 0.86
        th = np.linspace(0, 1, 60)
        left = [(x0 + (xm - x0) * (1 - np.cos(a * np.pi / 2.4)) / (1 - np.cos(np.pi / 2.4)), ys - 230 * np.sin(a * np.pi / 2)) for a in th]
        pts = [(x0, yb)] + left + [(2 * xm - x, y) for x, y in left[::-1]] + [(x1, yb)]
        cv2.fillPoly(m, [(np.array(pts) * 4).astype(np.int32)], 1.0, cv2.LINE_AA, shift=2)
        m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]; c = c * (1 - m) + f * m
        for p, q in zip(pts[1:-2], pts[2:-1]): c = hair(c, p[0], p[1], q[0], q[1], BR_M, 1.0, 3)
        c = hair(c, x0, pts[1][1], x0, yb, BR_M, 1.0, 3); c = hair(c, x1, pts[1][1], x1, yb, BR_M, 1.0, 3); c = hair(c, x0, yb, x1, yb, BR_M, 1.0, 3)
        c = _draw(c, _row(['في', 'سبيل', 'مَن'], 'thm_disp', 92, {0: 'bronze', 1: 'bronze', 2: 'bronze'}, 420))
        c = _draw(c, _row(['تقاتل؟'], 'thm_disp', 150, None, 545))
    else:
        t = {'C1': 37.5, 'C3': 86.0, 'C4': 46.0}[kind]; c = plate(t, int(t * FPS))
        if kind == 'C1':
            c = _draw(c, _row(['لن', 'نركن', 'إلا', 'على', 'الله'], 'thm_disp', 112, {4: 'bronze'}, 430))
            c = hair(c, CX - 240, 520, CX + 240, 520, BR_M, 0.9, 2); c = star(c, CX, 520, 7, BR_T, 0.95)
        elif kind == 'C3':
            c = _draw(c, _row(['فأيّ', 'الفريقين'], 'thm_disp', 124, None, 375))
            c = _draw(c, _row(['أحقّ', 'بالنصر؟'], 'thm_disp', 136, {1: 'bronze'}, 515))
        else:
            c = _draw(c, _row(['أقسم', 'بالله'], 'thm_disp', 88, {0: 'bronze', 1: 'bronze'}, 300))
            c = _draw(c, _row(['ما', 'رأيت', 'ثباتاً'], 'thm_disp', 112, None, 418))
            c = _draw(c, _row(['كثبات', 'اليوم'], 'thm_disp', 128, {1: 'bronze'}, 540))
            for sg in (-1, 1): c = star(c, CX + sg * 180, 304, 7, BR_T, 0.95)
    c = mg.put(c, LOGO, 152, 262, 1.0, 1.0)
    return np.clip(c + NOISE[0], 0, 255).astype(np.uint8)

# Reels interface simulation for QC (never in the export)
def reels_overlay(im):
    o = im.astype(np.float32).copy(); sh = np.zeros_like(o)
    cv2.rectangle(sh, (0, 0), (W, 175), (40, 40, 40), -1)                                # header
    cv2.rectangle(sh, (0, 1580), (W, H), (40, 40, 40), -1)                               # description, account, audio
    for j in range(5): cv2.rectangle(sh, (950, 1040 + j * 120), (1040, 1120 + j * 120), (40, 40, 40), -1)   # right buttons
    m = (sh.sum(2, keepdims=True) > 0).astype(np.float32); o = o * (1 - 0.55 * m) + sh * 0.55 * m
    x0, y0, x1, y1 = SAFE; cv2.rectangle(o, (x0, y0), (x1, y1), (0, 255, 255), 3)
    return np.clip(o, 0, 255).astype(np.uint8)

if __name__ == '__main__' and A[1] == 'covers':
    od = A[2]; os.makedirs(od, exist_ok=True); tiles = []
    for kd, nm in (('C4', 'cover-A-oath-selected'), ('C1', 'cover-B-speaker'), ('C2', 'cover-C-lattice-arch'), ('C3', 'cover-D-final-question')):
        im = make_cover(kd); cv2.imwrite(f'{od}/{nm}.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 93]); tiles.append(cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA))
    cv2.imwrite(Q + 'covsheet.jpg', np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 88])
if __name__ == '__main__' and A[1] == 'qc':
    tiles = []
    for ts in [float(x) for x in A[2:]]:
        tiles.append(cv2.resize(reels_overlay(final_frame(int(round(ts * FPS)))), (300, 533), interpolation=cv2.INTER_AREA))
    while len(tiles) % 6: tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(Q + 'qc_reels.jpg', np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
