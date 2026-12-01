"""Spread previews in the client's order: odd page on the RIGHT, following even page on the LEFT: (1|2) (3|4) ..."""
import sys, glob
from PIL import Image
fs = sorted(glob.glob(sys.argv[1] + '-*.png')); ims = [Image.open(f).convert('RGB') for f in fs]; w, h = ims[0].size
gap = int(w * 0.02)
for i in range(0, len(ims), 2):
    R = ims[i]; L = ims[i + 1] if i + 1 < len(ims) else None
    S = Image.new('RGB', (2 * w + gap, h), '#8d9196'); S.paste(R, (w + gap, 0))
    if L: S.paste(L, (0, 0))
    S.save(f'{sys.argv[2]}_{i + 1:02d}-{i + 2:02d}.png')
print(len(ims), 'pages ->', (len(ims) + 1) // 2, 'spreads')
