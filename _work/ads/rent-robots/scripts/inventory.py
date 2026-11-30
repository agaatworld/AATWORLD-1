"""Technical inventory of every asset file -> CSV. Visual identification columns come from ident.json."""
import os, sys, csv, json, hashlib
from PIL import Image
root = sys.argv[1]; out = sys.argv[2]; ident = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
rows = []
for dp, dn, fn in os.walk(root):
    for f in sorted(fn):
        p = os.path.join(dp, f); rel = os.path.relpath(p, root); ext = f.rsplit('.', 1)[-1].lower()
        r = {'filename': f, 'path': rel, 'format': ext, 'bytes': os.path.getsize(p), 'md5': hashlib.md5(open(p, 'rb').read()).hexdigest()}
        try:
            im = Image.open(p); w, h = im.size
            alpha = 'n/a'
            if im.mode in ('RGBA', 'LA', 'PA') or 'transparency' in im.info:
                a = im.convert('RGBA').getchannel('A'); lo, hi = a.getextrema()
                alpha = 'yes (used)' if lo < 250 else 'alpha channel but opaque'
            else: alpha = 'no'
            r.update({'width_px': w, 'height_px': h, 'aspect': round(w / h, 3), 'mode': im.mode,
                      'icc_profile': 'embedded' if im.info.get('icc_profile') else 'none (assume sRGB)',
                      'transparency': alpha, 'dpi_meta': str(im.info.get('dpi', '')),
                      'max_print_width_mm_at_300ppi': round(w / 300 * 25.4, 1), 'max_print_height_mm_at_300ppi': round(h / 300 * 25.4, 1)})
        except Exception:
            r.update({'width_px': '', 'height_px': ''})
        r.update(ident.get(f, ident.get(rel, {})))
        rows.append(r)
keys = ['filename','path','format','bytes','width_px','height_px','aspect','mode','icc_profile','transparency','dpi_meta',
        'max_print_width_mm_at_300ppi','max_print_height_mm_at_300ppi','category','visual_identification','confidence','quality','use','source','md5','notes']
with open(out, 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=keys, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
print(out, len(rows))
