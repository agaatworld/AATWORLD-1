"""rembg (IS-Net) cut-outs of the client's small photos, then 2x Lanczos enlargement for smooth print (no generated detail)."""
import sys
from rembg import remove, new_session
from PIL import Image, ImageFilter
s = new_session('isnet-general-use')
P = '../rent-robots/ASSET_RESEARCH/SELECTED_FINAL_IMAGES/parts/'; C = '../rent-robots/ASSET_RESEARCH/EXTRACTED_ASSETS/client_zip/'
mini = Image.open(C + 'Mini.webp').convert('RGB')
jobs = {'kettybot_white': Image.open(P + 'Ketty Bot__part1.png'), 'kettybot_yellow': Image.open(P + 'Ketty Bot__part2.png'),
        'mini_side': mini.crop((0, 0, 390, 600)), 'mini_front': mini.crop((390, 0, 816, 600)),
        'pepper_1': Image.open(P + 'بيبر Pepper__part1.png'), 'pepper_2': Image.open(P + 'بيبر Pepper__part2.png'), 'pepper_3': Image.open(P + 'بيبر Pepper__part3.png'),
        'scrubber_50_front': Image.open(P + 'Scrubber 50__part1.png'), 'scrubber_50_side': Image.open(P + 'Scrubber 50__part2.png'),
        'toled_a': Image.open(P + 'T-OLED Navigator Transparent OLED__part1.png'), 'toled_b': Image.open(P + 'T-OLED Navigator Transparent OLED__part2.png')}
for name, im in jobs.items():
    src = im.convert('RGBA'); bg = Image.new('RGBA', src.size, (255, 255, 255, 255)); bg.alpha_composite(src)
    pad = Image.new('RGB', (bg.width + 40, bg.height + 40), 'white'); pad.paste(bg.convert('RGB'), (20, 20))
    out = remove(pad, session=s, post_process_mask=True)
    out = out.crop(out.getchannel('A').point(lambda v: 255 if v > 16 else 0).getbbox())
    big = out.resize((out.width * 2, out.height * 2), Image.LANCZOS)
    rgb = big.convert('RGB').filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=2)); rgb.putalpha(big.getchannel('A'))
    rgb.save(f'design/img/{name}.png'); print(name, out.size, '->', rgb.size)
# logo: transparent version by un-multiplying the white paper (colours unchanged, no redrawing)
lg = Image.open('design/img/altkamul_logo.png').convert('RGB'); px = lg.load(); w, h = lg.size
o = Image.new('RGBA', (w, h)); po = o.load()
for y in range(h):
    for x in range(w):
        r, g, b = px[x, y]; a = 255 - min(r, g, b)
        if a < 6: po[x, y] = (0, 0, 0, 0); continue
        f = 255 / a; po[x, y] = (min(255, round(255 - (255 - r) * f)), min(255, round(255 - (255 - g) * f)), min(255, round(255 - (255 - b) * f)), a)
o.save('design/img/altkamul_logo_t.png'); print('logo transparent', o.size)
