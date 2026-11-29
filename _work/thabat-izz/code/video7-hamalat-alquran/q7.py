# VIDEO 7 «حَمَلَةُ القُرآن | حديثُ الليل», vertical 1080x1920, 30 fps (owner's brief, 29 Nov).
# The real night two-shot (640x360) stays whole, as one 16:9 window (y 904-1512) on a soft, darkened navy continuation of the same
# cabin. Every word lives in the space above the window, so nothing can touch a face. Speaker-aware framing (slow reframes toward
# whoever speaks, a hold for the self-criticism), a soft lighting lean toward the speaker, «أبو فاروق» tag at the handover.
# The inserted portrait (3.47-12.5 s) is lifted out of the cabin (clean plate) and presented as a framed archival photograph, no name.
# Captions: Hail Elastic, phrase by phrase, word by word. Featured moments (Thmanyah / Amiri Quran) in the upper zone, each with its
# own motion: line of light, progression, verse descending with light, rise/sink pair, engraved reveal, letter assembly, depth.
# Ends with a calm close into the brand intro (silent outro). Edit wording in lines7.py and re-render.
import sys, os, json, re, difflib
sys.path.insert(0, '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/brand')
_a = list(sys.argv); sys.argv = [_a[0], 'B']
from km import *
sys.argv = _a; A = _a
import mg, subprocess
S = '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/'
Q = os.path.dirname(os.path.abspath(__file__)) + '/'
exec(open(Q + 'lines7.py', encoding='utf-8').read())
W, H, FPS = 1080, 1920, 30; CX = 540
mg.FONTS['hail'] = S + 'fonts_user/HailElastic-Light.ttf'
mg.FONTS['thm_disp'] = '/home/user/final/handoff/private/fonts/thmanyahserifdisplay-Black.ttf'
mg.FONTS['amiriq'] = '/home/user/final/kahlani/fonts/g_AmiriQuran-Regular.ttf'
IVORY = C('F4EEDF'); INK2 = C('080D18'); PARCHQ = C('F3E7C8'); STEEL = C('B4BCC6')
BR_T, BR_M, BR_B = C('EED9A8'), C('A97E3C'), C('D9B46E')

SRC_LAST = 6387                                            # 212.9 s: the last clean frame (the take ends 213.0)
TE = 213.30                                                # the close begins after the last word has held
NF = int((TE + 5.0 + 0.3) * FPS)
OY, WH_ = 904, 608                                         # the 16:9 window on the canvas
SC0 = W / 640.0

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
SRC = _Src(S + 'v69/h7.mp4')
OPEN = _Src('/home/user/final/Kalima_Muqawama_Brand_Kit/Deliverables/Logo_Animation/KM_Intro_Logo_Opener_5s.mp4')

# ---------------------------------------------------------------- the inserted portrait: lift it out of the cabin
PH0, PH1 = 104, 374                                        # frames where the source shows the portrait
PBX = (236, 0, 392, 207)                                   # its box in the source (x0, y0, x1, y1), with a margin
def _median(ks):
    cap = cv2.VideoCapture(S + 'v69/h7.mp4'); out = []
    for k in range(max(ks) + 1):
        ok, f = cap.read()
        if k in ks: out.append(f.astype(np.float32))
    return np.median(np.stack(out), 0)
_PL = {}
def plates():
    if not _PL:
        fn = Q + 'plates.npz'
        if os.path.exists(fn): z = np.load(fn); _PL['pre'], _PL['post'] = z['pre'], z['post']
        else:
            _PL['pre'] = _median(set(range(40, 104, 2))); _PL['post'] = _median(set(range(376, 440, 2)))
            np.savez(fn, pre=_PL['pre'], post=_PL['post'])
    return _PL['pre'], _PL['post']
_RING = None
def unplate(f, k):
    """replace the portrait box with the clean cabin (interpolated before/after plates, gain-matched on a ring around the box)"""
    global _RING
    pre, post = plates(); w = (k - PH0) / float(PH1 - PH0)
    P = pre * (1 - w) + post * w
    x0, y0, x1, y1 = PBX
    if _RING is None:
        r = np.zeros(f.shape[:2], np.uint8); r[max(0, y0 - 10):y1 + 10, x0 - 10:x1 + 10] = 1; r[y0:y1, x0:x1] = 0; _RING = r.astype(bool)
    ff = f.astype(np.float32)
    g = (ff[_RING].mean(0) + 1) / (P[_RING].mean(0) + 1)
    patch = P[y0:y1, x0:x1] * g
    m = np.ones((y1 - y0, x1 - x0), np.float32)
    fe = 4
    for i in range(fe):
        v = (i + 0.5) / fe
        m[:, i] = np.minimum(m[:, i], 1); m[i, :] = m[i, :]                 # keep full replacement inside the box
    out = ff.copy(); out[y0:y1, x0:x1] = patch
    # soften the seam: blend 4 px outside the box
    band = np.zeros(f.shape[:2], np.float32); band[max(0, y0 - 4):y1 + 4, x0 - 4:x1 + 4] = 1
    band = cv2.GaussianBlur(band, (0, 0), 2.0); band[y0:y1, x0:x1] = 1
    full = ff.copy(); full[max(0, y0 - 4):y1 + 4, x0 - 4:x1 + 4] = (P[max(0, y0 - 4):y1 + 4, x0 - 4:x1 + 4] * g)
    return np.clip(ff * (1 - band[..., None]) + full * band[..., None], 0, 255)

PHOTO = None
def photo():
    global PHOTO
    if PHOTO is None:
        f = SRC[220]; PHOTO = f[3:204, 239:389].astype(np.float32)               # the portrait as the source shows it (150x201)
    return PHOTO

# ---------------------------------------------------------------- grade and framing
def grade(f):
    f = np.clip(f, 0, 255).astype(np.uint8)
    y = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb)
    y[..., 1] = cv2.GaussianBlur(y[..., 1], (5, 5), 0); y[..., 2] = cv2.GaussianBlur(y[..., 2], (5, 5), 0)   # chroma noise down
    x = cv2.cvtColor(y, cv2.COLOR_YCrCb2BGR).astype(np.float32) / 255
    L = (0.114 * x[..., 0] + 0.587 * x[..., 1] + 0.299 * x[..., 2])[..., None]
    x = x + (1 - x) * 0.10 * (1 - L) ** 2                  # open the night shadows a little (faces, not the whole cabin)
    x = np.power(np.clip(x, 0, 1), 0.94)
    x = np.clip((x - 0.5) * 1.03 + 0.5, 0, 1)
    return x * 255

