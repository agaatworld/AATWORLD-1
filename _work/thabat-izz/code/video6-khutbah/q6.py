# VIDEO 6 «وربّي لن نستسلم، وربّي لن ننكسر» — style S4 «الخطاب», vertical 1080x1920 30 fps (owner's brief, 29 Nov).
# The landscape take (1280x768) is reframed: a 675-px window around the preacher, x1.6, placed with its top at y 460; above and
# below, the same picture continues as a soft, darkened reflection of the carved lattice. «Recordify» falls outside the window.
# All typography lives in the arch space above his head and never comes down to his head or raised hand (measured per frame).
# Rhetorical order: accusation (Hail Elastic) → three verbs, three motions (Thmanyah) → THE OATH in antique bronze (the peak,
# with a virtual push-in on his raised finger) → «هي حياةُ عزّة» (a breath) → «إمّا رؤوسٌ شامخة» rising → «وإمّا شهادةٌ …»
# through an eight-point-star iris (from the minbar lattice). Ends with the brand intro as a silent outro entering while open.
import sys, os, json
sys.path.insert(0, '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/brand')
_a = list(sys.argv); sys.argv = [_a[0], 'B']
from km import *
sys.argv = _a; A = _a
import mg, subprocess
S = '/tmp/claude-0/-home-user/8669a2c6-823d-5c8d-abc7-7cd4bd87201e/scratchpad/'
Q = os.path.dirname(os.path.abspath(__file__)) + '/'
W, H, FPS = 1080, 1920, 30; CX = 540
SRC_N = 548; T_END = 18.26                                 # source frames / last source time
TO = 18.05                                                 # outro starts after the last word has held (source ends 18.26)
NF = int((TO + 5.0 + 0.3) * FPS)
mg.FONTS['hail'] = S + 'fonts_user/HailElastic-Light.ttf'
mg.FONTS['thm_disp'] = '/home/user/final/handoff/private/fonts/thmanyahserifdisplay-Black.ttf'
IVORY = C('F4EEDF'); INK2 = C('080D18')
BR_T, BR_M, BR_B = C('EED9A8'), C('A97E3C'), C('D9B46E')   # antique bronze (not yellow)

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
SRC = _Src(S + 'v69/h6.mp4')
OPEN = _Src('/home/user/final/Kalima_Muqawama_Brand_Kit/Deliverables/Logo_Animation/KM_Intro_Logo_Opener_5s.mp4')

SC, X0, OY = 1.6, 320.0, 610.0                             # source x 320-995 → canvas 0-1080; picture rows 12-752 (black borders cut) → canvas 610-1795
RT, RB = 16, 749                                           # the source's real picture rows (black border rows cut, with a margin)
FCX, FCY = (657 - X0) * SC, OY + (378 - RT) * SC          # his usual face centre on the canvas (539, 1196)
def zoom(t):
    return (1 + 0.035 * eio(seg(t, 7.35, 9.7)) - 0.035 * eio(seg(t, 11.0, 12.7))   # push-in on the oath, then back
            + 0.02 * eio(seg(t, 12.9, 17.8)))                                       # a slow lean into the final choice

def grade(f):
    x = f.astype(np.float32) / 255
    L = (0.114 * x[..., 0] + 0.587 * x[..., 1] + 0.299 * x[..., 2])[..., None]
    x = x + (1 - x) * 0.06 * (1 - L) ** 2                  # open the wood shadows a touch
    x = np.clip((x - 0.5) * 1.04 + 0.5, 0, 1)
    x = np.where(x > 0.88, 0.88 + (x - 0.88) * 0.6, x)    # keep the cream arch border soft
    return x * 255

