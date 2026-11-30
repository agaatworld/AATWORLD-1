# VIDEO 11 «إن لم تنتفضوا الآن» / «بين التحذير والبشارة», vertical 1080x1920, 30 fps (owner's brief, 30 Nov).
# Source 1212x1708 (5:7), fixed camera, 24.8 s. Subject-aware crop (x1.2, a slow smoothed follow of his face, biased away from the
# Reels buttons), placed lower so the arch space above his turban holds the words. The «موجز» boxes start at source y 1030 → canvas
# y >= 1656, i.e. entirely inside the bottom interface zone; that strip is covered by a navy-and-gold lattice panel (no inpainting,
# nothing invented). Above the picture the same mosque continues, soft and darkened, with a fine lattice geometry.
# Four movements: A warning · B «الآن» (the strongest motion) · C the verse (calm, Amiri Quran, «البقرة: 214») · D the triple oath
# and «لا نشكّ أن النصر قادم». Words never touch his head, fist or raised finger (checked per frame). Original clean voice, no music.
import sys, os, json
sys.path.insert(0, '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/brand')
_a = list(sys.argv); sys.argv = [_a[0], 'B']
from km import *
sys.argv = _a; A = _a
import mg, subprocess
S = '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/'
Q = os.path.dirname(os.path.abspath(__file__)) + '/'
W, H, FPS = 1080, 1920, 30; CX = 540
SAFE = (86, 173, 886, 1536)
mg.FONTS['hail'] = S + 'fonts_user/HailElastic-Light.ttf'
mg.FONTS['thm_disp'] = '/home/user/final/handoff/private/fonts/thmanyahserifdisplay-Black.ttf'
mg.FONTS['amiriq'] = '/home/user/final/kahlani/fonts/g_AmiriQuran-Regular.ttf'
IVORY = C('F6F0E2'); INK2 = C('080D18'); PARCHQ = C('F5EAD0')
BR_T, BR_M, BR_B = C('EED9A8'), C('A97E3C'), C('D9B46E')
NSRC = 744; TE = 25.15; NF = int((TE + 5.0 + 0.3) * FPS)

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
SRC = _Src(S + 'v1013/h11.mp4')
OPEN = _Src('/home/user/final/Kalima_Muqawama_Brand_Kit/Deliverables/Logo_Animation/KM_Intro_Logo_Opener_5s.mp4')

# ---------------------------------------------------------------- framing: a slow, smoothed follow of his face (no visible tracking)
S0, YTOP = 1.20, 420.0
FACES = json.load(open(Q + 'faces.json'))
_fx = np.array([f[0] + f[2] / 2 if f else np.nan for f in FACES]); _ok = ~np.isnan(_fx)
_fx = np.interp(np.arange(len(_fx)), np.where(_ok)[0], _fx[_ok])
def _gs(x, sg):
    r = int(3 * sg); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sg) ** 2); k /= k.sum()
    return np.convolve(np.pad(x, r, mode='edge'), k, 'valid')
WX = _gs(_fx, 40.0) + 55                                   # window centre: face path, smoothed over ~1.3 s, biased so he sits left of the buttons
def zoom(t): return 1.0 + 0.035 * eio(seg(t, 9.0, 12.8)) - 0.035 * eio(seg(t, 12.8, 14.5)) + 0.02 * eio(seg(t, 19.5, 24.6))
def cam(t):
    k = min(int(t * FPS), NSRC - 1); s = S0 * zoom(t); hw = CX / s
    wx = float(np.clip(WX[k], hw, 1212 - hw)); return s, wx
def to_canvas(t, x, y):
    s, wx = cam(t); s0 = S0 * zoom(t)
    return CX + (np.asarray(x, float) - wx) * s, YTOP * (s / S0) - (s - S0) * 0 + np.asarray(y, float) * s - (s - S0) * 520
# zoom is anchored at source y 520 (his face) on the canvas: y_c = YTOP + 520*S0 + (y - 520)*s