KEYS = [(0, 1.00, 320), (3.4, 1.00, 320), (12.5, 1.04, 335), (33.6, 1.10, 380), (34.9, 1.10, 380), (37.2, 1.12, 255),
        (80.6, 1.16, 250), (81.5, 1.16, 250), (83.6, 1.10, 385), (115.6, 1.14, 395), (116.3, 1.14, 395), (118.8, 1.00, 320),
        (145.2, 1.00, 320), (160.0, 1.12, 390), (182.4, 1.12, 390), (212.9, 1.20, 410), (215.0, 1.25, 410)]
def cam(t):
    for (t0, s0, x0), (t1, s1, x1) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            p = eio((t - t0) / (t1 - t0)); s = s0 + (s1 - s0) * p; cx = x0 + (x1 - x0) * p; break
    else: s, cx = KEYS[-1][1], KEYS[-1][2]
    cy = 180 - 15 * (s - 1) / 0.2
    cx = float(np.clip(cx, 320 / s, 640 - 320 / s)); cy = float(np.clip(cy, 180 / s, 360 - 180 / s))
    return s, cx, cy
def spk(t):                                                # 1 = driver (right), 0 = أبو فاروق (left)
    return 1 - ease(seg(t, 35.9, 37.1)) + ease(seg(t, 81.3, 82.6))

XW = np.arange(W, dtype=np.float32)
FEA = np.ones((WH_, 1), np.float32)
for i in range(14): FEA[i] = FEA[-1 - i] = (i + 0.5) / 14
GROUND = cv2.resize(archive_ground(H // 4, W // 4), (W, H), interpolation=cv2.INTER_CUBIC)
yy = np.arange(H, dtype=np.float32)[:, None, None]
NAVY = C('0B1428'); NAVY2 = C('14223F')
def background(g):
    crop = g[:, 218:422]
    sm = cv2.GaussianBlur(cv2.resize(crop, (68, 120), interpolation=cv2.INTER_AREA), (0, 0), 2.6)
    big = cv2.resize(sm, (W, H), interpolation=cv2.INTER_CUBIC)
    lum = big.mean(2, keepdims=True)
    tint = lum * 0.55 * (NAVY2 / 60.0) + big * 0.25     # take the cabin's light, re-coloured into the channel's navy
    return np.clip(tint * 0.75 + GROUND * 0.35 + NAVY * 0.25, 0, 255)

def plate(t, k, camo=None):
    kk = min(k, SRC_LAST); f = SRC[kk]
    if PH0 <= kk <= PH1: f = unplate(f, kk)
    g = grade(f)
    c = background(g)
    if camo:
        s, cx = camo; cy = 180 - 15 * (s - 1) / 0.2
        cx = float(np.clip(cx, 320 / s, 640 - 320 / s)); cy = float(np.clip(cy, 180 / s, 360 - 180 / s))
    else: s, cx, cy = cam(t)
    ss = SC0 * s
    M = np.float32([[ss, 0, CX - ss * cx], [0, ss, WH_ / 2 - ss * cy]])
    win = cv2.warpAffine(g, M, (W, WH_), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    win = win + 0.22 * (win - cv2.GaussianBlur(win, (0, 0), 1.3))                       # a gentle clarity, no fake detail
    sp = spk(t); side = np.tanh(2.2 * (XW - CX) / CX) * (2 * sp - 1)
    win = win * (1 + 0.055 * side)[None, :, None]                                     # the light leans toward whoever speaks
    c[OY:OY + WH_] = c[OY:OY + WH_] * (1 - FEA[..., None]) + win * FEA[..., None]
    return c

# ---------------------------------------------------------------- words and timing
WS = [w for s_ in json.load(open(S + 'v69/t7.json')) for w in s_['words']]
HAR = re.compile('[ً-ْٰۡ]')
def norm(w):
    w = HAR.sub('', w); w = re.sub(r'[،,:!؟?.()«»\[\]{}﴿﴾]', '', w); w = re.sub('[أإآ]', 'ا', w); return w.replace('ة', 'ه').replace('ى', 'ي')
def align(a, b, words):
    ww = [w for w in WS if a - 1.0 <= w[1] < b + 0.3]
    if not ww: return list(np.linspace(a, b - 0.3, len(words)))
    sm = difflib.SequenceMatcher(None, [norm(x) for x in words], [norm(w[0]) for w in ww], autojunk=False); st = [None] * len(words)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): st[blk.a + k] = ww[blk.b + k][1]
    last = a - 1
    for i, w in enumerate(words):
        if st[i] is not None: last = st[i]; continue
        nxt = next((st[j] for j in range(i + 1, len(words)) if st[j] is not None), b)
        cand = [j for j, x in enumerate(ww) if last < x[1] < nxt]
        if cand:
            best = max(cand, key=lambda j: difflib.SequenceMatcher(None, norm(w), norm(ww[j][0])).ratio())
            if difflib.SequenceMatcher(None, norm(w), norm(ww[best][0])).ratio() > 0.45: st[i] = ww[best][1]; last = st[i]
    known = [(i, s_) for i, s_ in enumerate(st) if s_ is not None]
    if not known: return list(np.linspace(a, b - 0.3, len(words)))
    out = list(np.interp(range(len(words)), [k for k, _ in known], [s_ for _, s_ in known], left=a, right=b - 0.3))
    k0, s0 = known[0]
    for i in range(k0): out[i] = s0 - 0.3 * (k0 - i)                      # words before the first match: just before it
    for i in range(1, len(out)): out[i] = max(out[i], out[i - 1] + 0.05)
    return out

def clean(w): return w.replace('[', '').replace(']', '')
TOK = []                                                   # per line: list of dict(w, st, feat)
FEAT = {}
_prev = -1.0
for li, (a, b, who, text) in enumerate(LINES):
    ws = [clean(x) for x in text.split()]; st = align(a, b, ws)
    st = [max(s_, _prev + 0.05 * (i + 1)) for i, s_ in enumerate(st)]; _prev = st[-1]
    toks = [dict(w=w, st=s_, feat=None, li=li) for w, s_ in zip(ws, st)]
    for fl, frag, sty in FEATURE:
        if fl != li: continue
        fw = [clean(x) for x in frag.split()]
        for i in range(len(toks) - len(fw) + 1):
            if [t_['w'] for t_ in toks[i:i + len(fw)]] == fw and all(t_['feat'] is None for t_ in toks[i:i + len(fw)]):
                for t_ in toks[i:i + len(fw)]: t_['feat'] = sty
                FEAT[sty] = toks[i:i + len(fw)]; break
        else: raise SystemExit(f'feature not found: {sty} in line {li}')
    TOK.append(toks)

# ---------------------------------------------------------------- type helpers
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
        elif kind == 'silver': _I[key] = metal(w, fk, size, C('E6EAEE'), C('8C949E'), C('C3C9D0'))
        elif kind == 'quran':
            a = rtl_line([(w, (255, 255, 255))], fk, size); al = a[..., 3].astype(np.float32)
            ed = cv2.GaussianBlur(cv2.dilate(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), 0.7)
            rgb = PARCHQ * al[..., None] + C('C9A04E') * (1 - al[..., None])
            _I[key] = np.dstack([rgb, np.maximum(al, ed)])
        else: _I[key] = rtl_line([(w, IVORY if kind == 'ivory' else kind)], fk, size)
    return _I[key]
_HL = {}
def halo(im, strength=0.62):
    key = (id(im), strength)
    if key not in _HL or _HL[key][0] is not im:
        P = 30; a = np.pad(im[..., 3].astype(np.float32), P)
        g = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))), (0, 0), 13) * strength
        st = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), 1.0) * 0.75
        _HL[key] = (im, np.dstack([np.ones(a.shape + (3,), np.float32) * INK2, np.clip(np.maximum(g, st), 0, 1)]))
    return _HL[key][1]