def plate(t):
    k = min(int(t * FPS), SRC_N - 1); f = grade(SRC[k][RT:RB])
    z = zoom(t); s = SC * z
    M = np.float32([[s, 0, FCX - s * 657.0], [0, s, FCY - s * (378.0 - RT)]])
    main = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    ins = cv2.warpAffine(np.ones(f.shape[:2], np.uint8), M, (W, H), flags=cv2.INTER_NEAREST, borderValue=0)
    dist = cv2.distanceTransform((1 - ins).astype(np.uint8), cv2.DIST_L2, 3)
    sm = cv2.resize(cv2.GaussianBlur(cv2.resize(main, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 4), (W, H), interpolation=cv2.INTER_LINEAR)
    o = np.clip(dist / 60, 0, 1)[..., None]; dk = np.clip(dist / 420, 0, 1)[..., None]
    c = main * (1 - o) + sm * o
    c = c * (1 - 0.55 * dk) + C('0B1428') * 0.40 * dk
    top = M[1, 2] + s * 0.0                                                            # the picture's own top edge on the canvas
    yv = np.arange(H, dtype=np.float32)[:, None, None]
    fall = np.clip((top + 170 - yv) / 300.0, 0, 1) * 0.42                              # a soft architectural shade where the words sit
    return c * (1 - fall) + C('0B1428') * fall * 0.5

# ---------------------------------------------------------------- type
def bronze(w, fk, size):
    a = rtl_line([(w, (255, 255, 255))], fk, size); al = a[..., 3]; h = al.shape[0]
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    col = np.where(y < 0.5, BR_T + (BR_M - BR_T) * (y / 0.5), BR_M + (BR_B - BR_M) * ((y - 0.5) / 0.5))
    return np.dstack([np.broadcast_to(col, al.shape + (3,)).copy(), al])
_I = {}
def img(w, fk, size, kind='ivory'):
    key = (w, fk, size, kind)
    if key not in _I: _I[key] = bronze(w, fk, size) if kind == 'bronze' else rtl_line([(w, IVORY if kind == 'ivory' else kind)], fk, size)
    return _I[key]
_H = {}
def halo(im, strength=0.72):
    key = (id(im), strength)
    if key not in _H or _H[key][0] is not im:
        P = 30; a = np.pad(im[..., 3].astype(np.float32), P)
        g = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))), (0, 0), 13) * strength
        st = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (0, 0), 1.0) * 0.75
        _H[key] = (im, np.dstack([np.ones(a.shape + (3,), np.float32) * INK2, np.clip(np.maximum(g, st), 0, 1)]))
    return _H[key][1]
def row(words, y, sp=26):
    """words: list of (text, font, size, kind, start). Returns items centred on x=540."""
    ims = [img(w, fk, sz, kd) for w, fk, sz, kd, _ in words]; wl = [im.shape[1] - 32 for im in ims]
    tot = sum(wl) + sp * (len(wl) - 1); x = CX + tot / 2; out = []
    for (w, fk, sz, kd, st), im, l in zip(words, ims, wl): out.append(dict(img=im, x=x - l / 2, y=y, st=st, w=w)); x -= l + sp
    return out, tot

