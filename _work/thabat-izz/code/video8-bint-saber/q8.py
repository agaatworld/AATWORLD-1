# VIDEO 8 «أنا بنت صبر الأبيّة», vertical 1080x1920, 30 fps (owner's brief, 29 Nov).
# The real girl, gently stabilised (80 % of the handheld shake removed, its breathing kept), framed so the bushes above her head
# hold the words. Four gestures, four typographic moments: a prayer that opens from a fine gold line; «نحن راقدين» settling to rest
# as her head reaches her hands; «هم بالجبال» with fine contour lines drifting the way she points; «أنا بنت صبر» with an embroidery
# line in her dress's colours; «الأبيّة», the strongest word, rising with her fist. Words in deep navy with a soft ivory halo
# (the scene is bright), key words in antique gold. Voice-only track (the generator hum removed), no music. Silent brand outro.
import sys, os, json
sys.path.insert(0, '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/brand')
_a = list(sys.argv); sys.argv = [_a[0], 'B']
from km import *
sys.argv = _a; A = _a
import mg, subprocess
S = '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/'
Q = os.path.dirname(os.path.abspath(__file__)) + '/'
W, H, FPS = 1080, 1920, 30; CX = 540
mg.FONTS['hail'] = S + 'fonts_user/HailElastic-Light.ttf'
mg.FONTS['thm_disp'] = '/home/user/final/handoff/private/fonts/thmanyahserifdisplay-Black.ttf'
NAVY_T = C('14223F'); IVORY = C('FBF7EC'); GOLD_T, GOLD_M, GOLD_B = C('E2C27F'), C('9A6F2E'), C('C49A52')
EMB = [C('B0333A'), C('2E7D5A'), C('F2EEE4'), C('17181C')]        # red, green, white, black from her embroidered panel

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
SRC = _Src(S + 'v69/h8.mp4'); NSRC = 552
OPEN = _Src('/home/user/final/Kalima_Muqawama_Brand_Kit/Deliverables/Logo_Animation/KM_Intro_Logo_Opener_5s.mp4')
TE = 18.25                                                 # the outro enters while the last frame (fist raised) is still open
NF = int((TE + 5.0 + 0.2) * FPS)

# ---------------------------------------------------------------- stabilisation
P = np.array(json.load(open(Q + 'campath.json'))['path'])          # frame0 → frame n: tx, ty, angle, log-scale
def gsmooth(x, sg):
    r = int(3 * sg); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sg) ** 2); k /= k.sum()
    xp = np.pad(x, ((r, r), (0, 0)), mode='reflect'); return np.stack([np.convolve(xp[:, i], k, 'valid') for i in range(x.shape[1])], 1)
PS = gsmooth(P, 8.0)
KEEP = 0.2                                                 # keep 20 % of the handheld movement
def mat(p):
    s = np.exp(p[3]); c, sn = np.cos(p[2]) * s, np.sin(p[2]) * s
    return np.array([[c, -sn, p[0]], [sn, c, p[1]], [0, 0, 1]])
def stab(k):
    k = min(k, NSRC - 1)
    tgt = PS[k] + KEEP * (P[k] - PS[k])
    return mat(tgt) @ np.linalg.inv(mat(P[k]))            # frame k → its gently smoothed position

# ---------------------------------------------------------------- framing (anchor point in stabilised source px → canvas (540, CY))
CY = 930.0
KEYS = [(0.0, 1.08, 760, 1020), (2.3, 1.12, 765, 1010), (3.0, 1.12, 765, 1010), (4.6, 1.12, 690, 1040), (6.0, 1.12, 700, 1035),
        (7.6, 1.08, 745, 1010), (10.0, 1.09, 740, 1010), (11.2, 1.10, 735, 1020), (14.8, 1.10, 735, 1020), (17.7, 1.17, 655, 950),
        (18.6, 1.175, 655, 948)]
