#!/bin/bash
# RGB master (Chromium) -> CMYK FOGRA39 (Ghostscript, PDF 1.6, live text kept) -> Bleed/Trim boxes -> PNG previews + spreads
set -e
D=$(cd "$(dirname "$0")/.." && pwd); O=$D/out; F=$D/FINAL_AD; ICC=/usr/share/color/icc/colord/FOGRA39L_coated.icc
mkdir -p $F/PAGES_PNG $F/SPREADS
NODE_PATH=$(npm root -g) node $D/scripts/render_ad.js $D/design $O/rgb.pdf
gs -q -dBATCH -dNOPAUSE -sDEVICE=pdfwrite -dCompatibilityLevel=1.6 -sColorConversionStrategy=CMYK -sProcessColorModel=DeviceCMYK \
   -sOutputICCProfile=$ICC -dPDFSETTINGS=/prepress -dEmbedAllFonts=true -dSubsetFonts=true -dAutoRotatePages=/None \
   -dDownsampleColorImages=false -dDownsampleGrayImages=false -dAutoFilterColorImages=false -dColorImageFilter=/FlateEncode \
   -sOutputFile=$O/cmyk_raw.pdf $O/rgb.pdf
python3 -I - "$O" "$F" <<'PY'
import sys
from pypdf import PdfWriter
from pypdf.generic import RectangleObject
O,F=sys.argv[1],sys.argv[2]; b=3/25.4*72
for src,dst,t in [(f'{O}/cmyk_raw.pdf',f'{F}/ALTKAMUL_ROBOTICS_AD_FEATURE_CMYK.pdf','CMYK FOGRA39'),(f'{O}/rgb.pdf',f'{F}/ALTKAMUL_ROBOTICS_AD_FEATURE_RGB.pdf','RGB master')]:
    w=PdfWriter(clone_from=src)
    for p in w.pages:
        W=float(p.mediabox.width); H=float(p.mediabox.height)
        p.bleedbox=RectangleObject([0,0,W,H]); p.trimbox=RectangleObject([b,b,W-b,H-b])
    w.pdf_header=b'%PDF-1.6'; w.add_metadata({'/Title':f'Altkamul Robotics - advertising feature ({t})','/Author':'Altkamul Robotics'}); w.write(dst)
print('pdf ok')
PY
rm -f $F/PAGES_PNG/*.png; pdftoppm -r 200 -png $F/ALTKAMUL_ROBOTICS_AD_FEATURE_RGB.pdf $O/pg
python3 -I - "$O" "$F" <<'PY'
import sys, glob
from PIL import Image
O,F=sys.argv[1],sys.argv[2]
for i,f in enumerate(sorted(glob.glob(f'{O}/pg-*.png')),1):
    im=Image.open(f); b=round(3/25.4*200); im.crop((b,b,im.width-b,im.height-b)).save(f'{F}/PAGES_PNG/PAGE_{i:02d}.png',dpi=(200,200),optimize=True)
PY
rm -f $O/pg-*.png; pdftoppm -r 70 -png $F/ALTKAMUL_ROBOTICS_AD_FEATURE_RGB.pdf $O/sp; rm -f $F/SPREADS/*.png
python3 -I $D/scripts/spreads.py $O/sp $F/SPREADS/SPREAD; rm -f $O/sp-*.png
