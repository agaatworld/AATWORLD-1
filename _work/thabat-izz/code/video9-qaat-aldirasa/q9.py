# VIDEO 9 «انتقلنا من قاعات الدراسة إلى الجبهات» — vertical 1080x1920 30 fps (owner's brief, 29 Nov). ONE style.
# The two real shots are kept: the close-up of the hand (0-3.9 s) and the group shot. A virtual camera frames them for 9:16:
# the close-up with a slow push; at the cut a thin bronze frame around the detail expands to the full group (the reveal),
# then a measured push-in toward the speaker during the central phrase. Outside the source frame the picture continues as a
# soft, darkened reflection (no stretching, nothing invented). All words sit in the space above the heads (checked per frame).
# «قاعات الدراسة» sits in ruled, ordered lines; on «إلى… الجبهات» the lines open outward (the hesitation «آآ» is the build-up)
# and «الجبهات» lands as the strongest moment. «السهول» wide, «والوديان» flowing, «والجبال» rising. Voice only. Silent brand outro.
import sys, os, json
sys.path.insert(0, '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/brand')
_a = list(sys.argv); sys.argv = [_a[0], 'B']
from km import *
sys.argv = _a; A = _a
import mg, subprocess
S = '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/'
Q = os.path.dirname(os.path.abspath(__file__)) + '/'
W, H, FPS = 1080, 1920, 30; CX = 540
CUT = 3.90; SRC_N = 409
TO = 13.45                                                  # outro starts (last word ends 13.30)
COVER_F = 6                                                 # the cover is the first 0.2 s
NB = int((TO + 5.0 + 0.3) * FPS); NF = COVER_F + NB
mg.FONTS['hail'] = S + 'fonts_user/HailElastic-Light.ttf'
mg.FONTS['thm_disp'] = '/home/user/final/handoff/private/fonts/thmanyahserifdisplay-Black.ttf'
IVORY = C('F4EEDF'); INK2 = C('080D18'); NAVYB = C('0B1428')
BR_T, BR_M, BR_B = C('EED9A8'), C('A97E3C'), C('D9B46E')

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
SRC = _Src(S + 'v69/h9.mp4')
OPEN = _Src('/home/user/final/Kalima_Muqawama_Brand_Kit/Deliverables/Logo_Animation/KM_Intro_Logo_Opener_5s.mp4')
FACES = json.load(open(Q + 'faces9.json'))

# ---------------------------------------------------------------- virtual camera: source anchor (ax, ay) → canvas (540, cy), scale s
def camera(t):
    if t < CUT:
        return 880.0, 490.0, 1010.0, 0.95 + 0.05 * eio(seg(t, 0.0, CUT))           # the detail: a slow push toward the hand
    s = 0.80 - 0.029 * ease(seg(t, CUT, CUT + 0.45))                               # the reveal settles on the whole group
    s += (1.0 - 0.771) * eio(seg(t, 4.3, 9.4))                                      # measured push-in during the central phrase
    s += 0.03 * eio(seg(t, 12.6, 13.6))                                             # a last, slight lean in on «والجبال»
    cy = 930.0 + 14 * eio(seg(t, 12.6, 13.6))                                       # … with a restrained upward tilt (picture lowers)
    return 977.0, 232.0, cy, s

def grade(f, close):
    x = f.astype(np.float32) / 255
    L = (0.114 * x[..., 0] + 0.587 * x[..., 1] + 0.299 * x[..., 2])[..., None]
    x = x + (1 - x) * 0.07 * (1 - L) ** 2                                           # a little more in the shade under the trees
    x = L + (x - L) * 1.03; x = np.clip((x - 0.5) * 1.03 + 0.5, 0, 1)
    x = np.where(x > 0.86, 0.86 + (x - 0.86) * 0.55, x)                              # tame the sunlit wall and sky
    return x * 255