def frame_cam(t):
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(KEYS, KEYS[1:]):
        if t0 <= t <= t1:
            p = eio((t - t0) / (t1 - t0)); return z0 + (z1 - z0) * p, x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    return KEYS[-1][1:]
def canvas_M(t, k):
    z, ax, ay = frame_cam(t); s = 0.75 * z
    hw = CX / s + 28; ax = float(np.clip(ax, hw, 1440 - hw))       # stay inside the real picture horizontally
    Z = np.array([[s, 0, CX - s * ax], [0, s, CY - s * ay], [0, 0, 1]])
    return Z @ stab(k)

def grade(f):
    x = f.astype(np.float32) / 255
    L = (0.114 * x[..., 0] + 0.587 * x[..., 1] + 0.299 * x[..., 2])[..., None]
    x = x + (1 - x) * 0.05 * (1 - L) ** 3                  # a breath of light in the shadows, the abaya stays black
    x = np.clip((x - 0.5) * 1.04 + 0.5, 0, 1) * np.array([0.985, 1.0, 1.012], np.float32)   # a touch warmer, never orange
    return np.clip(x, 0, 1) * 255

FACES = json.load(open(Q + 'track.json'))['faces']
def face_canvas(t, k):
    fb = FACES[min(k, NSRC - 1)]
    if not fb: return None
    x, y, w, h = fb; M = canvas_M(t, k)
    pts = np.array([[x, y, 1], [x + w, y, 1], [x, y + h, 1], [x + w, y + h, 1]]) @ M.T
    return pts[:, 0].min(), pts[:, 1].min(), pts[:, 0].max(), pts[:, 1].max()

def plate(t, k):
    f = grade(SRC[min(k, NSRC - 1)])
    M = canvas_M(t, k)[:2].astype(np.float32)
    c = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
    valid = cv2.warpAffine(np.ones(f.shape[:2], np.float32), M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    if valid.min() < 0.999:                                # beyond the real picture: a soft, blurred continuation
        sm = cv2.resize(cv2.GaussianBlur(cv2.resize(c, (W // 6, H // 6), interpolation=cv2.INTER_AREA), (0, 0), 3), (W, H), interpolation=cv2.INTER_LINEAR)
        m = cv2.GaussianBlur(valid, (0, 0), 6)[..., None]; m = np.clip((m - 0.5) * 2.2 + 0.5, 0, 1)
        c = c * m + sm * (1 - m)
    return c


# ---------------------------------------------------------------- words (onsets measured on her voice; [ ] = to confirm)
WT = {'احفظ': 0.62, 'المجاهدين': 1.06, 'نحن': 3.12, 'راقدين': 3.55, 'بين': 5.23, 'الأمان': 5.70, 'هم': 6.64, 'بالجبال': 6.92,
      'يحمونا': 8.42, 'بعون': 9.23, 'الله': 9.47, 'أنا1': 12.01, 'بنت1': 12.84, 'صبر1': 13.85, 'أنا2': 15.47, 'بنت2': 15.70,
      'صبر2': 16.04, 'الأبيّة': 17.22}
def metal(w, fk, size, top, mid, bot):
    a = rtl_line([(w, (255, 255, 255))], fk, size); al = a[..., 3]; h = al.shape[0]
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    col = np.where(y < 0.5, top + (mid - top) * (y / 0.5), mid + (bot - mid) * ((y - 0.5) / 0.5))
    return np.dstack([np.broadcast_to(col, al.shape + (3,)).copy(), al])
_I = {}
def img(w, fk, size, kind='navy'):
    key = (w, fk, size, kind)
    if key not in _I:
        if kind == 'gold':
            g = metal(w, fk, size, GOLD_T, GOLD_M, GOLD_B); al = g[..., 3]
            ed = cv2.dilate(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))          # a hairline navy edge for contrast on leaves
            rgb = g[..., :3] * al[..., None] + NAVY_T * (1 - al[..., None])
            _I[key] = np.dstack([rgb, np.maximum(al, ed * 0.85)])
        else: _I[key] = rtl_line([(w, NAVY_T if kind == 'navy' else kind)], fk, size)
    return _I[key]
_HL = {}
def halo(im, strength=0.80):
    key = (id(im), strength)
    if key not in _HL or _HL[key][0] is not im:
        P_ = 34; a = np.pad(im[..., 3].astype(np.float32), P_)
        g = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))), (0, 0), 14) * strength
        st = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))), (0, 0), 1.2) * 0.85
        _HL[key] = (im, np.dstack([np.ones(a.shape + (3,), np.float32) * IVORY, np.clip(np.maximum(g, st), 0, 1)]))
    return _HL[key][1]
