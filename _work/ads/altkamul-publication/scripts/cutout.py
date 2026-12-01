"""AI background removal (rembg / IS-Net) for official product photos. Originals untouched."""
import sys
from rembg import remove, new_session
from PIL import Image
s = new_session('isnet-general-use')
for src, dst in zip(sys.argv[1::2], sys.argv[2::2]):
    im = Image.open(src).convert('RGB')
    out = remove(im, session=s, post_process_mask=True)
    bb = out.getchannel('A').point(lambda v: 255 if v > 16 else 0).getbbox()
    out.crop(bb).save(dst); print(dst, out.crop(bb).size)