ACC1, _ = row([('تريد', 'hail', 58, 'ivory', 0.00), ('ميليشيا', 'hail', 58, 'ivory', 0.48), ('الإرهاب', 'hail', 58, 'ivory', 0.88), ('الظالمة', 'hail', 58, 'ivory', 1.64)], 480)
ACC2, _ = row([('الباغية', 'hail', 58, 'ivory', 2.22), ('المعتدية', 'hail', 58, 'ivory', 2.90)], 560)
V1, wv1 = row([('أن', 'thm_disp', 86, 'ivory', 3.62), ('تقتلنا', 'thm_disp', 86, 'ivory', 3.98)], 525)
V2, wv2 = row([('أن', 'thm_disp', 86, 'ivory', 4.92), ('تكسرنا', 'thm_disp', 86, 'ivory', 5.46)], 630)
V3, wv3 = row([('أن', 'thm_disp', 86, 'ivory', 6.30), ('تستذلّنا', 'thm_disp', 86, 'ivory', 6.44)], 735)
OA, woa = row([('وَرَبِّي', 'thm_disp', 100, 'bronze', 7.42), ('لَنْ', 'thm_disp', 100, 'bronze', 8.22), ('نَسْتَسْلِم', 'thm_disp', 100, 'bronze', 8.44)], 430)
OB, wob = row([('وَرَبِّي', 'thm_disp', 100, 'bronze', 9.18), ('لَنْ', 'thm_disp', 100, 'bronze', 9.98), ('نَنْكَسِر', 'thm_disp', 100, 'bronze', 10.24)], 565)
DEF, wdf = row([('هي', 'hail', 70, 'ivory', 10.96), ('حياةُ', 'thm_disp', 104, 'ivory', 11.72), ('عزّة', 'thm_disp', 104, 'bronze', 12.18)], 540)
R1, wr1 = row([('إمّا', 'thm_disp', 88, 'ivory', 12.88), ('رؤوسٌ', 'thm_disp', 88, 'ivory', 13.72), ('شامخة', 'thm_disp', 88, 'bronze', 14.20)], 450)
R2a, _ = row([('وإمّا', 'thm_disp', 80, 'ivory', 14.96), ('شهادةٌ', 'thm_disp', 80, 'bronze', 15.82)], 572)
R2b, wr2 = row([('نذهب', 'thm_disp', 80, 'ivory', 16.40), ('بها', 'thm_disp', 80, 'ivory', 16.82), ('إلى', 'thm_disp', 80, 'ivory', 16.98), ('الجنّة', 'thm_disp', 80, 'bronze', 17.16)], 668)
CREDIT = rtl_line([('المصدر: صفحة مجيب الضيف / خطبة مسجد دار القرآن', C('D9CBB0'))], 'plex', 28)
LOGO = logo_rgba(118)

def put(c, it, a, dx=0, dy=0, s=1.0, wipe=None, blur=0.0, hs=0.72):
    if a <= 0.01: return c
    c = mg.put(c, halo(it['img'], hs), it['x'] + dx, it['y'] + dy, s, a)
    return mg.put(c, it['img'], it['x'] + dx, it['y'] + dy, s, a, wipe=wipe, blur=blur)

def slit(im, p):
    """a narrow horizontal slit of light that opens vertically"""
    h = im.shape[0]; half = max(1.0, h / 2 * ease(p)); y = np.arange(h, dtype=np.float32)
    m = np.clip((half - np.abs(y - h / 2)) / 3.0, 0, 1)[:, None]
    out = im.copy(); out[..., 3] = im[..., 3] * m; return out