def put(c, im, x, y, a=1.0, s=1.0, wipe=None, blur=0.0, hs=0.80, clip_y=None):
    if a <= 0.01: return c
    c = mg.put(c, halo(im, hs), x, y, s, a * 0.95, clip_y=clip_y)
    return mg.put(c, im, x, y, s, a, wipe=wipe, blur=blur, clip_y=clip_y)
def wl(im): return im.shape[1] - 32
def row(words, y, sp=24, cx=CX):
    ims = [img(*w[1:]) for w in words]; L = [wl(i) for i in ims]; tot = sum(L) + sp * (len(L) - 1); x = cx + tot / 2; out = []
    for w, im, l in zip(words, ims, L): out.append(dict(w=w[0], img=im, x=x - l / 2, y=y, st=WT.get(w[0], 0))); x -= l + sp
    return out, tot
def sheen(im, p, col=C('FFF7E2')):
    w = im.shape[1]; band = np.exp(-((np.arange(w, dtype=np.float32) - w * (1.2 - 1.4 * p)) / (w * 0.11)) ** 2)
    return np.dstack([np.ones(im.shape[:2] + (3,), np.float32) * col, im[..., 3] * band[None, :]])

R1, w1 = row([('احفظ', 'احفظ', 'hail', 104), ('المجاهدين', 'المجاهدين', 'hail', 104)], 420)
R2a, _ = row([('نحن', 'نحن', 'hail', 96), ('راقدين', 'راقدين', 'hail', 96)], 372)
R2b, _ = row([('بين', 'بين', 'hail', 96), ('الأمان', 'الأمان', 'thm_disp', 104, 'gold')], 492)
R3a, _ = row([('هم', 'هم', 'hail', 96), ('بالجبال', 'بالجبال', 'thm_disp', 104)], 372)
R3b, w3b = row([('يحمونا', 'يحمونا', 'hail', 96), ('بعون', 'بعون', 'thm_disp', 100, 'gold'), ('الله', 'الله', 'thm_disp', 100, 'gold')], 492)
R4, w4 = row([('أنا1', 'أنا', 'thm_disp', 104), ('بنت1', 'بنت', 'thm_disp', 104), ('صبر1', 'صبر', 'thm_disp', 140, 'gold')], 430, 28)
ABIYYA = img('الأبيّة', 'thm_disp', 168, 'gold')
CREDIT = rtl_line([('المصدر: ', NAVY_T), ('Amani Mohammed', NAVY_T)], 'plex', 30)
LOGO = logo_rgba(118)

# topographic contour lines (abstract, editorial: not a real view), drawn once, revealed along their length
def _contours():
    rng = np.random.default_rng(5); out = []
    th = np.linspace(0, 2 * np.pi, 361)
    base = sum(rng.normal(0, 1) * np.cos(k * th + rng.uniform(0, 6.3)) / k ** 1.4 for k in range(2, 7))
    for i, r in enumerate((70, 125, 185, 250, 320, 395)):
        rr = r * (1 + 0.10 * base + 0.03 * rng.normal(0, 1) * np.cos(3 * th + i))
        out.append(np.stack([rr * 1.45 * np.cos(th), rr * 0.62 * np.sin(th)], 1))
    return out