def put(c, im, x, y, a=1.0, s=1.0, wipe=None, blur=0.0, hs=0.62, cache=True):
    if a <= 0.01: return c
    h_ = halo(im, hs) if cache else halo_nc(im, hs)
    c = mg.put(c, h_, x, y, s, a)
    return mg.put(c, im, x, y, s, a, wipe=wipe, blur=blur)
def halo_nc(im, strength):
    P = 30; a = np.pad(im[..., 3].astype(np.float32), P)
    g = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))), (0, 0), 13) * strength
    return np.dstack([np.ones(a.shape + (3,), np.float32) * INK2, np.clip(g, 0, 1)])
def wl(im): return im.shape[1] - 32
SMALL = {'من', 'في', 'ان', 'الى', 'لا', 'على', 'علي', 'عن', 'يا', 'و', 'او', 'ما', 'هل', 'لو', 'قد', 'ثم', 'هذا', 'هذه', 'الذين', 'لم', 'بها', 'قبل', 'بعد', 'كل', 'هو', 'هم'}
GLUE = {('سبحانه', 'وتعالي'), ('صلي', 'الله'), ('الله', 'عليه'), ('عليه', 'وعلي'), ('وعلي', 'اله'), ('اله', 'وصحبه'), ('وصحبه', 'وسلم'),
        ('كتاب', 'الله'), ('دين', 'الله'), ('حق', 'تلاوته'), ('الناطق', 'الرسمي'), ('سنه', 'نبيه'), ('نبيه', 'محمد'), ('ثلاث', 'ايات'), ('ثلاث', 'اخطاء')}
def brk_pen(prev, nxt):
    a_, b_ = norm(prev), norm(nxt)
    p = 0.0
    if a_ in SMALL: p += 3
    if (a_, b_) in GLUE: p += 4
    if a_.startswith(('ال', 'وال')) and b_.startswith('ال') and prev[-1] not in '،.؟:': p += 2.5      # noun + adjective (الريال السعودي)
    if b_.startswith('ال') and not a_.startswith(('ال', 'وال')) and prev[-1] not in '،.؟:': p += 1.5   # construct (عدد الشهداء)
    if prev[-1] in '،:': p -= 1.5
    return p
def rows_of(items, maxw, sp):
    L_ = [wl(it['img']) for it in items]; tot = sum(L_) + sp * (len(L_) - 1)
    if tot <= maxw or len(items) < 2: return [items]
    best = None
    for k in range(1, len(items)):
        a_ = sum(L_[:k]) + sp * (k - 1); b_ = sum(L_[k:]) + sp * (len(L_) - k - 1)
        if a_ > maxw or b_ > maxw: continue
        pen = abs(a_ - b_) + 180 * brk_pen(items[k - 1]['w'], items[k]['w'])
        if best is None or pen < best[0]: best = (pen, k)
    k = best[1] if best else len(items) // 2
    return [items[:k], items[k:]]
def lay(rows, ys, sp):
    for r, y in zip(rows, ys):
        tot = sum(wl(it['img']) for it in r) + sp * (len(r) - 1); x = CX + tot / 2
        for it in r: it['x'] = x - wl(it['img']) / 2; it['y'] = y; x -= wl(it['img']) + sp

# ---------------------------------------------------------------- captions (phrase by phrase, word by word)
CAP_F, CAP_S, CAP_MAX, CAP_SP = 'hail', 58, 840, 20
def cap_item(t_):
    w = t_['w']; ck = COLOR.get(w)
    im = img(w, 'thm_disp', 60, ck) if ck else img(w, CAP_F, CAP_S, 'ivory')
    return dict(w=w, st=t_['st'], img=im, sheen=norm(w) in {norm(x) for x in SHEEN})