def grade(f):
    x = f.astype(np.float32) / 255
    L = (0.114 * x[..., 0] + 0.587 * x[..., 1] + 0.299 * x[..., 2])[..., None]
    x = x + (1 - x) * 0.06 * (1 - L) ** 2                  # a breath of light in the dark jacket, nothing crushed
    x = np.clip((x - 0.5) * 1.03 + 0.5, 0, 1)
    x = np.where(x > 0.9, 0.9 + (x - 0.9) * 0.6, x)        # the white arch keeps its detail
    return x * 255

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
PANEL_Y = 1652.0                                           # the old «موجز» boxes start below this line (source y 1030)
PANEL = np.ones((H, W, 3), np.float32) * C('0B1428')
PANEL = PANEL + (C('1A2C50') - PANEL) * np.clip((yv - PANEL_Y) / 300, 0, 1)[..., None] * 0.6
PANEL = PANEL + (BR_T - PANEL) * (LAT * 0.20)[..., None]
PMASK = np.clip((yv - PANEL_Y + 6) / 12, 0, 1)[..., None]

def place(t):
    s, wx = cam(t); ya = YTOP + 520 * S0                  # anchor: source y 520 sits at this canvas y whatever the zoom
    return np.float32([[s, 0, CX - s * wx], [0, s, ya - s * 520]])
def to_c(t, x, y):
    M = place(t); return M[0, 0] * np.asarray(x, float) + M[0, 2], M[1, 1] * np.asarray(y, float) + M[1, 2]

def plate(t, k):
    kk = min(k, NSRC - 1); g = grade(SRC[kk]); M = place(t)
    fg = cv2.warpAffine(g, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    top = M[1, 2]
    # above the picture: the same arch and wood, enlarged, soft and a little darker, with the lattice geometry
    Mb = M.copy(); Mb[:2, :2] *= 1.6; Mb[0, 2] = CX - 1.6 * M[0, 0] * cam(t)[1]; Mb[1, 2] = top - 0.6 * M[1, 1] * 300
    bg = cv2.warpAffine(cv2.resize(g, (303, 427), interpolation=cv2.INTER_AREA), np.float32([[Mb[0, 0] * 4, 0, Mb[0, 2]], [0, Mb[1, 1] * 4, Mb[1, 2]]]),
                        (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    bg = cv2.GaussianBlur(cv2.resize(bg, (W // 6, H // 6), interpolation=cv2.INTER_AREA), (0, 0), 2.5); bg = cv2.resize(bg, (W, H), interpolation=cv2.INTER_CUBIC)
    bg = bg * 0.58 + C('120C0A') * 0.10
    bg = bg + (BR_T - bg) * (LAT * np.clip((top + 10 - yv) / 160, 0, 1) * 0.18)[..., None]
    a = np.clip((yv - top) / 50, 0, 1)[..., None]
    c = bg * (1 - a) + fg * a
    sh = np.clip(1 - np.abs(yv - PANEL_Y + 20) / 40, 0, 1)[..., None] * 0.35       # a soft shadow under the panel edge
    c = c * (1 - sh)
    c = c * (1 - PMASK) + PANEL * PMASK
    c = hair(c, 0, PANEL_Y, W, PANEL_Y, BR_M, 0.95, 2)
    return c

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
        elif kind == 'quran':
            a = rtl_line([(w, (255, 255, 255))], fk, size); al = a[..., 3].astype(np.float32)
            ed = cv2.GaussianBlur(cv2.dilate(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), 0.7)
            _I[key] = np.dstack([PARCHQ * al[..., None] + C('C9A04E') * (1 - al[..., None]), np.maximum(al, ed)])
        else: _I[key] = rtl_line([(w, IVORY if kind == 'ivory' else kind)], fk, size)
    return _I[key]
_HL = {}
def halo(im, strength=0.72):
    key = (id(im), strength)
    if key not in _HL or _HL[key][0] is not im:
        P = 32; a = np.pad(im[..., 3].astype(np.float32), P)
        g = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))), (0, 0), 13) * strength
        st = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), 1.0) * 0.8
        _HL[key] = (im, np.dstack([np.ones(a.shape + (3,), np.float32) * INK2, np.clip(np.maximum(g, st), 0, 1)]))
    return _HL[key][1]
def put(c, im, x, y, a=1.0, s=1.0, wipe=None, blur=0.0, hs=0.72, shadow=0.0):
    if a <= 0.01: return c
    if shadow > 0: c = mg.put(c, np.dstack([np.zeros(im.shape[:2] + (3,), np.float32), im[..., 3]]), x + 5, y + 7, s, a * shadow, blur=3)
    c = mg.put(c, halo(im, hs), x, y, s, a)
    return mg.put(c, im, x, y, s, a, wipe=wipe, blur=blur)