def split(im, p):
    """the phrase arrives in two halves that slide together (a break)"""
    h, w = im.shape[:2]; d = 40 * (1 - ease(p)); top = im.copy(); bot = im.copy()
    top[h // 2:, :, 3] = 0; bot[:h // 2, :, 3] = 0
    M1 = np.float32([[1, 0, d], [0, 1, 0]]); M2 = np.float32([[1, 0, -d], [0, 1, 0]])
    return cv2.warpAffine(top, M1, (w, h)) + cv2.warpAffine(bot, M2, (w, h))
def upmask(im, p):
    h = im.shape[0]; edge = h * (1 - ease(p)); y = np.arange(h, dtype=np.float32)
    out = im.copy(); out[..., 3] = im[..., 3] * np.clip((y - edge) / 10.0 + 0.5, 0, 1)[:, None]; return out
def star_iris(im, p):
    """an eight-point star (two squares, as in the minbar lattice) opening from the centre"""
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

def frame(k, cover=False):
    t = k / FPS
    c = plate(t)
    # ---- 1. the accusation (restrained, word by word); it rises and steps back when the three verbs begin
    if t < 7.45:
        lift = ease(seg(t, 3.45, 3.85)); fo = 1 - ease(seg(t, 7.2, 7.42))
        for it in ACC1 + ACC2:
            q = t - it['st']
            if q < -0.04: continue
            a = min(1, (q + 0.04) / 0.18) * fo * (1 - 0.35 * lift); dy = 8 * (1 - ease(q / 0.22)) - 120 * lift
            c = mg.put(c, halo(it['img']), it['x'], it['y'] + dy, 1 - 0.12 * lift, a); c = mg.put(c, it['img'], it['x'], it['y'] + dy, 1 - 0.12 * lift, a)
        # ---- 2. three verbs, three related motions
        for it in V1:                                                     # a narrow slit of light opens
            q = t - it['st']
            if q >= -0.02: c = put(c, dict(it, img=slit(it['img'], q / 0.32)) if q < 0.32 else it, fo)
        if t >= V1[0]['st'] and t < V1[0]['st'] + 0.35:
            p = seg(t, V1[0]['st'], V1[0]['st'] + 0.32); c = hair(c, CX - wv1 / 2 * (1 - p * 0.2), 525, CX + wv1 / 2 * (1 - p * 0.2), 525, BR_T, 0.9 * (1 - p), 2)
        jolt = 5 * np.exp(-max(0, t - V2[0]['st']) / 0.08) if t >= V2[0]['st'] else 0
        for it in V2:                                                     # it arrives in two halves that lock together
            q = t - it['st']
            if q >= -0.02: c = put(c, dict(it, img=split(it['img'], q / 0.30)) if q < 0.30 else it, fo, dx=jolt * 0)
        for it in V3:                                                     # a heavier, substantial arrival
            q = t - it['st']
            if q >= -0.02:
                p = ease(q / 0.28); c = put(c, it, min(1, (q + 0.02) / 0.1) * fo, dy=-34 * (1 - p), s=1 + 0.12 * (1 - p), hs=0.85)
    # ---- 3. THE OATH
    if 7.3 <= t < 11.1:
        fo = 1 - ease(seg(t, 10.85, 11.05))
        for it in OA:                                                     # confident, controlled reveal
            q = t - it['st']
            if q >= -0.02: c = put(c, it, fo, dy=12 * (1 - ease(q / 0.5)), wipe=ease(q / 0.5))
        for it in OB:                                                     # stronger arrival with depth, then it settles
            q = t - it['st']
            if q < -0.02: continue
            p = ease(q / 0.26); a = min(1, (q + 0.02) / 0.08) * fo
            c = mg.put(c, np.dstack([np.zeros(it['img'].shape[:2] + (3,), np.float32), it['img'][..., 3] * 0.55]), it['x'] + 4 + 10 * (1 - p), it['y'] + 8 + 12 * (1 - p), 1 + 0.25 * (1 - p), a)
            c = put(c, it, a, s=1 + 0.25 * (1 - p), blur=2.5 * (1 - p), hs=0.85)
        # a fine bronze rule with a lattice star above the oath, and light passing through the letters once both are said
        p = ease(seg(t, 7.42, 8.2)) * fo; hw = woa / 2 * p
        if hw > 3:
            c = hair(c, CX - hw, 355, CX - 16, 355, BR_M, 0.9 * fo, 2); c = hair(c, CX + 16, 355, CX + hw, 355, BR_M, 0.9 * fo, 2); c = star(c, CX, 355, 8 * p, BR_T, 0.95 * fo)
        ps = seg(t, 10.35, 10.85)
        if 0 < ps < 1 and not cover:
            for it in OA + OB: c = mg.put(c, sheen(it['img'], ps), it['x'], it['y'], 1.0, 0.55 * fo)
    # ---- 4. «هي حياةُ عزّة»: a breath
    if 10.9 <= t < 12.95:
        fo = 1 - ease(seg(t, 12.7, 12.92))
        for it in DEF:
            q = t - it['st']
            if q >= -0.04: p = ease(q / 0.6); c = put(c, it, min(1, (q + 0.04) / 0.45) * fo, dy=18 * (1 - p))
    # ---- 5. «إمّا رؤوسٌ شامخة»: rising
    if t >= 12.85:
        fo = 1 - ease(seg(t, TO, TO + 0.45)); dim = 1 - 0.3 * ease(seg(t, 14.9, 15.4))
        for it in R1:
            q = t - it['st']
            if q >= -0.02: p = ease(q / 0.45); c = put(c, dict(it, img=upmask(it['img'], q / 0.45)) if q < 0.45 else it, fo * dim, dy=30 * (1 - p))
        # ---- 6. «وإمّا شهادةٌ نذهب بها إلى الجنّة»: calmer, through the lattice star, a soft warm light behind
        lt = ease(seg(t, 14.96, 16.2)) * fo
        if lt > 0.01:
            yy_ = np.arange(H, dtype=np.float32)[:, None]; xx_ = np.arange(W, dtype=np.float32)[None, :]
            g = np.exp(-(((xx_ - CX) / 420) ** 2 + ((yy_ - 620) / 170) ** 2))[..., None]
            c = c + (C('FFE9C4') - c) * g * 0.10 * lt
        for it in R2a + R2b:
            q = t - it['st']
            if q >= -0.02: c = put(c, dict(it, img=star_iris(it['img'], q / 0.6)) if q < 0.6 else it, fo)
    # ---- credit, logo
    ca = ease(seg(t, 0.6, 1.4)) * (1 - ease(seg(t, TO - 0.2, TO + 0.3)))
    if ca > 0.01: c = mg.put(c, halo(CREDIT, 0.5), CX, 298, 1.0, ca * 0.9); c = mg.put(c, CREDIT, CX, 298, 1.0, ca * 0.9)   # top line, clear of his hands
    la = 1 - ease(seg(t, TO, TO + 0.6))
    if la > 0.01: c = mg.put(c, LOGO, 118, 348, 1.0, la)
    # ---- outro: the brand intro enters while the picture is still open (silent)
    if t >= TO:
        p = ease(seg(t, TO, TO + 1.2)); op = OPEN[int(np.clip((t - TO) * 30, 0, 149))].astype(np.float32)
        c = cv2.GaussianBlur(c, (0, 0), 0.1 + 6 * p) * (1 - p) + op * p if p < 1 else op
    g = np.random.default_rng(k).standard_normal((H, W, 1)).astype(np.float32) * 1.5
    return np.clip(c + g, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    if A[1] == 'still':
        os.makedirs(Q + 'st', exist_ok=True)
        for ts in A[2:]: cv2.imwrite(Q + f'st/s_{float(ts):05.2f}.jpg', frame(int(round(float(ts) * FPS))))
    elif A[1] == 'cover':
        cv2.imwrite(A[3], frame(int(float(A[2]) * FPS), cover=True), [cv2.IMWRITE_JPEG_QUALITY, 94])
    elif A[1] == 'render':
        part, n = int(A[2]), int(A[3]); a = part * NF // n; b = (part + 1) * NF // n
        os.makedirs(Q + 'parts', exist_ok=True)
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', Q + f'parts/p{part}.mp4'], stdin=subprocess.PIPE)
        for k in range(a, b): pr.stdin.write(frame(k).tobytes())
        pr.stdin.close(); pr.wait(); print('done', part)
    elif A[1] == 'final':
        out, cover, voice = A[2], A[3], A[4]
        cov = cv2.resize(cv2.imread(cover), (W, H)); NC = 6                      # cover = first 0.2 s
        total = (NC + NF) / FPS
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', voice,
                               '-filter_complex', f'[1:a]adelay=200|200,apad,atrim=0:{total:.4f}[a]', '-map', '0:v', '-map', '[a]',
                               '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-maxrate', '8000k', '-bufsize', '16000k', '-pix_fmt', 'yuv420p',
                               '-profile:v', 'high', '-level', '4.1', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for j in range(NC): pr.stdin.write(cov.tobytes())
        for k in range(NF): pr.stdin.write(frame(k).tobytes())
        pr.stdin.close(); pr.wait(); print('final done', NC + NF, 'frames', round(total, 3), 's')
    elif A[1] == 'check':
        occ = json.load(open(Q + 'occ.json')); bad = 0; worst = 1e9
        blocks = [(0, 3.45, 600), (3.6, 7.42, 790), (7.42, 11.0, 625), (10.96, 12.9, 600), (12.88, 14.96, 505), (14.96, TO, 715)]
        for r in occ:
            t = r['k'] / FPS; z = zoom(t); top = FCY - (FCY - (OY + (r['top'] - RT) * SC)) * z
            for a0, a1, ybot in blocks:
                if a0 <= t < a1:
                    gap = top - ybot; worst = min(worst, gap); bad += gap < 15
        print('frames where text bottom comes within 15 px of his head/hand:', bad, ' closest gap', round(worst, 1))
