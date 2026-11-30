"""Prepare final product cut-outs (non-destructive: originals untouched). Output: design/img/*.png"""
from PIL import Image, ImageDraw, ImageFilter
import os
R='ASSET_RESEARCH'; C=R+'/EXTRACTED_ASSETS/client_zip/'; P=R+'/SELECTED_FINAL_IMAGES/parts/'; OP=R+'/SELECTED_FINAL_IMAGES/official_parts/'
OUT='design/img'; os.makedirs(OUT,exist_ok=True)
def bbox_crop(im, pad=6):
    im=im.convert('RGBA'); bb=im.getchannel('A').point(lambda v:255 if v>12 else 0).getbbox()
    im=im.crop(bb); c=Image.new('RGBA',(im.width+2*pad,im.height+2*pad),(0,0,0,0)); c.paste(im,(pad,pad)); return c
def white_to_alpha(im, thr=244):
    im=im.convert('RGBA'); px=im.load(); w,h=im.size
    # flood from borders: only near-white pixels connected to the edge become transparent
    from collections import deque
    seen=bytearray(w*h); q=deque()
    for x in range(w): q.append((x,0)); q.append((x,h-1))
    for y in range(h): q.append((0,y)); q.append((w-1,y))
    while q:
        x,y=q.popleft(); i=y*w+x
        if seen[i]: continue
        seen[i]=1; r,g,b,a=px[x,y]
        if min(r,g,b)>=thr:
            px[x,y]=(r,g,b,0)
            for nx,ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if 0<=nx<w and 0<=ny<h and not seen[ny*w+nx]: q.append((nx,ny))
    a=im.getchannel('A').filter(ImageFilter.GaussianBlur(0.7)); im.putalpha(a); return im
def save(name, im): im.save(f'{OUT}/{name}.png'); print(name, im.size)
# Lucki Pro (official OrionStar 2560x1600; crop the large robot only)
lp=Image.open(OP+'ous_luckipro__ow001_20230525_ef82b8ee8941685020219b5ddaef80a6.png__cf186681__part2.png')
save('lucki_pro', bbox_crop(lp.crop((500,0,lp.width,lp.height))))
save('lucki', bbox_crop(Image.open(OP+'ous_lucki__ow001_20220728_5ec6b0609265974f372a0e78e65f734d.png__493ed48e__part1.png')))
save('phantas', bbox_crop(Image.open(OP+'gs_phantas__phantas-v1.3-card.png__0cb1ec12__part1.png')))
save('scrubber_75', bbox_crop(Image.open(OP+'gs_s75__SC75-V4.2-card-1.png__e390a608__part1.png')))
save('vacuum_40', bbox_crop(Image.open(OP+'gs_v40__40-v1.6-card-1.png__455c327b__part1.png')))
save('kettybot', bbox_crop(Image.open(P+'Ketty Bot__part1.png')))
save('pepper', bbox_crop(Image.open(P+'بيبر Pepper__part2.png')))
save('go2', bbox_crop(Image.open(P+'روبوت Go2__part2.png')))
save('scrubber_50', bbox_crop(Image.open(P+'Scrubber 50__part1.png')))
save('sweeper_111', bbox_crop(Image.open(P+'Sweeper 111__part2.png')))
save('t_oled_navigator', bbox_crop(Image.open(P+'T-OLED Navigator Transparent OLED__part2.png')))
mini=Image.open(C+'Mini.webp').convert('RGBA'); save('mini', bbox_crop(mini.crop((390,0,816,600))))
g1=Image.open(C+'الروبوت البشري (Humanoid Agent) من طراز G1.webp').convert('RGBA')
save('g1_client', bbox_crop(white_to_alpha(g1.crop((600,0,816,600))) if g1.getchannel('A').getextrema()[0]>250 else g1.crop((600,0,816,600))))
# AI Sketch Bot: remove the drawn portrait (a woman's face) from the paper - lines inside paper polygon -> paper white
sk=Image.open(C+'AI Sketch Bot.webp').convert('RGB'); w,h=sk.size
poly=[(x/2+380,y/2+300) for x,y in [(2,240),(262,186),(608,320),(300,408),(2,284)]]
mask=Image.new('L',sk.size,0); ImageDraw.Draw(mask).polygon(poly,fill=255)
px=sk.load(); mk=mask.load()
paper=(250,250,250)
for y in range(h):
    for x in range(w):
        if mk[x,y] and sum(px[x,y])<720: px[x,y]=paper
sk.save(f'{OUT}/ai_sketch_bot.png'); print('ai_sketch_bot', sk.size)