def _phrases(toks):
    """split a line's caption words into phrases: at punctuation and feature gaps, long runs at the best pause"""
    out, cur = [], []
    for t_ in toks:
        if t_['feat']:
            if cur: out.append(cur); cur = []
            continue
        cur.append(t_)
        if t_['w'][-1] in '.؟:' or (t_['w'][-1] == '،' and len(cur) >= 3): out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for ph in out:                                         # merge a very short phrase into its neighbour when they are contiguous
        if res and (len(ph) <= 2 or len(res[-1]) <= 2) and len(res[-1]) + len(ph) <= 8 and res[-1][-1]['w'][-1] not in '.؟:' \
                and ph[0]['st'] - res[-1][-1]['st'] < 1.0 and not any(t_['feat'] for t_ in toks[toks.index(res[-1][-1]) + 1:toks.index(ph[0])]):
            res[-1] = res[-1] + ph
        else: res.append(ph)
    fin = []
    for ph in res:
        while len(ph) > 9:
            n = len(ph); k_parts = int(np.ceil(n / 8.0)); ideal = n / k_parts; best = None
            for k in range(3, n - 2):
                gap = ph[k]['st'] - ph[k - 1]['st']
                sc = 2.5 * min(gap, 1.0) - brk_pen(ph[k - 1]['w'], ph[k]['w']) - 0.35 * abs(k - ideal)
                if best is None or sc > best[0]: best = (sc, k)
            fin.append(ph[:best[1]]); ph = ph[best[1]:]
        fin.append(ph)
    return fin
CHUNKS = []
for li, toks in enumerate(TOK):
    for ph in _phrases(toks): CHUNKS.append(dict(li=li, items=[cap_item(t_) for t_ in ph]))
for ch in CHUNKS:
    rows = rows_of(ch['items'], CAP_MAX, CAP_SP)
    if len(rows) > 2: rows = [rows[0], sum(rows[1:], [])]
    lay(rows, [812] if len(rows) == 1 else [772, 852], CAP_SP)
    ch['t0'] = ch['items'][0]['st'] - 0.08
for i, ch in enumerate(CHUNKS):
    last = ch['items'][-1]['st']; li = ch['li']
    if i + 1 < len(CHUNKS):
        nxt = CHUNKS[i + 1]['t0']; t1 = min(nxt - 0.04, last + 2.2)
        if ch['li'] == 18 and CHUNKS[i + 1]['li'] == 19: t1 = min(t1, nxt - 0.40)          # a breath after the admission
        if li + 1 < len(LINES) and LINES[li + 1][2] != LINES[li][2] and CHUNKS[i + 1]['li'] != li: t1 = min(t1, LINES[li + 1][0] - 0.02)
        t1 = max(t1, min(last + 0.35, nxt - 0.04))
    else: t1 = min(TE, last + 2.2)
    ch['t1'] = t1

def draw_captions(c, t):
    for ch in CHUNKS:
        if not (ch['t0'] - 0.05 <= t < ch['t1'] + 0.2): continue
        fo = 1 - ease(seg(t, ch['t1'], ch['t1'] + 0.18))
        for it in ch['items']:
            q = t - it['st'] + 0.06
            if q < 0: continue
            p = ease(q / 0.22); c = put(c, it['img'], it['x'], it['y'] + 10 * (1 - p), min(1, q / 0.16) * fo)
            if it['sheen'] and 0.25 < q < 1.0:
                c = mg.put(c, sheen(it['img'], (q - 0.25) / 0.75), it['x'], it['y'], 1.0, 0.5 * fo)
    return c

# ---------------------------------------------------------------- effects
def sheen(im, p):
    w = im.shape[1]; band = np.exp(-((np.arange(w, dtype=np.float32) - w * (1.2 - 1.4 * p)) / (w * 0.10)) ** 2)
    return np.dstack([np.ones(im.shape[:2] + (3,), np.float32) * C('FFF3D6'), im[..., 3] * band[None, :]])
def slit(im, p):
    h = im.shape[0]; half = max(1.0, h / 2 * ease(np.clip(p, 0, 1))); y = np.arange(h, dtype=np.float32)
    m = np.clip((half - np.abs(y - h / 2)) / 3.0, 0, 1)[:, None]
    out = im.copy(); out[..., 3] = im[..., 3] * m; return out
def lightline(c, x, y, wd, t, t0):
    """a narrow line of light opens horizontally (0-0.22 s) then fades as the word opens out of it"""
    q = t - t0
    if q < 0 or q > 0.7: return c
    hw = wd / 2 * ease(min(1, q / 0.22)); a = 0.95 * (1 - ease(seg(q, 0.25, 0.7)))
    return hair(c, x - hw, y, x + hw, y, C('FFF1D2'), a, 2)
def star(c, x, y, r, col, a):
    m = np.zeros(c.shape[:2], np.float32)
    for rot in (0, 45):
        th = np.deg2rad(rot + np.array([45, 135, 225, 315])); pts = np.stack([x + r * np.cos(th), y + r * np.sin(th)], 1)
        cv2.fillConvexPoly(m, (pts * 4).astype(np.int32), 1.0, cv2.LINE_AA, shift=2)
    return c + (col - c) * (m * a)[..., None]
def emboss(im):
    al = im[..., 3]
    dk = np.dstack([np.zeros(al.shape + (3,), np.float32) + C('1A1208'), al * 0.7])
    lt = np.dstack([np.zeros(al.shape + (3,), np.float32) + C('FFF4DC'), al * 0.45])
    return dk, lt

FZ = 575                                                  # centre of the upper (feature) zone
def W_(sty): return FEAT[sty]
def ftxt(w): return re.sub(r'[،.«»]', '', w)

TITLE = img('حَمَلَةُ القُرآن', 'thm_disp', 104, 'bronze'); SUB = img('حديثُ الليل', 'hail', 54, 'ivory')
I_C1 = img(ftxt(W_('count1')[0]['w']), 'thm_disp', 84, 'ivory'); I_C2 = img(ftxt(W_('count2')[0]['w']), 'thm_disp', 92, 'ivory')
I_C3 = img(ftxt(W_('count3')[0]['w']), 'thm_disp', 110, 'bronze')
QG = []
for sty in ('question', 'question2'):
    its = [dict(w=t_['w'], st=t_['st'], img=img(t_['w'], 'thm_disp', 64, 'bronze' if norm(t_['w']) in ('الطاهره', 'الزكيه') else 'ivory')) for t_ in W_(sty)]
    rows = rows_of(its, 860, 22); lay(rows, [530, 625] if len(rows) == 2 else [578], 22); QG.append(its)