def wl(im): return im.shape[1] - 32
def row(words, y, sp=None, cx=CX):
    """words: (text, font, size, kind, start). Laid out right-to-left, centred on cx."""
    ims = [img(w, fk, sz, kd) for w, fk, sz, kd, _ in words]; sp = sp if sp is not None else int(np.median([w[2] for w in words]) * 0.26)
    tot = sum(wl(i) for i in ims) + sp * (len(ims) - 1); x = cx + tot / 2; out = []
    for (w, fk, sz, kd, st), im in zip(words, ims): out.append(dict(w=w, img=im, x=x - wl(im) / 2, y=y, st=st)); x -= wl(im) + sp
    return out, tot
_INK = {}
def ink(im):
    if id(im) not in _INK or _INK[id(im)][0] is not im:
        r = np.where(im[..., 3].max(1) > 0.05)[0]; _INK[id(im)] = (im, (r[0] - im.shape[0] / 2, r[-1] - im.shape[0] / 2))
    return _INK[id(im)][1]
def box(items):
    return (min(i['x'] - wl(i['img']) / 2 for i in items), min(i['y'] + ink(i['img'])[0] for i in items),
            max(i['x'] + wl(i['img']) / 2 for i in items), max(i['y'] + ink(i['img'])[1] for i in items))

# ---------------------------------------------------------------- the words (onsets from the speech; «ويعملون» as clearly heard)
A1a, _ = row([('والله', 'hail', 84, 'ivory', 0.24), ('لن', 'hail', 84, 'ivory', 0.75), ('يبقى', 'hail', 84, 'ivory', 1.59), ('موظفٌ', 'hail', 84, 'ivory', 2.02)], 330)
A1b, wA1 = row([('في', 'thm_disp', 98, 'bronze', 2.42), ('مكانه،', 'thm_disp', 98, 'bronze', 2.71)], 445)
A2a, _ = row([('ولا', 'hail', 84, 'ivory', 3.40), ('مسؤولٌ', 'hail', 84, 'ivory', 3.70)], 330)
A2b, wA2 = row([('في', 'thm_disp', 110, 'bronze', 4.40), ('مكانه،', 'thm_disp', 110, 'bronze', 4.60)], 450, cx=CX - 40)
A3, wA3 = row([('سيُذلّونكم', 'thm_disp', 88, 'ivory', 5.05), ('ويُغيّرونكم،', 'thm_disp', 88, 'ivory', 6.10)], 395, sp=16)
A4a, _ = row([('ويعملون', 'hail', 84, 'ivory', 7.25), ('عليكم', 'hail', 84, 'ivory', 8.06)], 330)
A4b, _ = row([('المشرفين،', 'thm_disp', 100, 'ivory', 8.46)], 445)
B1a, _ = row([('إن', 'thm_disp', 96, 'ivory', 9.30), ('لم', 'thm_disp', 96, 'ivory', 9.56), ('تنتفضوا', 'thm_disp', 96, 'ivory', 9.84)], 320)
B1b, _ = row([('الآن،', 'thm_disp', 132, 'bronze', 10.50)], 455)
B2a, _ = row([('وتتداركوا', 'thm_disp', 90, 'ivory', 11.0), ('الأمر', 'thm_disp', 90, 'ivory', 12.05)], 320)
B2b, wB2 = row([('الآن', 'thm_disp', 158, 'bronze', 12.40)], 462)
VERSE = [[('حَتَّىٰ', 13.29), ('يَقُولَ', 13.59), ('الرَّسُولُ', 13.99), ('وَالَّذِينَ', 14.46), ('آمَنُوا', 14.91)],
         [('مَعَهُ', 15.40), ('مَتَىٰ', 16.16), ('نَصْرُ', 16.41), ('اللَّهِ', 16.85)],
         [('أَلَا', 17.29), ('إِنَّ', 18.09), ('نَصْرَ', 18.30), ('اللَّهِ', 18.55), ('قَرِيبٌ', 18.80)]]
VY = [240, 344, 448]; VS = 66
VL = []
for line, y in zip(VERSE, VY):
    its, w_ = row([(w, 'amiriq', VS, 'quran', st) for w, st in line], y, sp=20); VL.append((its, w_))