def plate(t):
    k = min(int(round(t * FPS)), SRC_N - 1)
    if t >= CUT and k < 117: k = 117                                                 # never show a close-up frame after the cut
    if t < CUT and k >= 117: k = 116
    f = grade(SRC[k], t < CUT)
    ax, ay, cy, s = camera(t)
    M = np.float32([[s, 0, CX - s * ax], [0, s, cy - s * ay]])
    main = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    ins = cv2.warpAffine(np.ones(f.shape[:2], np.uint8), M, (W, H), flags=cv2.INTER_NEAREST, borderValue=0)
    dist = cv2.distanceTransform((1 - ins).astype(np.uint8), cv2.DIST_L2, 3)
    sm = cv2.resize(cv2.GaussianBlur(cv2.resize(main, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 5), (W, H), interpolation=cv2.INTER_LINEAR)
    o = np.clip(dist / 55, 0, 1)[..., None]; dk = np.clip(dist / 330, 0, 1)[..., None]
    c = main * (1 - o) + sm * o
    return c * (1 - 0.6 * dk) + NAVYB * 0.5 * dk, M, k

# ---------------------------------------------------------------- type
def bronze(w, fk, size):
    a = rtl_line([(w, (255, 255, 255))], fk, size); al = a[..., 3]; h = al.shape[0]
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    col = np.where(y < 0.5, BR_T + (BR_M - BR_T) * (y / 0.5), BR_M + (BR_B - BR_M) * ((y - 0.5) / 0.5))
    return np.dstack([np.broadcast_to(col, al.shape + (3,)).copy(), al])
_I = {}
def img(w, fk, size, kind='ivory'):
    key = (w, fk, size, kind)
    if key not in _I: _I[key] = bronze(w, fk, size) if kind == 'bronze' else rtl_line([(w, IVORY)], fk, size)
    return _I[key]
_H = {}
def halo(im, strength=0.6):
    key = (id(im), strength)
    if key not in _H or _H[key][0] is not im:
        P = 30; a = np.pad(im[..., 3].astype(np.float32), P)
        g = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))), (0, 0), 13) * strength
        st = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), 1.0) * 0.75
        _H[key] = (im, np.dstack([np.ones(a.shape + (3,), np.float32) * INK2, np.clip(np.maximum(g, st), 0, 1)]))
    return _H[key][1]
def row(words, y, sp=26):
    ims = [img(w, fk, sz, kd) for w, fk, sz, kd, _ in words]; wl = [im.shape[1] - 32 for im in ims]
    tot = sum(wl) + sp * (len(wl) - 1); x = CX + tot / 2; out = []
    for (w, fk, sz, kd, st), im, l in zip(words, ims, wl): out.append(dict(img=im, x=x - l / 2, y=y, st=st, w=w, l=l)); x -= l + sp
    return out, tot

T1, _ = row([('نحن', 'hail', 66, 'ivory', 0.66), ('وطلابُنا', 'hail', 66, 'ivory', 1.08)], 400)
T2, wt2 = row([('الأفاضلُ', 'hail', 66, 'ivory', 2.10), ('الكرام', 'hail', 66, 'ivory', 3.10)], 488)
P1, _ = row([('انتقلنا', 'hail', 62, 'ivory', 4.15), ('من', 'hail', 62, 'ivory', 4.62)], 372)
P2, wp2 = row([('قاعاتِ', 'thm_disp', 96, 'ivory', 4.76), ('الدراسة', 'thm_disp', 96, 'ivory', 5.64)], 470, sp=34)
P3a, _ = row([('إلى', 'hail', 66, 'ivory', 7.38)], 598)
P3b, wp3 = row([('الجبهات', 'thm_disp', 124, 'bronze', 9.22)], 598)
L0, _ = row([('وإلى', 'hail', 58, 'ivory', 11.22)], 345)
L1, wl1 = row([('السهول', 'thm_disp', 96, 'ivory', 11.78)], 430)
L2, wl2 = row([('والوديان', 'thm_disp', 96, 'ivory', 12.36)], 530)
L3, wl3 = row([('والجبال', 'thm_disp', 104, 'bronze', 12.86)], 632)
# «إلى» and «الجبهات» share one centred row
_tot = P3a[0]['l'] + 26 + P3b[0]['l']; _x = CX + _tot / 2
P3a[0]['x'] = _x - P3a[0]['l'] / 2; P3b[0]['x'] = _x - P3a[0]['l'] - 26 - P3b[0]['l'] / 2
CREDIT = rtl_line([('المصدر: المقطع المتداول', C('D9CBB0'))], 'plex', 28)
LOGO = logo_rgba(118)
# text blocks (time range, canvas y-bottom) for the face check
BLOCKS = [(0.4, 3.75, 530), (4.0, 11.15, 673), (11.1, TO + 0.4, 688)]