I_PL = img('لا وربّي', 'thm_disp', 108, 'ivory')
QZ = 29.05                                                 # the question takes the upper zone once «بالآلاف» has been read
VW = [dict(w=v, st=t_['st'], img=img(v, 'amiriq', 88, 'quran')) for v, t_ in zip(VERSE, W_('verse'))]
lay([VW], [560], 26); V_W = sum(wl(i['img']) for i in VW) + 26 * 3
PA = [dict(w=t_['w'], st=t_['st'], img=img(ftxt(t_['w']), 'thm_disp', 100, 'bronze')) for t_ in W_('pair')[:2]]
PB = [dict(w=t_['w'], st=t_['st'], img=img(ftxt(t_['w']), 'thm_disp', 84, 'silver')) for t_ in W_('pair')[2:]]
lay([PA], [505], 26); lay([PB], [662], 24)
A1 = img('حَمَلة كتاب الله', 'thm_disp', 104, 'bronze'); A1_DK, A1_LT = emboss(A1)
KA = [dict(w=t_['w'], st=t_['st'], img=img(t_['w'], 'hail', 62, 'ivory')) for t_ in W_('kalam')[:2]]
lay([KA], [500], 22)
KL = img('كلام الله', 'thm_disp', 132, 'bronze')
A2 = img('حَمَلة كتاب الله', 'thm_disp', 104, 'bronze')
CL = [dict(w=t_['w'], st=t_['st'], img=img(ftxt(t_['w']), 'thm_disp', 92, 'bronze' if 'مرتقبون' in t_['w'] else 'ivory')) for t_ in W_('close')]
lay([CL], [575], 24)
CREDIT = rtl_line([('المصدر: رياض القطوي', C('D9CBB0'))], 'plex', 30)
TAG = rtl_line([('أبو فاروق', C('E4CC98'))], 'plex', 32)
LOGO = logo_rgba(118)

def card(t):
    """the portrait as a framed archival photograph (no name, no added detail)"""
    ph = photo(); z = 1.0 + 0.035 * seg(t, 3.47, 12.5)
    h0, w0 = ph.shape[:2]; cw, ch_ = int(w0 / z), int(h0 / z); x0, y0 = (w0 - cw) // 2, int((h0 - ch_) * 0.35)
    p = cv2.resize(ph[y0:y0 + ch_, x0:x0 + cw], (236, 316), interpolation=cv2.INTER_CUBIC)
    yy_, xx_ = np.mgrid[0:316, 0:236].astype(np.float32)
    p = p * (1 + 0.06 * np.exp(-((xx_ - 70) ** 2 + (yy_ - 60) ** 2) / (2 * 120 ** 2)))[..., None]   # a quiet warm highlight
    p = p * np.array([0.97, 1.0, 1.03], np.float32)
    B = 12; cw2, ch2 = 236 + 2 * B, 316 + 2 * B
    rng = np.random.default_rng(3)
    paper = np.ones((ch2, cw2, 3), np.float32) * C('EAE0C8') + rng.normal(0, 4, (ch2, cw2, 1)).astype(np.float32)
    paper[B:B + 316, B:B + 236] = p
    al = np.ones((ch2, cw2), np.float32)
    return np.dstack([np.clip(paper, 0, 255), al])
_SH = None
def card_shadow(cw2, ch2):
    global _SH
    if _SH is None:
        P = 40; a = np.zeros((ch2 + 2 * P, cw2 + 2 * P), np.float32); a[P:P + ch2, P:P + cw2] = 1
        _SH = np.dstack([np.zeros(a.shape + (3,), np.float32) + C('03060C'), cv2.GaussianBlur(a, (0, 0), 14) * 0.7])
    return _SH