CONT = _contours()
CMASK = (np.clip((585 - np.arange(H, dtype=np.float32)) / 60, 0, 1) * np.clip((np.arange(H, dtype=np.float32) - 290) / 40, 0, 1))[:, None]   # only above her head
def contours(c, t):
    a = ease(seg(t, 6.6, 7.2)) * (1 - ease(seg(t, 10.3, 10.9)))
    if a <= 0.01: return c
    m = np.zeros((H, W), np.float32); ox = 760 + 34 * seg(t, 6.6, 10.9); oy = 440
    for i, pts in enumerate(CONT):
        p = ease(seg(t, 6.6 + 0.12 * i, 7.7 + 0.12 * i)); n = max(2, int(len(pts) * p))
        q = (pts[:n] + [ox, oy]) * 8
        cv2.polylines(m, [q.astype(np.int32)], False, 1.0 - 0.08 * i, 3, cv2.LINE_AA, shift=3)
    m = m * CMASK
    m = m[..., None] * a
    c = c + (IVORY - c) * cv2.GaussianBlur(m, (0, 0), 2.6)[..., None] * 0.6               # a soft light bed so the lines read on the leaves
    return c + (NAVY_T - c) * m * 0.6

# embroidery band: small diamonds in her dress's colours, drawn from the centre outwards
def emb_band(c, cx, y, half, p, a, unit=26):
    if a <= 0.01 or p <= 0: return c
    m_cols = [np.zeros((H, W), np.float32) for _ in EMB]
    n = int(half / unit)
    for j in range(-n, n + 1):
        if abs(j) > n * p: continue
        x = cx + j * unit; k = (j % 3)
        pts = np.array([[x, y - 9], [x + 9, y], [x, y + 9], [x - 9, y]], np.float32) * 4
        cv2.fillConvexPoly(m_cols[3], (pts * 1.25 - np.array([x, y]) * 4 * 0.25).astype(np.int32), 1.0, cv2.LINE_AA, shift=2)
        cv2.fillConvexPoly(m_cols[k], pts.astype(np.int32), 1.0, cv2.LINE_AA, shift=2)
    hw = half * p
    c = hair(c, cx - hw, y - 15, cx + hw, y - 15, GOLD_M, 0.9 * a, 2); c = hair(c, cx - hw, y + 15, cx + hw, y + 15, GOLD_M, 0.9 * a, 2)
    for col, m in zip([EMB[3]] + EMB[:3], [m_cols[3]] + m_cols[:3]): c = c + (col - c) * (m * a)[..., None]
    return c