REF = rtl_line([('البقرة: 214', BR_T)], 'plex', 30)
REFX, REFY = 770, 522
D1, _ = row([('والله', 'thm_disp', 84, 'ivory', 19.92)], 300, cx=CX + 230)
D2, _ = row([('وبالله', 'thm_disp', 96, 'ivory', 20.91)], 300, cx=CX)
D3, _ = row([('وتالله', 'thm_disp', 110, 'bronze', 22.13)], 300, cx=CX - 240)
D4, wD4 = row([('لا', 'thm_disp', 80, 'ivory', 23.05), ('نشكّ', 'thm_disp', 80, 'ivory', 23.25), ('أن', 'thm_disp', 80, 'ivory', 23.57),
               ('النصر', 'thm_disp', 96, 'bronze', 23.77), ('قادم', 'thm_disp', 80, 'ivory', 24.28)], 312)
CREDIT = rtl_line([('المقطع منشور عبر صفحة موجز', C('E2D5BC'))], 'plex', 27)
LOGO = logo_rgba(108)

# display windows (t_in, t_out) per block — used by the frame and by the clearance check
BLOCKS = [('A1', A1a + A1b, 0.15, 3.30), ('A2', A2a + A2b, 3.32, 4.98), ('A3', A3, 5.0, 7.15), ('A4', A4a + A4b, 7.18, 9.20),
          ('B1', B1a + B1b, 9.22, 10.86), ('B2', B2a + B2b, 10.95, 13.05),
          ('V', [i for its, _ in VL for i in its] + [dict(w='ref', img=REF, x=REFX, y=REFY, st=13.6)], 13.2, 19.6), ('D', D1 + D2 + D3, 19.85, 23.02), ('D4', D4, 23.0, TE + 0.6)]

def star(c, x, y, r, col, a):
    m = np.zeros(c.shape[:2], np.float32)
    for rot in (0, 45):
        th = np.deg2rad(rot + np.array([45, 135, 225, 315])); pts = np.stack([x + r * np.cos(th), y + r * np.sin(th)], 1)
        cv2.fillConvexPoly(m, (pts * 4).astype(np.int32), 1.0, cv2.LINE_AA, shift=2)
    return c + (col - c) * (m * a)[..., None]
def sheen(im, p):
    w = im.shape[1]; band = np.exp(-((np.arange(w, dtype=np.float32) - w * (1.2 - 1.4 * p)) / (w * 0.10)) ** 2)
    return np.dstack([np.ones(im.shape[:2] + (3,), np.float32) * C('FFF3D6'), im[..., 3] * band[None, :]])
def star_iris(im, p):
    h, w = im.shape[:2]; r = (np.hypot(w, h) / 2 + 20) * ease(p); m = np.zeros((h, w), np.float32)
    for rot in (0, 45):
        th = np.deg2rad(rot + np.array([45, 135, 225, 315])); pts = np.stack([w / 2 + r * np.cos(th), h / 2 + r * np.sin(th)], 1)
        cv2.fillConvexPoly(m, (pts * 4).astype(np.int32), 1.0, cv2.LINE_AA, shift=2)
    m = cv2.GaussianBlur(m, (0, 0), 2.0); out = im.copy(); out[..., 3] = im[..., 3] * m; return out
def cutmask(im, p):
    h = im.shape[0]; sh = int(round(h * (1 - ease(np.clip(p, 0, 1))))); out = np.zeros_like(im)
    if sh < h: out[:h - sh] = im[sh:]
    return out
_ARCH = {}
def arch(c, x0, x1, ybase, ytop, p, a, col=BR_M):
    """a fine pointed arch (the mosque's own form) drawn from its feet upward: one mask, one blend"""
    key = (x0, x1, ybase, ytop, round(p, 2))
    if key not in _ARCH:
        xm = (x0 + x1) / 2; n = 40; pts = []
        for j in range(n + 1):
            u = j / n; pts.append((x0 + (xm - x0) * (1 - np.cos(u * np.pi / 2)) ** 0.9, ybase - (ybase - ytop) * np.sin(u * np.pi / 2) ** 0.8))
        right = [(2 * xm - x, y) for x, y in pts]; k = int(n * p)
        m = np.zeros((H, W), np.float32)
        for P_ in (pts, right):
            if k >= 1: cv2.polylines(m, [(np.array(P_[:k + 1]) * 8).astype(np.int32)], False, 1.0, 2, cv2.LINE_AA, shift=3)
        ys_, xs_ = np.where(m > 0)
        _ARCH[key] = (m, (ys_.min(), ys_.max() + 1, xs_.min(), xs_.max() + 1) if len(ys_) else None)
        if len(_ARCH) > 200: _ARCH.pop(next(iter(_ARCH)))
    m, bb = _ARCH[key]
    if bb is None: return c
    y0, y1, x0_, x1_ = bb; sub = c[y0:y1, x0_:x1_]
    c[y0:y1, x0_:x1_] = sub + (col - sub) * (m[y0:y1, x0_:x1_] * a)[..., None]
    return c