def frame(k, cover=None):
    t = k / FPS
    c = plate(t, k)
    # ---- title (a small, elegant opening; it leaves before the photograph arrives)
    if t < 3.45 and cover is None:
        fo = 1 - ease(seg(t, 2.95, 3.4))
        c = lightline(c, CX, 540, wl(TITLE) + 40, t, 0.12)
        q = t - 0.32
        if q > 0: c = put(c, slit(TITLE, q / 0.4) if q < 0.4 else TITLE, CX, 540 - 14 * ease(seg(t, 2.95, 3.4)), fo)
        sa = ease(seg(t, 0.8, 1.3)) * fo
        if sa > 0.01:
            c = put(c, SUB, CX, 640, sa)
            hw = 110 * sa; c = hair(c, CX + wl(SUB) / 2 + 26, 642, CX + wl(SUB) / 2 + 26 + hw, 642, BR_M, 0.8 * sa, 2)
            c = hair(c, CX - wl(SUB) / 2 - 26 - hw, 642, CX - wl(SUB) / 2 - 26, 642, BR_M, 0.8 * sa, 2)
    # ---- the photograph
    if 3.40 <= t < 12.75 and cover is None:
        a = ease(seg(t, 3.47, 4.05)) * (1 - ease(seg(t, 12.2, 12.7)))
        cd = card(t); sh = card_shadow(cd.shape[1], cd.shape[0])
        dy = 14 * (1 - ease(seg(t, 3.47, 4.1))) + 8 * ease(seg(t, 12.2, 12.7)); s = 0.97 + 0.03 * ease(seg(t, 3.47, 4.1))
        c = mg.put(c, sh, CX + 6, 572 + dy + 10, s, a)
        c = mg.put(c, cd, CX, 572 + dy, s, a)
        c = hair(c, CX - cd.shape[1] / 2 * s, 572 + dy + cd.shape[0] / 2 * s + 14, CX + cd.shape[1] / 2 * s, 572 + dy + cd.shape[0] / 2 * s + 14, BR_M, 0.6 * a, 1)
    # ---- «بالعشرات → بالمئات → بالآلاف»: a restrained progression
    s1, s2, s3 = W_('count1')[0]['st'], W_('count2')[0]['st'], W_('count3')[0]['st']
    qs = QZ
    if s1 - 0.1 <= t < qs + 0.1:
        fo = 1 - ease(seg(t, qs - 0.35, qs - 0.02))
        p2 = ease(seg(t, s2 - 0.15, s2 + 0.35)); p3 = ease(seg(t, s3 - 0.15, s3 + 0.35))
        dim1 = 1 - 0.3 * ease(seg(t, s1 + 2.5, s1 + 3.5))
        y1 = 575 - 110 * p2 - 12 * p3; sc1 = 1 - 0.22 * p2 - 0.04 * p3; a1 = dim1 * (1 - 0.25 * p2) * (1 - 0.25 * p3)
        c = lightline(c, CX, 575, wl(I_C1) + 30, t, s1 - 0.1)
        q = t - s1 + 0.02
        if q > 0: c = put(c, slit(I_C1, q / 0.35) if q < 0.35 else I_C1, CX, y1, a1 * fo, sc1)
        if t >= s2 - 0.12:
            c = lightline(c, CX, 575, wl(I_C2) + 30, t, s2 - 0.12)
            q = t - s2 + 0.02; y2 = 575 - 27 * p3; sc2 = 1 - 0.1 * p3
            if q > 0: c = put(c, slit(I_C2, q / 0.35) if q < 0.35 else I_C2, CX, y2, (1 - 0.28 * p3) * fo, sc2)
        if t >= s3 - 0.12:
            c = lightline(c, CX, 672, wl(I_C3) + 30, t, s3 - 0.12)
            q = t - s3 + 0.02
            if q > 0: c = put(c, slit(I_C3, q / 0.35) if q < 0.35 else I_C3, CX, 672, fo, 0.92 + 0.08 * ease(min(1, q / 0.5)))
    # ---- the question gets its own space (camera still, captions step aside)
    q1s, q2s = QZ, QG[1][0]['st']
    if q1s - 0.1 <= t < 36.9:
        fo1 = 1 - ease(seg(t, q2s - 0.3, q2s - 0.02)); fo2 = 1 - ease(seg(t, 36.45, 36.85))
        for gi, its in enumerate(QG):
            fo = fo1 if gi == 0 else fo2
            for it in its:
                q = t - max(it['st'], QZ + 0.02) + 0.06
                if q > 0: p = ease(q / 0.4); c = put(c, it['img'], it['x'], it['y'] + 12 * (1 - p), min(1, q / 0.3) * fo)
    # ---- «أبو فاروق»: a name tag at the handover (the name is spoken in the conversation)
    ta = ease(seg(t, 35.4, 36.2)) * (1 - ease(seg(t, 41.2, 41.9)))
    if ta > 0.01:
        c = put(c, TAG, 178, OY + 34, ta, hs=0.8); c = hair(c, 178 - wl(TAG) / 2, OY + 60, 178 - wl(TAG) / 2 + (wl(TAG)) * ta, OY + 60, BR_M, 0.8 * ta, 2)
    # ---- «لا وربّي»: almost still
    pl = W_('plain')[0]['st']; vs = VW[0]['st']
    if pl - 0.1 <= t < vs + 0.1:
        fo = 1 - ease(seg(t, vs - 0.45, vs - 0.05)); q = t - pl + 0.05
        if q > 0: c = put(c, I_PL, CX, 575, min(1, q / 0.5) * fo, 1.035 - 0.035 * ease(min(1, q / 0.8)))
    # ---- the verse (Qur'an 37:87): each word descends with light, a gold star beneath
    VE = 46.6
    if vs - 0.6 <= t < VE + 0.7:
        fo = 1 - ease(seg(t, VE, VE + 0.6)); B = ease(seg(t, vs - 0.6, vs + 0.4)) * fo
        if B > 0.01:
            c = c + (C('FFE9C4') - c) * (BEAM * 0.16 * B)[..., None]
            c = gold_motes(c, t, B)
        for it in VW:
            q = t - it['st'] + 0.05
            if q < 0: continue
            p = ease(q / 0.6); c = put(c, it['img'], it['x'], it['y'] - 46 * (1 - p), min(1, q / 0.45) * fo, blur=4.0 * (1 - p), hs=0.7)
        p = ease(seg(t, VW[-1]['st'], VW[-1]['st'] + 0.8)) * fo; hw = V_W / 2 * p
        if hw > 3:
            c = hair(c, CX - hw, 660, CX - 16, 660, BR_M, 0.9 * fo, 2); c = hair(c, CX + 16, 660, CX + hw, 660, BR_M, 0.9 * fo, 2)
            c = star(c, CX, 660, 8 * p, BR_T, 0.95 * fo)
    # ---- «بعزّ عزيز / أو بذلّ ذليل»: one row rises into light, the other sinks
    if PA[0]['st'] - 0.1 <= t < 70.6:
        fo = 1 - ease(seg(t, 69.9, 70.5))
        for it in PA:
            q = t - it['st'] + 0.05
            if q > 0:
                p = ease(q / 0.5); c = put(c, it['img'], it['x'], it['y'] + 30 * (1 - p), min(1, q / 0.3) * fo, hs=0.7)
                gl = np.exp(-((q - 0.35) / 0.25) ** 2)
                if gl > 0.03: c = mg.put(c, sheen(it['img'], min(1, q / 0.8)), it['x'], it['y'], 1.0, 0.45 * gl * fo)
        pb = ease(seg(t, PA[-1]['st'], PA[-1]['st'] + 0.7)) * fo
        if pb > 0.02:
            hw = 230 * pb; c = hair(c, CX - hw, 585, CX - 14, 585, BR_M, 0.8 * pb, 2); c = hair(c, CX + 14, 585, CX + hw, 585, BR_M, 0.8 * pb, 2)
            c = star(c, CX, 585, 7 * pb, BR_T, 0.9 * pb)
        for it in PB:
            q = t - it['st'] + 0.05
            if q > 0:
                p = ease(q / 0.35); sink = 8 * ease(seg(q, 0.5, 1.6))
                c = put(c, it['img'], it['x'], it['y'] - 22 * (1 - p) + sink, min(1, q / 0.2) * fo * (1 - 0.18 * ease(seg(q, 0.5, 1.6))), blur=1.5 * (1 - p))
    # ---- «حَمَلة كتاب الله» (1): engraved, revealed by a moving mask
    a1s = W_('anchor1')[0]['st']
    if a1s - 0.1 <= t < 116.9:
        fo = 1 - ease(seg(t, 116.25, 116.75)); wp = ease(seg(t, a1s - 0.05, a1s + 0.95))
        c = mg.put(c, halo(A1, 0.6), CX, 575, 1.0, fo * wp)
        c = mg.put(c, A1_DK, CX + 2, 578, 1.0, fo, wipe=wp); c = mg.put(c, A1_LT, CX - 1, 574, 1.0, fo, wipe=wp)
        c = mg.put(c, A1, CX, 575, 1.0, fo, wipe=wp)
        hw = (wl(A1) / 2 + 20) * ease(seg(t, a1s + 0.4, a1s + 1.3))
        if hw > 3: c = hair(c, CX - hw, 668, CX + hw, 668, BR_M, 0.75 * fo, 2)
    # ---- «عيشوا مع كلام الله»: the words of God assemble letter by letter
    ks = KA[0]['st']; kl = W_('kalam')[2]['st']
    if ks - 0.1 <= t < 153.6:
        fo = 1 - ease(seg(t, 153.0, 153.5))
        for it in KA:
            q = t - it['st'] + 0.06
            if q > 0: c = put(c, it['img'], it['x'], it['y'] + 10 * (1 - ease(q / 0.3)), min(1, q / 0.25) * fo)
        wp = ease(seg(t, kl - 0.08, kl + 1.0))
        if wp > 0:
            c = mg.put(c, halo(KL, 0.6), CX, 618, 1.0, fo * wp)
            c = mg.put(c, KL, CX, 618, 1.0, fo, wipe=wp)
            ps = seg(t, kl + 1.2, kl + 2.1)
            if 0 < ps < 1: c = mg.put(c, sheen(KL, ps), CX, 618, 1.0, 0.55 * fo)
    # ---- «حَمَلة كتاب الله» (2): returns from depth (a different motion)
    a2s = W_('anchor2')[0]['st']
    if a2s - 0.1 <= t < 190.9:
        fo = 1 - ease(seg(t, 190.2, 190.8)); q = t - a2s + 0.05
        if q > 0:
            p = ease(q / 0.75)
            sh = np.dstack([np.zeros(A2.shape[:2] + (3,), np.float32), A2[..., 3] * 0.6])
            c = mg.put(c, sh, CX + 3 + 6 * (1 - p), 580 + 10 * (1 - p), 1.38 - 0.38 * p, min(1, q / 0.35) * fo, blur=3)
            c = put(c, A2, CX, 575, min(1, q / 0.35) * fo, 1.38 - 0.38 * p, blur=5 * (1 - p))
    # ---- the closing words: each opens from a line of light, then holds (simpler typography at the end)
    if CL[0]['st'] - 0.15 <= t:
        fo = 1 - ease(seg(t, TE + 0.2, TE + 0.9))
        for it in CL:
            c = lightline(c, it['x'], it['y'], wl(it['img']) + 20, t, it['st'] - 0.12)
            q = t - it['st'] + 0.02
            if q > 0: c = put(c, slit(it['img'], q / 0.35) if q < 0.35 else it['img'], it['x'], it['y'], fo)
    # ---- captions
    if cover is None: c = draw_captions(c, t)
    # ---- credit, logo
    ca = ease(seg(t, 0.6, 1.4)) * (1 - ease(seg(t, TE, TE + 0.5)))
    if cover is not None: ca = 0.9
    if ca > 0.01: c = put(c, CREDIT, CX, 298, ca * 0.92, hs=0.5)
    la = 1 - ease(seg(t, TE, TE + 0.6))
    if la > 0.01: c = mg.put(c, LOGO, 118, 348, 1.0, la)
    # ---- close: the picture softens and sinks into the navy ground as the brand intro draws in (silent)
    if t >= TE:
        p = ease(seg(t, TE, TE + 1.3)); op = OPEN[int(np.clip((t - TE) * 30, 0, 149))].astype(np.float32)
        c = cv2.GaussianBlur(c, (0, 0), 0.1 + 7 * p) * (1 - p) + op * p if p < 1 else op
    return c