def put(c, it, a, dx=0, dy=0, s=1.0, wipe=None, blur=0.0, hs=0.6, im=None):
    if a <= 0.01: return c
    im = it['img'] if im is None else im
    c = mg.put(c, halo(im, hs), it['x'] + dx, it['y'] + dy, s, a)
    return mg.put(c, im, it['x'] + dx, it['y'] + dy, s, a, wipe=wipe, blur=blur)
def centre_open(im, p):
    """reveal from the centre outward (both sides)"""
    w = im.shape[1]; half = (w / 2 + 6) * ease(p); x = np.arange(w, dtype=np.float32)
    out = im.copy(); out[..., 3] = im[..., 3] * np.clip((half - np.abs(x - w / 2)) / 8.0, 0, 1)[None, :]; return out
def upmask(im, p):
    h = im.shape[0]; edge = h * (1 - ease(p)); y = np.arange(h, dtype=np.float32)
    out = im.copy(); out[..., 3] = im[..., 3] * np.clip((y - edge) / 10.0 + 0.5, 0, 1)[:, None]; return out
def sheen(im, p):
    w = im.shape[1]; band = np.exp(-((np.arange(w, dtype=np.float32) - w * (1.2 - 1.4 * p)) / (w * 0.12)) ** 2)
    return np.dstack([np.ones(im.shape[:2] + (3,), np.float32) * C('FFF3D6'), im[..., 3] * band[None, :]])
def rect(c, x0, y0, x1, y1, col, a, w=2):
    for (p, q) in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        c = hair(c, p[0], p[1], q[0], q[1], col, a, w)
    return c
def corners(c, x0, y0, x1, y1, L, col, a, w=2):
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        c = hair(c, x, y, x + sx * L, y, col, a, w); c = hair(c, x, y, x, y + sy * L, col, a, w)
    return c
def poly(c, pts, col, a, w=2):
    for p, q in zip(pts[:-1], pts[1:]): c = hair(c, p[0], p[1], q[0], q[1], col, a, w)
    return c

