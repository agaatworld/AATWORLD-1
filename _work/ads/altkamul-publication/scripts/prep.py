"""Prepare product cut-outs for the Altkamul publication (originals are never modified).
Small client photos are enlarged 2x (Lanczos + light unsharp) for smooth print interpolation only - no detail is generated."""
import os, sys
from PIL import Image, ImageFilter
A = '../rent-robots/ASSET_RESEARCH'; P = A + '/SELECTED_FINAL_IMAGES/parts/'; C = A + '/EXTRACTED_ASSETS/client_zip/'
RR = '../rent-robots/design/img/'; OUT = 'design/img/'
def bbox(im, thr=12):
    im = im.convert('RGBA'); return im.crop(im.getchannel('A').point(lambda v: 255 if v > thr else 0).getbbox())
def up2(im):
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    rgb = im.convert('RGB').filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=2)); rgb.putalpha(im.getchannel('A')); return rgb
def save(n, im): im.save(OUT + n + '.png'); print(n, im.size)
save('lucki_pro', bbox(Image.open(RR + 'lucki_pro.png')))
save('vacuum_40', bbox(Image.open(RR + 'vacuum_40.png')))
save('scrubber_75', bbox(Image.open(RR + 'scrubber_75.png')))
save('phantas', bbox(Image.open(RR + 'phantas.png')))
save('kettybot_white', up2(bbox(Image.open(P + 'Ketty Bot__part1.png'))))
save('kettybot_yellow', up2(bbox(Image.open(P + 'Ketty Bot__part2.png'))))
mini = Image.open(C + 'Mini.webp').convert('RGBA')
save('mini_side', up2(bbox(mini.crop((0, 0, 390, 600)))))
save('mini_front', up2(bbox(mini.crop((390, 0, 816, 600)))))
for i in (1, 2, 3): save(f'pepper_{i}', up2(bbox(Image.open(P + f'بيبر Pepper__part{i}.png'))))
save('toled_a', up2(bbox(Image.open(P + 'T-OLED Navigator Transparent OLED__part1.png'))))
save('toled_b', up2(bbox(Image.open(P + 'T-OLED Navigator Transparent OLED__part2.png'))))
save('scrubber_50_front', up2(bbox(Image.open(P + 'Scrubber 50__part1.png'))))
save('scrubber_50_side', up2(bbox(Image.open(P + 'Scrubber 50__part2.png'))))
save('ai_sketch_bot', up2(Image.open(RR + 'ai_sketch_bot.png').convert('RGBA')))
# logo: crop to content (white background kept; placed with multiply blending)
lg = Image.open(C + 'العلامة التجارية.jpg').convert('RGB')
g = lg.convert('L').point(lambda v: 255 if v < 235 else 0); bb = g.getbbox(); pad = 20
lg.crop((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad)).save(OUT + 'altkamul_logo.png'); print('logo', bb)