def frame(k, cover=None):
    t = k / FPS
    c = plate(t, k)
    # soft calm light as her head rests on her hands
    cl = ease(seg(t, 3.5, 4.3)) * (1 - ease(seg(t, 5.3, 6.2)))
    if cl > 0.01: c = c + (C('FFF4E2') - c) * 0.07 * cl
    # ---- 1. the prayer: a fine gold line, the words rise from behind it, a light passes
    if t < 3.1:
        fo = 1 - ease(seg(t, 2.75, 3.05)); LY = 480
        hw = (w1 / 2 + 40) * ease(seg(t, 0.35, 0.95))
        if hw > 2: c = hair(c, CX - hw, LY, CX + hw, LY, GOLD_M, 0.95 * fo, 3)
        for it in R1:
            q = t - it['st'] + 0.08
            if q > 0:
                p = ease(q / 0.7); c = put(c, it['img'], it['x'], it['y'] + 62 * (1 - p), min(1, q / 0.35) * fo, clip_y=(0, LY - 2))
        ps = seg(t, 1.85, 2.6)
        if 0 < ps < 1:
            for it in R1: c = mg.put(c, sheen(it['img'], ps), it['x'], it['y'], 1.0, 0.65 * fo)
    # ---- 2. «نحن راقدين / بين الأمان»: the words settle down to rest, then stay still
    if 3.0 <= t < 6.8:
        fo = 1 - ease(seg(t, 6.42, 6.72)); sink = 10 * ease(seg(t, 6.42, 6.72))
        for it in R2a + R2b:
            q = t - it['st'] + 0.06
            if q > 0:
                p = ease(q / 0.95); c = put(c, it['img'], it['x'], it['y'] - 38 * (1 - p) + sink, min(1, q / 0.5) * fo, blur=1.6 * (1 - p))
        it = R2b[-1]; gl = ease(seg(t, 5.9, 6.3)) * fo
        if gl > 0.01: c = mg.put(c, sheen(it['img'], seg(t, 5.9, 6.5)), it['x'], it['y'], 1.0, 0.45 * gl)
    # ---- 3. «هم بالجبال / يحمونا بعون الله»: contour lines drift the way she points
    c = contours(c, t)
    if 6.5 <= t < 11.0:
        fo = 1 - ease(seg(t, 10.55, 10.95))
        for it in R3a:
            q = t - it['st'] + 0.06
            if q > 0: p = ease(q / 0.6); c = put(c, it['img'], it['x'] - 46 * (1 - p), it['y'], min(1, q / 0.35) * fo)
        for it in R3b:
            q = t - it['st'] + 0.06
            if q > 0: p = ease(q / 0.6); c = put(c, it['img'], it['x'], it['y'] + 16 * (1 - p), min(1, q / 0.45) * fo)
        ps = seg(t, 9.95, 10.6)
        if 0 < ps < 1:
            for it in R3b[1:]: c = mg.put(c, sheen(it['img'], ps), it['x'], it['y'], 1.0, 0.55 * fo)
    # ---- 4/5. «أنا بنت صبر»: the identity; it rises a little when she repeats it, then «الأبيّة» rises with her fist
    if 11.8 <= t:
        g = ease(seg(t, 15.0, 15.6))                                        # glide to make room for «الأبيّة»
        fo = 1 - ease(seg(t, TE + 0.5, TE + 1.0))
        tx = lambda x: CX + (x - CX) * (1 - 0.16 * g) + 150 * g; ty = lambda y: y - 62 * g; sc = 1 - 0.16 * g
        eb = ease(seg(t, 12.0, 12.9)) * (1 - ease(seg(t, 14.8, 15.3)))
        c = emb_band(c, CX, 562, w4 / 2 + 20, ease(seg(t, 12.0, 12.9)), eb)
        for it, k2 in zip(R4, ('أنا2', 'بنت2', 'صبر2')):
            q = t - it['st'] + 0.06
            if q <= 0: continue
            if it['w'] == 'صبر1': p = ease(q / 0.55); s0 = 1.14 - 0.14 * p; a0 = min(1, q / 0.3)
            else: p = ease(q / 0.5); s0 = 1.0; a0 = min(1, q / 0.35)
            pul = np.exp(-((t - WT[k2] - 0.12) / 0.16) ** 2) * 0.05                 # each word answers softly when she repeats it
            dy = 0 if it['w'] == 'صبر1' else 14 * (1 - p)
            c = put(c, it['img'], tx(it['x']), ty(it['y'] + dy), a0 * fo, (s0 + pul) * sc)
        # «الأبيّة»: the strongest word: depth, gold, rising with the fist
        q = t - WT['الأبيّة'] + 0.05
        if q > 0:
            p = ease(q / 0.62); AY = 512; AX = 690
            yy0 = AY + 58 * (1 - p); s1 = 0.9 + 0.1 * p; a1 = min(1, q / 0.3) * fo
            for d in range(7, 0, -1):                                           # a restrained extrusion (depth)
                dk = np.dstack([np.zeros(ABIYYA.shape[:2] + (3,), np.float32) + C('3A2A12'), ABIYYA[..., 3]])
                c = mg.put(c, dk, AX + d * 0.8, yy0 + d * 1.1, s1, a1 * 0.10 * p, clip_y=(0, AY + 90))
            c = put(c, ABIYYA, AX, yy0, a1, s1, hs=0.85, clip_y=(0, AY + 92 + 40 * p))
            ps = seg(t, 17.95, 18.55)
            if 0 < ps < 1: c = mg.put(c, sheen(ABIYYA, ps), AX, AY, 1.0, 0.6 * fo)
            c = emb_band(c, AX, 612, 230, ease(seg(t, 17.7, 18.3)), fo * 0.95, unit=24)
    # ---- credit, logo
    ca = ease(seg(t, 0.5, 1.2)) * (1 - ease(seg(t, TE, TE + 0.5)))
    if cover is not None: ca = 0.9
    if ca > 0.01: c = put(c, CREDIT, CX + 40, 300, ca * 0.9, hs=0.75)
    la = 1 - ease(seg(t, TE, TE + 0.6))
    if la > 0.01: c = mg.put(c, LOGO, 118, 348, 1.0, la)
    # ---- outro (B): the brand rings arrive over the open picture, then the ground turns navy (silent)
    if t >= TE:
        op = OPEN[int(np.clip((t - TE) * 30, 0, 149))].astype(np.float32)
        lum = op.mean(2, keepdims=True); key = np.clip((lum - 72) / 50, 0, 1)      # only the bright rings and sparks
        p1 = ease(seg(t, TE, TE + 0.6)); p2 = ease(seg(t, TE + 0.45, TE + 1.35))
        c = c * (1 - key * p1) + op * key * p1
        c = cv2.GaussianBlur(c, (0, 0), 0.1 + 5 * p2) * (1 - p2) + op * p2 if p2 < 1 else op
    return c