def body(t, cover=False):
    c, M, ks = plate(t)
    # ---- 0:00-3:90 the detail
    if t < CUT + 0.05:
        fo = 1 - ease(seg(t, 3.42, 3.75))
        for it in T1 + T2:
            q = t - it['st']
            if q >= -0.04: c = put(c, it, min(1, (q + 0.04) / 0.2) * fo, dy=10 * (1 - ease(q / 0.25)))
        p = ease(seg(t, 0.4, 1.3)) * fo; hw = wt2 / 2 * p
        if hw > 3: c = hair(c, CX - hw, 548, CX + hw, 548, BR_M, 0.85 * fo, 2)
        # a fine bronze focus frame forms around the hand just before the cut
        pf = ease(seg(t, 3.5, 3.86))
        if pf > 0.01:
            x0, y0, x1, y1 = 285, 785, 796, 1240
            c = corners(c, x0, y0, x1, y1, 30 + 120 * pf, BR_T, 0.9 * pf, 2)
    # ---- the reveal: the frame expands from the detail to the whole group
    if CUT <= t < CUT + 0.6:
        p = ease(seg(t, CUT, CUT + 0.5)); a = 1 - seg(t, CUT + 0.15, CUT + 0.6)
        x0 = 285 + (20 - 285) * p; y0 = 785 + (750 - 785) * p; x1 = 796 + (1060 - 796) * p; y1 = 1240 + (1510 - 1240) * p
        c = rect(c, x0, y0, x1, y1, BR_T, 0.9 * a, 2)
    # ---- «انتقلنا من قاعات الدراسة»: ordered, ruled lines
    if CUT <= t < 11.3:
        fo = 1 - ease(seg(t, 10.85, 11.15))
        for it in P1:
            q = t - it['st']
            if q >= -0.04: c = put(c, it, min(1, (q + 0.04) / 0.2) * fo, dy=10 * (1 - ease(q / 0.25)))
        # the ruled frame of the study hall: two rules and three ticks drawn in order, then opening outward on «إلى»
        pr = ease(seg(t, 4.55, 5.2)); po = eio(seg(t, 7.3, 9.3)); hw = (wp2 / 2 + 30)
        if pr > 0.01:
            yt = 416 - 90 * po; yb = 526 + 120 * po; xl = CX - hw - (200 - (CX - hw - 0)) * 0 ; xr = CX + hw
            xl2 = CX - hw - (CX - hw - 200) * po; xr2 = CX + hw + (880 - CX - hw) * po
            a = 0.85 * fo * (1 - 0.35 * po)
            c = hair(c, xr2, yt, xr2 - (xr2 - xl2) * pr, yt, BR_M, a, 2)
            c = hair(c, xl2, yb, xl2 + (xr2 - xl2) * pr, yb, BR_M, a, 2)
            for j, xt in enumerate((CX + hw, CX, CX - hw)):
                pj = ease(seg(t, 4.7 + 0.18 * j, 5.1 + 0.18 * j)); xo = xt + (xt - CX) * 1.2 * po
                if pj > 0.01 and (j != 1 or po < 0.6): c = hair(c, xo, yt + 14, xo, yt + 14 + (yb - yt - 28) * pj, BR_M, a * (1 - po if j == 1 else 1), 2)
        for it in P2:
            q = t - it['st']
            if q >= -0.04: c = put(c, it, min(1, (q + 0.04) / 0.22) * fo, wipe=ease(q / 0.4))
        # ---- «إلى… الجبهات»
        for it in P3a:
            q = t - it['st']
            if q >= -0.04: c = put(c, it, min(1, (q + 0.04) / 0.2) * fo, dy=10 * (1 - ease(q / 0.25)))
        for it in P3b:
            q = t - it['st']
            if q < -0.02: continue
            p = ease(q / 0.34); a = min(1, (q + 0.02) / 0.1) * fo
            c = mg.put(c, np.dstack([np.zeros(it['img'].shape[:2] + (3,), np.float32), it['img'][..., 3] * 0.5]), it['x'] + 4 + 8 * (1 - p), it['y'] + 8 + 10 * (1 - p), 1 + 0.28 * (1 - p), a)
            c = put(c, it, a, s=1 + 0.28 * (1 - p), im=centre_open(it['img'], q / 0.34) if q < 0.34 else None, hs=0.75)
            ps = seg(q, 0.35, 0.95)
            if 0 < ps < 1 and not cover: c = mg.put(c, sheen(it['img'], ps), it['x'], it['y'], 1.0, 0.55 * fo)
    # ---- «وإلى السهول والوديان والجبال»
    if t >= 11.1:
        fo = 1 - ease(seg(t, TO, TO + 0.45))
        for it in L0:
            q = t - it['st']
            if q >= -0.04: c = put(c, it, min(1, (q + 0.04) / 0.2) * fo, dy=8 * (1 - ease(q / 0.25)))
        for it in L1:                                                                 # wide: opens from the centre on a long horizon line
            q = t - it['st']
            if q >= -0.02:
                c = put(c, it, min(1, (q + 0.02) / 0.15) * fo, im=centre_open(it['img'], q / 0.4) if q < 0.4 else None)
                p = ease(q / 0.55); hw = 420 * p
                c = hair(c, CX - hw, 482, CX + hw, 482, BR_M, 0.8 * fo, 2)
        for it in L2:                                                                 # flowing: it comes down along a gentle curve
            q = t - it['st']
            if q >= -0.02:
                p = ease(q / 0.5); a = min(1, (q + 0.02) / 0.15) * fo
                c = put(c, it, a, dx=40 * (1 - p), dy=-34 * (1 - p) ** 2)
                pw = ease(q / 0.6); xs = np.linspace(CX + 260, CX + 260 - 520 * pw, 40)
                pts = [(x, 580 + 7 * np.sin((x - CX) / 38.0)) for x in xs]
                c = poly(c, pts, BR_M, 0.75 * fo, 2)
        for it in L3:                                                                 # rising: up from below, with rising slopes either side
            q = t - it['st']
            if q >= -0.02:
                p = ease(q / 0.45); a = min(1, (q + 0.02) / 0.12) * fo
                c = put(c, it, a, dy=20 * (1 - p), im=upmask(it['img'], q / 0.45) if q < 0.45 else None, hs=0.75)
                pk = ease(seg(q, 0.1, 0.7)); half = it['l'] / 2 + 24
                for sgn in (-1, 1):
                    x0 = CX + sgn * half; pts = [(x0, 652), (x0 + sgn * 60, 618), (x0 + sgn * 100, 640), (x0 + sgn * 170, 596), (x0 + sgn * 230, 652)]
                    n = 1 + int(pk * (len(pts) - 1)); c = poly(c, pts[:n + 1] if n < len(pts) else pts, BR_M, 0.7 * pk * fo, 2)
                ps = seg(q, 0.45, 1.0)
                if 0 < ps < 1 and not cover: c = mg.put(c, sheen(it['img'], ps), it['x'], it['y'], 1.0, 0.5 * fo)
    # ---- credit, logo
    ca = ease(seg(t, 0.5, 1.2)) * (1 - ease(seg(t, TO - 0.2, TO + 0.3)))
    if ca > 0.01 or cover: c = mg.put(c, halo(CREDIT, 0.5), CX, 298, 1.0, max(ca, cover) * 0.9); c = mg.put(c, CREDIT, CX, 298, 1.0, max(ca, cover) * 0.9)
    la = 1 - ease(seg(t, TO, TO + 0.6))
    if la > 0.01: c = mg.put(c, LOGO, 118, 348, 1.0, la)
    # ---- silent outro: the brand intro enters while the picture is still open
    if t >= TO:
        p = ease(seg(t, TO, TO + 1.2)); op = OPEN[int(np.clip((t - TO) * 30, 0, 149))].astype(np.float32)
        c = cv2.GaussianBlur(c, (0, 0), 0.1 + 6 * p) * (1 - p) + op * p if p < 1 else op
    return c, M, ks

