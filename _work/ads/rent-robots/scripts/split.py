"""Split multi-view product images into single-robot cut-outs by empty column gaps. Prints parts."""
import sys, os
from PIL import Image, ImageChops
src, outdir = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA'); w, h = im.size
a = im.getchannel('A')
if a.getextrema()[0] > 250:   # opaque: build mask from non-white
    g = ImageChops.invert(im.convert('L')); a = g.point(lambda v: 255 if v > 18 else 0)
else:
    a = a.point(lambda v: 255 if v > 20 else 0)
cols = [any(a.crop((x, 0, x + 1, h)).getextrema()[1] > 0 for _ in [0]) for x in range(w)]
parts, start = [], None
for x, c in enumerate(cols + [False]):
    if c and start is None: start = x
    if not c and start is not None:
        if x - start > w * 0.06: parts.append((start, x))
        start = None
# merge parts separated by tiny gaps
m = []
for p in parts:
    if m and p[0] - m[-1][1] < w * 0.015: m[-1] = (m[-1][0], p[1])
    else: m.append(p)
base = os.path.splitext(os.path.basename(src))[0]
for i, (x0, x1) in enumerate(m):
    c = im.crop((x0, 0, x1, h)); bb = a.crop((x0, 0, x1, h)).getbbox()
    c = c.crop(bb); fn = os.path.join(outdir, f'{base}__part{i+1}.png'); c.save(fn)
    print(fn, c.size)
