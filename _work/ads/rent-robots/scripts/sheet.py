"""Labelled contact sheet: sheet.py OUT.png TITLE cols cellW cellH file1 [file2 ...]"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
out, title, cols, W, H = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
files = sys.argv[6:]
F = '/home/user/AATWORLD-1/_work/ads/rent-robots/fonts/IBMPlexSansArabic-500.ttf'
f1, f2 = ImageFont.truetype(F, 15), ImageFont.truetype(F, 26)
rows = (len(files) + cols - 1) // cols
sheet = Image.new('RGB', (W * cols, H * rows + 50), '#cfd2d4'); d = ImageDraw.Draw(sheet)
d.text((12, 10), title, font=f2, fill='#111')
for i, f in enumerate(files):
    x, y = (i % cols) * W, (i // cols) * H + 50
    try:
        im = Image.open(f); sz = im.size; im = im.convert('RGBA'); im.thumbnail((W - 16, H - 58))
        chk = Image.new('RGBA', im.size, (255, 255, 255, 255))
        dd = ImageDraw.Draw(chk)
        for yy in range(0, im.size[1], 12):
            for xx in range(0, im.size[0], 12):
                if (xx // 12 + yy // 12) % 2: dd.rectangle([xx, yy, xx + 11, yy + 11], fill=(232, 232, 232, 255))
        chk.alpha_composite(im); sheet.paste(chk.convert('RGB'), (x + 8, y + 8))
        lab = f'{i+1}. {os.path.basename(f)[:46]}'; d.text((x + 8, y + H - 48), lab, font=f1, fill='#111')
        d.text((x + 8, y + H - 28), f'{sz[0]}x{sz[1]}px', font=f1, fill='#a00' if max(sz) < 1000 else '#060')
    except Exception as e:
        d.text((x + 8, y + 8), f'ERR {os.path.basename(f)} {e}', font=f1, fill='red')
sheet.save(out, optimize=True); print(out, sheet.size)