COVER = None
def frame(k):
    if k < COVER_F: return COVER
    t = (k - COVER_F) / FPS
    c, _, _ = body(t)
    g = np.random.default_rng(k).standard_normal((H, W, 1)).astype(np.float32) * 1.3
    return np.clip(c + g, 0, 255).astype(np.uint8)

def face_check():
    worst = 1e9; bad = []
    for kk in range(int(TO * FPS)):
        t = kk / FPS; ax, ay, cy, s = camera(t); ks = min(int(round(t * FPS)), SRC_N - 1)
        if t >= CUT and ks < 117: ks = 117
        for (x, y, w, h) in FACES[ks]:
            if h < 40: continue
            fx0 = CX + (x - ax) * s; fx1 = CX + (x + w - ax) * s; fy0 = cy + (y - 0.25 * h - ay) * s   # include hair/headwear
            if fx1 < 0 or fx0 > W: continue
            for a0, a1, yb in BLOCKS:
                if a0 <= t < a1:
                    gap = fy0 - yb; worst = min(worst, gap)
                    if gap < 15: bad.append((round(t, 2), int(fx0), int(fx1), int(fy0), yb))
    return worst, bad

def make_cover(kind):
    if kind in ('A', 'C'):
        t = 9.8 if kind == 'A' else 2.0
        c, _, _ = plate(t)
        y1, y2 = (430, 585) if kind == 'A' else (400, 560)
    else:
        c = cv2.resize(archive_ground(H // 4, W // 4), (W, H), interpolation=cv2.INTER_CUBIC)
        f = grade(SRC[200], False); win = cv2.resize(f, (1000, 563), interpolation=cv2.INTER_AREA)
        c[1030:1593, 40:1040] = win; c = rect(c, 36, 1026, 1044, 1597, BR_M, 1.0, 3)
        y1, y2 = 560, 760
    r1, w1 = row([('من', 'hail', 76, 'ivory', 0), ('قاعاتِ', 'thm_disp', 108, 'ivory', 0), ('الدراسة', 'thm_disp', 108, 'ivory', 0)], y1, sp=30)
    for it in r1: c = put(c, it, 1.0, hs=0.75)
    r2, w2 = row([('إلى', 'hail', 80, 'ivory', 0), ('الجبهات', 'thm_disp', 156, 'bronze', 0)], y2, sp=30)
    for it in r2: c = put(c, it, 1.0, hs=0.8)
    if kind == 'B':                                         # the study hall's ruled order, opening outward under «الجبهات»
        c = rect(c, CX - w1 / 2 - 34, y1 - 62, CX + w1 / 2 + 34, y1 + 66, BR_M, 0.95, 2)
        for sgn in (-1, 1):
            c = hair(c, CX + sgn * (w2 / 2 + 30), y2 + 70, CX + sgn * 520, y2 + 110, BR_M, 0.9, 2)
    else:
        c = hair(c, CX - w1 / 2 - 20, y1 + 68, CX + w1 / 2 + 20, y1 + 68, BR_M, 0.9, 2)
    c = mg.put(c, halo(CREDIT, 0.5), CX, 298, 1.0, 0.9); c = mg.put(c, CREDIT, CX, 298, 1.0, 0.9); c = mg.put(c, LOGO, 118, 348, 1.0, 1.0)
    return np.clip(c, 0, 255).astype(np.uint8)

if __name__ == '__main__' and A[1] == 'covers':
    od = A[2]; os.makedirs(od, exist_ok=True); tiles = []
    for kd, nm in (('A', 'cover-A-speaker-selected'), ('B', 'cover-B-editorial'), ('C', 'cover-C-opening-detail')):
        im = make_cover(kd); cv2.imwrite(f'{od}/{nm}.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 93]); tiles.append(cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA))
    cv2.imwrite(Q + 'covsheet.jpg', np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 88])

if __name__ == '__main__':
    if A[1] == 'check':
        w, b = face_check(); print('closest face-to-text gap', round(w, 1), 'px; frames under 15 px:', len(b), b[:10])
    elif A[1] == 'still':
        os.makedirs(Q + 'st', exist_ok=True)
        for ts in A[2:]:
            c, _, _ = body(float(ts)); cv2.imwrite(Q + f'st/s_{float(ts):05.2f}.jpg', np.clip(c, 0, 255).astype(np.uint8))
    elif A[1] == 'cover':
        t = float(A[2]); c, _, _ = body(t, cover=True); cv2.imwrite(A[3], np.clip(c, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 94])
    elif A[1] == 'render':
        COVER = cv2.imread(A[2]); out = A[3]; total = NF / FPS
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-i', Q + 'voice9n.wav',
                               '-filter_complex', f'[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay=200|200,apad,atrim=0:{total:.3f}[a]',
                               '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '9000k', '-bufsize', '18000k',
                               '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000',
                               '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for k in range(NF): pr.stdin.write(frame(k).tobytes())
        pr.stdin.close(); pr.wait(); print('done', out, NF, 'frames', round(total, 2), 's')