def words(c, its, t, fo, rise=12, dur=0.25, hs=0.72, shadow=0.0):
    for it in its:
        q = t - it['st'] + 0.06
        if q > 0: p = ease(q / dur); c = put(c, it['img'], it['x'], it['y'] + rise * (1 - p), min(1, q / 0.18) * fo, hs=hs, shadow=shadow * p)
    return c

def frame(k, cover=None):
    t = k / FPS
    c = plate(t, k)
    if cover is None:
        # ---- A: the warning, inside a fine arch drawn from the mosque's own form
        aa = ease(seg(t, 0.1, 1.2)) * (1 - ease(seg(t, 9.0, 9.4)))
        if aa > 0.01: c = arch(c, 150, 930, 560, 230, ease(seg(t, 0.1, 1.4)), 0.55 * aa)
        if t < 3.45:
            fo = 1 - ease(seg(t, 3.10, 3.32)); c = words(c, A1a, t, fo)
            for it in A1b:
                q = t - it['st'] + 0.06
                if q > 0: c = put(c, cutmask(it['img'], q / 0.3), it['x'], it['y'], fo)
        if 3.25 <= t < 5.1:
            fo = 1 - ease(seg(t, 4.85, 5.0)); c = words(c, A2a, t, fo)
            for it in A2b:                                   # the repetition: larger, shifted, settling
                q = t - it['st'] + 0.06
                if q > 0: p = ease(q / 0.35); c = put(c, it['img'], it['x'] - 30 * (1 - p), it['y'], min(1, q / 0.2) * fo, 1.06 - 0.06 * p)
        if 4.95 <= t < 7.3:
            fo = 1 - ease(seg(t, 7.0, 7.16))
            for it in A3:                                    # compact, serious: a hard edge reveal, no float
                q = t - it['st'] + 0.06
                if q > 0: c = put(c, cutmask(it['img'], q / 0.28) if q < 0.28 else it['img'], it['x'], it['y'], fo, hs=0.8)
            p = ease(seg(t, 5.1, 5.7)) * fo; hw = (wA3 / 2 + 24) * p
            if hw > 3: c = hair(c, CX - hw, 475, CX + hw, 475, BR_M, 0.8 * fo, 2)
        if 7.1 <= t < 9.3:
            fo = 1 - ease(seg(t, 9.0, 9.18)); c = words(c, A4a + A4b, t, fo)
        # ---- B: «الآن» twice: the strongest motion of the film
        if 9.15 <= t < 10.95:
            fo = 1 - ease(seg(t, 10.70, 10.88)); c = words(c, B1a, t, fo, rise=16)
            for it in B1b:
                q = t - it['st'] + 0.04
                if q > 0: p = ease(q / 0.35); c = put(c, it['img'], it['x'], it['y'], min(1, q / 0.1) * fo, 1.25 - 0.25 * p, hs=0.8, shadow=0.4 * p)
        if 10.9 <= t < 13.2:
            fo = 1 - ease(seg(t, 12.95, 13.15)); c = words(c, B2a, t, fo, rise=16)
            for it in B2b:
                q = t - it['st'] + 0.04
                if q > 0:
                    p = ease(q / 0.4); c = put(c, it['img'], it['x'], it['y'] + 30 * (1 - p), min(1, q / 0.12) * fo, 1.35 - 0.35 * p, hs=0.82, shadow=0.45 * p)
                    hw = (wl(it['img']) / 2 + 60) * ease(seg(q, 0.15, 0.7)); yh = it['y'] + 92
                    if hw > 3:
                        c = hair(c, CX - hw, yh, CX - 16, yh, BR_M, 0.9 * fo, 2); c = hair(c, CX + 16, yh, CX + hw, yh, BR_M, 0.9 * fo, 2); c = star(c, CX, yh, 7, BR_T, 0.95 * fo)
        # ---- C: the verse (a breath): calm, light, very little movement
        if 13.1 <= t < 19.8:
            fo = 1 - ease(seg(t, 19.25, 19.65)); B = ease(seg(t, 13.1, 13.9)) * fo
            if B > 0.01:
                xx = np.arange(W, dtype=np.float32)[None, :]; g = np.exp(-((xx - CX) / 420) ** 2) * np.clip(1 - np.abs(yv - 400) / 330, 0, 1)
                c = c + (C('FFEFD2') - c) * (g * 0.10 * B)[..., None]
                c = arch(c, 120, 960, 600, 200, 1.0, 0.45 * B, BR_T)
            for its, w_ in VL:
                for it in its:
                    q = t - it['st'] + 0.08
                    if q > 0: p = ease(q / 0.6); c = put(c, it['img'], it['x'], it['y'] - 10 * (1 - p), min(1, q / 0.45) * fo, blur=2.0 * (1 - p), hs=0.75)
            ra = ease(seg(t, 13.6, 14.4)) * fo
            if ra > 0.01: c = put(c, REF, REFX, REFY, ra, hs=0.6)
        # ---- D: the triple oath (three related beats) then the certainty
        if 19.8 <= t < 23.3:
            fo = 1 - ease(seg(t, 22.95, 23.2))
            for it in D1:
                q = t - it['st'] + 0.05
                if q > 0: p = ease(q / 0.45); c = put(c, it['img'], it['x'], it['y'] + 10 * (1 - p), min(1, q / 0.3) * fo)
            for it in D2:
                q = t - it['st'] + 0.05
                if q > 0: p = ease(q / 0.35); c = put(c, it['img'], it['x'], it['y'], min(1, q / 0.15) * fo, 1.12 - 0.12 * p)
            for it in D3:
                q = t - it['st'] + 0.05
                if q > 0:
                    c = put(c, star_iris(it['img'], q / 0.5) if q < 0.5 else it['img'], it['x'], it['y'], fo, hs=0.8, shadow=0.35)
                    ps = seg(q, 0.5, 1.1)
                    if 0 < ps < 1: c = mg.put(c, sheen(it['img'], ps), it['x'], it['y'], 1.0, 0.55 * fo)
            for i_, it in enumerate((D1 + D2 + D3)[:-1]):      # a fine gold link grows from one oath word to the next
                nx = (D1 + D2 + D3)[i_ + 1]; p = ease(seg(t, nx['st'] - 0.1, nx['st'] + 0.4))
                if p > 0.01:
                    xa = it['x'] - wl(it['img']) / 2 - 18; xb = nx['x'] + wl(nx['img']) / 2 + 18
                    c = hair(c, xa, 372, xa + (xb - xa) * p, 372, BR_M, 0.85 * fo, 2)
        if t >= 22.95:
            fo = 1 - ease(seg(t, TE + 0.2, TE + 0.8)); c = words(c, D4, t, fo, rise=14, dur=0.35, hs=0.78, shadow=0.35)
            p = ease(seg(t, 24.4, 25.0)) * fo; hw = (wD4 / 2 + 30) * p
            if hw > 3: c = hair(c, CX - hw, 372, CX - 16, 372, BR_M, 0.85 * fo, 2); c = hair(c, CX + 16, 372, CX + hw, 372, BR_M, 0.85 * fo, 2); c = star(c, CX, 372, 7 * p, BR_T, fo)
            ps = seg(t, 24.0, 24.7)
            if 0 < ps < 1: it = D4[3]; c = mg.put(c, sheen(it['img'], ps), it['x'], it['y'], 1.0, 0.5 * fo)
    # credit (top, beside the logo) during A–B; logo throughout
    ca = ease(seg(t, 0.5, 1.2)) * (1 - ease(seg(t, 12.9, 13.3)))
    if cover is not None: ca = 0.0
    if ca > 0.01: c = put(c, CREDIT, 222 + wl(CREDIT) / 2, 246, ca * 0.92, hs=0.6)
    la = 1 - ease(seg(t, TE, TE + 0.6))
    if la > 0.01: c = mg.put(c, LOGO, 150, 246, 1.0, la)
    if t >= TE:
        p = ease(seg(t, TE, TE + 1.3)); op = OPEN[int(np.clip((t - TE) * 30, 0, 149))].astype(np.float32)
        c = cv2.GaussianBlur(c, (0, 0), 0.1 + 6 * p) * (1 - p) + op * p if p < 1 else op
    return c