NOISE = [np.random.default_rng(i).standard_normal((H, W, 1)).astype(np.float32) * 1.2 for i in range(4)]
def final_frame(k): return np.clip(frame(k) + NOISE[k % 4], 0, 255).astype(np.uint8)

if __name__ == '__main__' and A[1] == 'still':
    os.makedirs(Q + 'st', exist_ok=True); tiles = []
    for ts in [float(x) for x in A[2:]]:
        im = final_frame(int(round(ts * FPS))); cv2.imwrite(Q + f'st/s_{ts:05.2f}.jpg', im)
        tiles.append(cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA))
    while len(tiles) % 6: tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(Q + 'st/sheet.jpg', np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]), [cv2.IMWRITE_JPEG_QUALITY, 88])

if __name__ == '__main__' and A[1] == 'debug':
    os.makedirs(Q + 'dbg', exist_ok=True); tiles = []
    for ts in [float(x) for x in A[2:]]:
        k = int(round(ts * FPS)); c = np.clip(plate(ts, k), 0, 255).astype(np.uint8); fb = face_canvas(ts, k)
        if fb: cv2.rectangle(c, (int(fb[0]), int(fb[1])), (int(fb[2]), int(fb[3])), (0, 0, 255), 4)
        for y in (285, 1635): cv2.line(c, (0, y), (W, y), (0, 255, 255), 3)
        cv2.putText(c, f'{ts:.1f}', (30, 120), cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 255, 255), 6)
        tiles.append(cv2.resize(np.clip(c, 0, 255).astype(np.uint8), (270, 480), interpolation=cv2.INTER_AREA))
    while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(Q + 'dbg/frames.jpg', np.vstack([np.hstack(tiles[i:i + 8]) for i in range(0, len(tiles), 8)]))

