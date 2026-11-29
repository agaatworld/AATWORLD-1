import sys
sys.argv = ['q9.py', 'none']
exec(open('q9.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0])
HALF = [(0.4, 3.75, 300, 530), (4.0, 11.15, 340, 673), (11.1, TO + 0.4, 300, 688)]
worst = 1e9; bad = []
for kk in range(int(TO * FPS)):
    t = kk / FPS; ax, ay, cy, s = camera(t); ks = min(int(round(t * FPS)), SRC_N - 1)
    if t >= CUT and ks < 117: ks = 117
    for (x, y, w, h) in FACES[ks]:
        if h < 40: continue
        fx0 = CX + (x - ax) * s; fx1 = CX + (x + w - ax) * s; fy0 = cy + (y - 0.25 * h - ay) * s
        for a0, a1, hw, yb in HALF:
            if a0 <= t < a1 and fx1 > CX - hw and fx0 < CX + hw:
                gap = fy0 - yb; worst = min(worst, gap)
                if gap < 15: bad.append((round(t, 2), int(fx0), int(fx1), int(fy0), yb))
print('closest face-to-text gap (overlapping columns):', round(worst, 1), 'px; frames under 15 px:', len(bad), bad[:8])