NOISE = [np.random.default_rng(i).standard_normal((H, W, 1)).astype(np.float32) * 1.3 for i in range(4)]
def final_frame(k): return np.clip(frame(k) + NOISE[k % 4], 0, 255).astype(np.uint8)

OCC = json.load(open(Q + 'occ.json'))
def check():
    bad = []; worst = 1e9
    for k in range(0, int(TE * FPS), 2):
        t = k / FPS; occ = OCC[min(k, NSRC - 1)]
        f = FACES[min(k, NSRC - 1)]
        if f:
            fx0, fy0 = to_c(t, f[0], f[1]); fx1, fy1 = to_c(t, f[0] + f[2], f[1] + f[3])
            if fx1 > SAFE[2] + 40: bad.append((round(t, 2), 'face under the buttons', int(fx1)))
        for name, its, t0, t1 in BLOCKS:
            if not (t0 <= t < t1): continue
            vis = [i for i in its if t >= i['st'] - 0.06]
            if not vis: continue
            for yrow in sorted(set(i['y'] for i in vis)):                       # each line on its own
                x0, y0, x1, y1 = box([i for i in vis if i['y'] == yrow])
                if x0 < SAFE[0] or x1 > SAFE[2] or y0 < SAFE[1]: bad.append((round(t, 2), name, 'outside safe', int(x0), int(x1), int(y0)))
                for b in range(30):
                    if occ[b] >= 1708: continue
                    cx0, cy = to_c(t, b * 40, occ[b]); cx1, _ = to_c(t, b * 40 + 40, 0)
                    if cx1 < x0 or cx0 > x1: continue
                    gap = cy - y1; worst = min(worst, gap)
                    if gap < 12: bad.append((round(t, 2), name, int(yrow), int(x0), int(x1), int(y1), int(cy), int(cx0)))
    return worst, bad