# ---------------------------------------------------------------- covers (her real frame; no names, no claims)
def cover_img(kind):
    global CY
    if kind == 'C':                                         # gesture-led: the raised fist, as the video ends
        return np.clip(frame(int(18.15 * FPS), cover=True) + NOISE[0], 0, 255).astype(np.uint8)
    k = int(12.6 * FPS); t = 12.6
    if kind in ('A', 'D'):
        cy0 = CY; CY = 1090.0; c = plate(t, k); CY = cy0
        if kind == 'D':
            for yb in (318, 1650):
                c = emb_band(c, CX, yb, 500, 1.0, 1.0, unit=28)
        r1, _ = row([('أنا1', 'أنا', 'thm_disp', 128), ('بنت1', 'بنت', 'thm_disp', 128), ('صبر1', 'صبر', 'thm_disp', 150, 'gold')], 430, 30)
        for it in r1: c = put(c, it['img'], it['x'], it['y'], 1.0, hs=0.85)
        AB = img('الأبيّة', 'thm_disp', 200, 'gold')
        for d in range(7, 0, -1):
            c = mg.put(c, np.dstack([np.zeros(AB.shape[:2] + (3,), np.float32) + C('3A2A12'), AB[..., 3]]), CX + d * 0.8, 612 + d * 1.1, 1.0, 0.10)
        c = put(c, AB, CX, 612, 1.0, hs=0.9)
        if kind == 'A': c = emb_band(c, CX, 742, 260, 1.0, 1.0, unit=26)
    else:                                                    # B typography-led: ivory page, the phrase, her real frame below
        c = np.ones((H, W, 3), np.float32) * C('F3EDDF') + np.random.default_rng(2).normal(0, 3, (H, W, 1)).astype(np.float32)
        r1, _ = row([('أنا1', 'أنا', 'thm_disp', 132), ('بنت1', 'بنت', 'thm_disp', 132), ('صبر1', 'صبر', 'thm_disp', 156, 'gold')], 470, 30)
        for it in r1: c = mg.put(c, it['img'], it['x'], it['y'], 1.0, 1.0)
        AB = img('الأبيّة', 'thm_disp', 214, 'gold')
        for d in range(7, 0, -1):
            c = mg.put(c, np.dstack([np.zeros(AB.shape[:2] + (3,), np.float32) + C('3A2A12'), AB[..., 3]]), CX + d * 0.8, 668 + d * 1.1, 1.0, 0.12)
        c = mg.put(c, AB, CX, 668, 1.0, 1.0)
        c = emb_band(c, CX, 815, 330, 1.0, 1.0, unit=28)
        fr = plate(t, k)[600:1500, 90:990]                   # her face, scarf and embroidered panel
        c[880:1780, 90:990] = fr
        for (x0, y0, x1, y1) in ((86, 876, 994, 876), (86, 1784, 994, 1784), (86, 876, 86, 1784), (994, 876, 994, 1784)):
            c = hair(c, x0, y0, x1, y1, GOLD_M, 1.0, 3)
    c = put(c, CREDIT, CX + 40, 300, 0.9, hs=0.75); c = mg.put(c, LOGO, 118, 348, 1.0, 1.0)
    return np.clip(c + NOISE[0], 0, 255).astype(np.uint8)

if __name__ == '__main__' and A[1] == 'covers':
    od = A[2]; os.makedirs(od, exist_ok=True); tiles = []
    for kd, nm in (('A', 'cover-A-portrait-selected'), ('B', 'cover-B-typography'), ('C', 'cover-C-raised-fist'), ('D', 'cover-D-heritage')):
        im = cover_img(kd); cv2.imwrite(f'{od}/{nm}.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 93]); tiles.append(cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA))
    cv2.imwrite(Q + 'covsheet.jpg', np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 88])

if __name__ == '__main__' and A[1] == 'final':
    out, cover, voice = A[2], A[3], A[4]
    cov = cv2.resize(cv2.imread(cover), (W, H)); NC = 6; total = (NC + NF) / FPS
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', voice,
                           '-filter_complex', f'[1:a]adelay=200|200,apad,atrim=0:{total:.4f}[a]', '-map', '0:v', '-map', '[a]',
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '9000k', '-bufsize', '18000k', '-pix_fmt', 'yuv420p',
                           '-profile:v', 'high', '-level', '4.1', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for j in range(NC): pr.stdin.write(cov.tobytes())
    for k in range(NF):
        pr.stdin.write(final_frame(k).tobytes())
        if k % 150 == 0: print(k, '/', NF, flush=True)
    pr.stdin.close(); pr.wait(); print('final done', NC + NF, 'frames', round(total, 3), 's')