yy_, xx_ = np.mgrid[0:H, 0:W].astype(np.float32)
BEAM = (np.exp(-((xx_ - CX) / 300) ** 2) * np.clip(1 - np.abs(yy_ - 520) / 420, 0, 1) ** 1.2).astype(np.float32); del yy_, xx_
GR = np.random.default_rng(7); NG = 46
GX, GY, GV, GS, GA = CX + GR.normal(0, 200, NG), GR.uniform(0, 440, NG), GR.uniform(30, 70, NG), GR.uniform(1.8, 3.4, NG), GR.uniform(0.45, 0.9, NG)
def gold_motes(c, t, B):
    m = np.zeros((H, W), np.float32)
    for i in range(NG):
        y = (GY[i] + GV[i] * t) % 440 + 380; x = GX[i] + 10 * np.sin(t * 0.7 + i)
        fade = np.clip((820 - y) / 120, 0, 1) * np.clip((y - 380) / 60, 0, 1)
        cv2.circle(m, (int(x * 4), int(y * 4)), int(GS[i] * 4), float(GA[i] * fade), -1, cv2.LINE_AA, shift=2)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None] * B
    return c + (C('F3D38E') - c) * m

NOISE = [np.random.default_rng(i).standard_normal((H, W, 1)).astype(np.float32) * 1.6 for i in range(6)]
def final_frame(k):
    c = frame(k)
    return np.clip(c + NOISE[k % 6], 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- covers (real frames, the channel's type; no names, no claims)
def rows_img(words, fk, size, kinds, maxw, sp, y0, gap):
    its = [dict(w=w, img=img(w, fk, size, kd)) for w, kd in zip(words, kinds)]
    rows = rows_of(its, maxw, sp); ys = [y0 + i * gap for i in range(len(rows))]; lay(rows, ys, sp); return its
def make_cover(kind, t, camo, phrase=None):
    k = int(t * FPS); c = plate(t, k, camo)
    if kind == 'D':                                            # editorial: the cabin as a small framed window under the title
        g = grade(SRC[k]); c = background(g) * 0.85 + GROUND * 0.15
        win = cv2.resize(g, (700, 394), interpolation=cv2.INTER_CUBIC)
        sh = card_shadow(700 - 24, 394 - 24)
        c = mg.put(c, np.dstack([np.zeros((434, 740, 3), np.float32), cv2.GaussianBlur(np.pad(np.ones((394, 700), np.float32), 20), (0, 0), 16) * 0.8]), CX, 1215, 1.0, 1.0)
        c[1018:1412, 190:890] = win
        c = hair(c, 182, 1010, 898, 1010, BR_M, 0.9, 2); c = hair(c, 182, 1420, 898, 1420, BR_M, 0.9, 2)
        c = hair(c, 182, 1010, 182, 1420, BR_M, 0.9, 2); c = hair(c, 898, 1010, 898, 1420, BR_M, 0.9, 2)
        T = img('حَمَلَةُ القُرآن', 'thm_disp', 156, 'bronze'); c = put(c, T, CX, 610, 1.0, hs=0.7)
        c = hair(c, CX - wl(T) / 2, 720, CX + wl(T) / 2, 720, C('FFF1D2'), 0.85, 2)
        c = put(c, img('حديثُ الليل', 'hail', 70, 'ivory'), CX, 805)
    elif phrase is None:                                       # A/B/C: the title above the real night two-shot
        T = img('حَمَلَةُ القُرآن', 'thm_disp', 150, 'bronze'); c = put(c, T, CX, 585, 1.0, hs=0.72)
        Sb = img('حديثُ الليل', 'hail', 68, 'ivory'); c = put(c, Sb, CX, 730)
        for sgn in (1, -1):
            x0 = CX + sgn * (wl(Sb) / 2 + 30); c = hair(c, x0, 733, x0 + sgn * 150, 733, BR_M, 0.9, 2)
        c = star(c, CX, 455, 9, BR_T, 0.95); c = hair(c, CX - 190, 455, CX - 18, 455, BR_M, 0.8, 2); c = hair(c, CX + 18, 455, CX + 190, 455, BR_M, 0.8, 2)
    else:                                                      # excerpt covers: the series line, then his own words
        L = img('حَمَلَةُ القُرآن  |  حديثُ الليل', 'thm_disp', 46, 'bronze'); c = put(c, L, CX, 455)
        words, kinds, fk, size = phrase
        its = rows_img(words, fk, size, kinds, 900, 24, 600 if len(words) > 3 else 640, int(size * 1.3))
        if len(set(i['y'] for i in its)) == 1: [i.update(y=640) for i in its]
        for i in its: c = put(c, i['img'], i['x'], i['y'], 1.0, hs=0.72)
    c = put(c, CREDIT, CX, 298, 0.92, hs=0.5); c = mg.put(c, LOGO, 118, 348, 1.0, 1.0)
    return np.clip(c + NOISE[0], 0, 255).astype(np.uint8)
EXC = {  # name: (source start, source end, cover frame time, camera, cover phrase)
    'A': (0.0, 36.72, 20.0, (1.0, 320), (['بالعشرات…', 'بالمئات…', 'بالآلاف'], ['ivory', 'ivory', 'bronze'], 'thm_disp', 104)),
    'B': (36.70, 81.60, 40.4, (1.25, 230), (VERSE, ['quran'] * 4, 'amiriq', 100)),
    'C': (85.30, 116.30, 99.0, (1.25, 410), (['قبل', 'أن', 'يأتي', 'الريال', 'السعودي'], ['ivory', 'ivory', 'ivory', 'bronze', 'bronze'], 'thm_disp', 104)),
    'D': (116.40, 144.15, 125.0, (1.0, 320), (['أن', 'تُمحّص', 'صفّنا'], ['ivory', 'bronze', 'ivory'], 'thm_disp', 116)),
    'E': (144.15, 182.30, 147.6, (1.25, 410), (['عيشوا', 'مع', 'كلام', 'الله'], ['ivory', 'ivory', 'bronze', 'bronze'], 'thm_disp', 116)),
    'F': (182.30, None, 211.6, (1.25, 410), (['وارتقبوا', 'إنّا', 'معكم', 'مرتقبون'], ['ivory', 'ivory', 'ivory', 'bronze'], 'thm_disp', 104)),
}

if __name__ == '__main__':
    if A[1] == 'plan':
        for sty, toks in FEAT.items(): print(sty, [(t_['w'], round(t_['st'], 2)) for t_ in toks])
        for ch in CHUNKS[:400]: print(round(ch['t0'], 2), round(ch['t1'], 2), ' '.join(i['w'] for i in ch['items']))
    elif A[1] == 'still':
        os.makedirs(Q + 'st', exist_ok=True)
        for ts in A[2:]: cv2.imwrite(Q + f'st/s_{float(ts):06.2f}.jpg', final_frame(int(round(float(ts) * FPS))))
    elif A[1] == 'covers':
        od = A[2]; os.makedirs(od, exist_ok=True)
        cv2.imwrite(od + '/cover-A-two-shot.jpg', make_cover('A', 1.0, (1.0, 320)), [cv2.IMWRITE_JPEG_QUALITY, 93])
        cv2.imwrite(od + '/cover-B-driver.jpg', make_cover('B', 212.0, (1.5, 430)), [cv2.IMWRITE_JPEG_QUALITY, 93])
        cv2.imwrite(od + '/cover-C-abu-farouq.jpg', make_cover('C', 37.6, (1.5, 200)), [cv2.IMWRITE_JPEG_QUALITY, 93])
        cv2.imwrite(od + '/cover-D-editorial.jpg', make_cover('D', 20.0, None), [cv2.IMWRITE_JPEG_QUALITY, 93])
        for n, (a_, b_, tc, cm, ph) in EXC.items():
            cv2.imwrite(od + f'/excerpt-{n}-cover.jpg', make_cover('X', tc, cm, ph), [cv2.IMWRITE_JPEG_QUALITY, 93])
    elif A[1] == 'render':
        part, n = int(A[2]), int(A[3]); a = part * NF // n; b = (part + 1) * NF // n
        os.makedirs(Q + 'parts', exist_ok=True)
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-pix_fmt', 'yuv420p', Q + f'parts/p{part}.mp4'], stdin=subprocess.PIPE)
        for k in range(a, b):
            pr.stdin.write(final_frame(k).tobytes())
            if (k - a) % 300 == 0: print(part, k - a, '/', b - a, flush=True)
        pr.stdin.close(); pr.wait(); print('done', part)