# ---------------------------------------------------------------- covers (his real frames; a neutral editorial line; no old headline)
def make_cover(kind):
    if kind == 'A':                                         # speaker-centred portrait
        t = 4.6; c = plate(t, int(t * FPS))
        r1, _ = row([('من', 'thm_disp', 112, 'ivory', 0), ('خطبة', 'thm_disp', 112, 'ivory', 0), ('الجمعة', 'thm_disp', 112, 'bronze', 0)], 380)
        for it in r1: c = put(c, it['img'], it['x'], it['y'], 1.0, hs=0.8, shadow=0.35)
        c = arch(c, 150, 930, 560, 230, 1.0, 0.6)
    elif kind == 'B':                                       # arch and lattice: the verse reference
        t = 15.0; c = plate(t, int(t * FPS)); c = arch(c, 120, 960, 600, 200, 1.0, 0.6, BR_T)
        r1, _ = row([('أَلَا', 'amiriq', 74, 'quran', 0), ('إِنَّ', 'amiriq', 74, 'quran', 0), ('نَصْرَ', 'amiriq', 74, 'quran', 0), ('اللَّهِ', 'amiriq', 74, 'quran', 0), ('قَرِيبٌ', 'amiriq', 74, 'quran', 0)], 400, sp=22)
        for it in r1: c = put(c, it['img'], it['x'], it['y'], 1.0, hs=0.8)
        c = put(c, REF, CX, 520, 1.0, hs=0.6)
    elif kind == 'C':                                       # typography-led on the panel colours, his frame inset
        c = cv2.resize(archive_ground(H // 4, W // 4), (W, H), interpolation=cv2.INTER_CUBIC); c = c + (BR_T - c) * (LAT * 0.16)[..., None]
        f = plate(4.6, int(4.6 * FPS)); c[700:1560, 110:970] = f[620:1480, 110:970]
        for (x0, y0, x1, y1) in ((106, 696, 974, 696), (106, 1564, 974, 1564), (106, 696, 106, 1564), (974, 696, 974, 1564)): c = hair(c, x0, y0, x1, y1, BR_M, 1.0, 3)
        r1, _ = row([('من', 'thm_disp', 120, 'ivory', 0), ('خطبة', 'thm_disp', 120, 'ivory', 0), ('الجمعة', 'thm_disp', 120, 'bronze', 0)], 420)
        for it in r1: c = put(c, it['img'], it['x'], it['y'], 1.0, hs=0.7)
        c = put(c, REF, CX, 560, 1.0, hs=0.5)
    else:                                                   # D: the final gesture
        t = 24.4; c = plate(t, int(t * FPS))
        r1, _ = row([('لا', 'thm_disp', 84, 'ivory', 0), ('نشكّ', 'thm_disp', 84, 'ivory', 0), ('أن', 'thm_disp', 84, 'ivory', 0), ('النصر', 'thm_disp', 100, 'bronze', 0), ('قادم', 'thm_disp', 84, 'ivory', 0)], 300)
        for it in r1: c = put(c, it['img'], it['x'], it['y'], 1.0, hs=0.8, shadow=0.35)
    c = mg.put(c, LOGO, 150, 246, 1.0, 1.0)
    return np.clip(c + NOISE[0], 0, 255).astype(np.uint8)

def reels_overlay(im):
    o = im.astype(np.float32).copy(); sh = np.zeros_like(o)
    cv2.rectangle(sh, (0, 0), (W, 165), (40, 40, 40), -1); cv2.rectangle(sh, (0, 1560), (W, H), (40, 40, 40), -1)
    for j in range(5): cv2.rectangle(sh, (950, 1000 + j * 115), (1040, 1080 + j * 115), (40, 40, 40), -1)
    m = (sh.sum(2, keepdims=True) > 0).astype(np.float32); o = o * (1 - 0.55 * m) + sh * 0.55 * m
    cv2.rectangle(o, (SAFE[0], SAFE[1]), (SAFE[2], SAFE[3]), (0, 255, 255), 3)
    return np.clip(o, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    if A[1] == 'check':
        w, b = check(); print('closest text-to-head/hand gap', round(w, 1), 'px; problems', len(b)); print(b[:25])
    elif A[1] == 'still':
        os.makedirs(Q + 'st', exist_ok=True); tiles = []
        for ts in [float(x) for x in A[2:]]:
            im = final_frame(int(round(ts * FPS))); cv2.imwrite(Q + f'st/s_{ts:05.2f}.jpg', im); tiles.append(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA))
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(Q + 'st/sheet.jpg', np.vstack([np.hstack(tiles[i:i + 8]) for i in range(0, len(tiles), 8)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    elif A[1] == 'qc':
        tiles = [cv2.resize(reels_overlay(final_frame(int(round(float(ts) * FPS)))), (300, 533), interpolation=cv2.INTER_AREA) for ts in A[2:]]
        while len(tiles) % 6: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(Q + 'qc_reels.jpg', np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    elif A[1] == 'covers':
        od = A[2]; os.makedirs(od, exist_ok=True); tiles = []
        for kd, nm in (('A', 'cover-A-speaker-selected'), ('B', 'cover-B-arch-verse'), ('C', 'cover-C-editorial'), ('D', 'cover-D-final-gesture')):
            im = make_cover(kd); cv2.imwrite(f'{od}/{nm}.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 93]); tiles.append(cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA))
        cv2.imwrite(Q + 'covsheet.jpg', np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 88])
    elif A[1] == 'final':
        out, cover, voice = A[2], A[3], A[4]
        cov = cv2.resize(cv2.imread(cover), (W, H)); NC = 6; total = (NC + NF) / FPS
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', voice,
                               '-filter_complex', f'[1:a]adelay=200|200,apad,atrim=0:{total:.4f}[a]', '-map', '0:v', '-map', '[a]',
                               '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-maxrate', '9000k', '-bufsize', '18000k', '-pix_fmt', 'yuv420p',
                               '-profile:v', 'high', '-level', '4.1', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for j in range(NC): pr.stdin.write(cov.tobytes())
        for k in range(NF):
            pr.stdin.write(final_frame(k).tobytes())
            if k % 150 == 0: print(k, '/', NF, flush=True)
        pr.stdin.close(); pr.wait(); print('final done', NC + NF, 'frames', round(total, 3), 's')
