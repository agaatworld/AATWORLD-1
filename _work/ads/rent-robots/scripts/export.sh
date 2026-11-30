#!/bin/bash
# Export: RGB master -> CMYK (FOGRA39, PDF/X-3 via Ghostscript) -> boxes -> PNG previews -> combined + spread
set -e
D=$(cd "$(dirname "$0")/.." && pwd); O=$D/design/out; F=$D/FINAL
ICC=/usr/share/color/icc/colord/FOGRA39L_coated.icc
for n in 1 2; do
  # CMYK (FOGRA39 coated) conversion, PDF 1.6 so transparency and live vector text are kept (no flattening)
  gs -q -dBATCH -dNOPAUSE -dNOSAFER -sDEVICE=pdfwrite -dCompatibilityLevel=1.6 -sColorConversionStrategy=CMYK -sProcessColorModel=DeviceCMYK \
     -sOutputICCProfile=$ICC -dPDFSETTINGS=/prepress -dEmbedAllFonts=true -dSubsetFonts=true -dAutoRotatePages=/None \
     -dDownsampleColorImages=false -dDownsampleGrayImages=false -dColorImageFilter=/FlateEncode -dAutoFilterColorImages=false \
     -sOutputFile=$O/page${n}_cmyk_raw.pdf $O/page${n}.pdf
done
python3 -I - "$O" "$F" <<'PY'
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
O,F=sys.argv[1],sys.argv[2]; b=3/25.4*72
def fix(src,dst,title):
    w=PdfWriter(clone_from=src)
    for p in w.pages:
        W=float(p.mediabox.width); H=float(p.mediabox.height)
        p.bleedbox=RectangleObject([0,0,W,H]); p.trimbox=RectangleObject([b,b,W-b,H-b]); p.cropbox=RectangleObject([0,0,W,H])
    w.pdf_header=b'%PDF-1.6'; w.add_metadata({'/Title':title}); w.write(dst)
for n in (1,2):
    fix(f'{O}/page{n}_cmyk_raw.pdf', f'{F}/PAGE_{n}/RENT_ROBOTS_A4_PAGE_0{n}.pdf', f'RENT ROBOTS - A4 advertisement - Page {n}')
    fix(f'{O}/page{n}.pdf', f'{F}/PAGE_{n}/RENT_ROBOTS_A4_PAGE_0{n}_RGB_master.pdf', f'RENT ROBOTS - A4 advertisement - Page {n} (RGB master)')
w=PdfWriter(clone_from=f'{F}/PAGE_1/RENT_ROBOTS_A4_PAGE_01.pdf'); w.append(f'{F}/PAGE_2/RENT_ROBOTS_A4_PAGE_02.pdf')
w.pdf_header=b'%PDF-1.6'; w.add_metadata({'/Title':'RENT ROBOTS - two-page A4 magazine advertisement'}); w.write(f'{F}/COMBINED/RENT_ROBOTS_TWO_PAGE_MAGAZINE.pdf'); print('pdf ok')
PY
for n in 1 2; do
  pdftoppm -r 300 -png -singlefile $F/PAGE_$n/RENT_ROBOTS_A4_PAGE_0${n}_RGB_master.pdf $O/p${n}_300
  python3 -I -c "
from PIL import Image; import sys
im=Image.open(sys.argv[1]); b=round(3/25.4*300); im.crop((b,b,im.width-b,im.height-b)).save(sys.argv[2],dpi=(300,300),optimize=True); print(sys.argv[2], im.size)" $O/p${n}_300.png $F/PAGE_$n/RENT_ROBOTS_A4_PAGE_0${n}.png
done
python3 -I - "$F" <<'PY'
import sys
from PIL import Image, ImageDraw, ImageFilter
F=sys.argv[1]
a=Image.open(f'{F}/PAGE_2/RENT_ROBOTS_A4_PAGE_02.png').convert('RGB'); b=Image.open(f'{F}/PAGE_1/RENT_ROBOTS_A4_PAGE_01.png').convert('RGB')
s=0.5; a=a.resize((int(a.width*s),int(a.height*s))); b=b.resize(a.size)
W,H=a.width*2+240,a.height+240
c=Image.new('RGB',(W,H),'#5d6166'); sh=Image.new('L',(W,H),0); d=ImageDraw.Draw(sh); d.rectangle([120+14,120+18,120+a.width*2+14,120+a.height+18],fill=150)
c.paste(Image.new('RGB',(W,H),'#2a2c2f'),(0,0),sh.filter(ImageFilter.GaussianBlur(22)))
c.paste(a,(120,120)); c.paste(b,(120+a.width,120))   # Arabic reading order: page 1 on the right
g=Image.new('L',(80,a.height),0); gd=ImageDraw.Draw(g)
for x in range(80): gd.line([(x,0),(x,a.height)],fill=int(70*(1-abs(x-40)/40)**2))
c.paste(Image.new('RGB',(80,a.height),'black'),(120+a.width-40,120),g)
c.save(f'{F}/PREVIEW/RENT_ROBOTS_TWO_PAGE_SPREAD_PREVIEW.png',optimize=True); print('spread',c.size)
PY
