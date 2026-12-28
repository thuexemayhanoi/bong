"""Ghép ảnh mẫu 1.020 món mới thành bảng: python3 cong-cu/bang-phim.py BDC-076 BDC-123 <tệp ra> [số cột] [cỡ ô]"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
G = Path(__file__).resolve().parent.parent / 'tai-san'; F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
def bang(ds, ra, cot=10, w=170, nh=30, anh=G / 'anh-mau'):
    I = [(d, Image.open(anh / f"{d['ma']}.webp").convert('RGB')) for d in ds if (anh / f"{d['ma']}.webp").exists()]
    if not I: return
    r = max(i.width / i.height for _, i in I); o = int(w * r); hg = -(-len(I) // cot); im = Image.new('RGB', (cot * (o + 6) + 6, hg * (w + nh + 6) + 6), '#fff6e6'); d = ImageDraw.Draw(im)
    for k, (a, p) in enumerate(I):
        x, y = 6 + k % cot * (o + 6), 6 + k // cot * (w + nh + 6); im.paste(p.resize((o, int(o / p.width * p.height)) if p.width / p.height > .99 * r else (int(w * p.width / p.height), w), Image.LANCZOS), (x, y)); d.text((x + 2, y + w + 1), a['ma'], font=F(11), fill='#d8482f'); t = a['ten']
        while d.textlength(t, font=F(10)) > o - 4: t = t.rstrip('…')[:-1] + '…'
        d.text((x + 2, y + w + 15), t, font=F(10), fill='#2d2529')
    Path(ra).parent.mkdir(parents=True, exist_ok=True); im.save(ra, quality=86); print(ra, im.size, len(I))
if __name__ == '__main__':
    a, b, ra, *k = sys.argv[1:]; DM = [d for t in ('danh-muc-phim.json', 'danh-muc-phim-2.json') for d in json.loads((G / t).read_text('utf8'))]; bang([d for d in DM if a <= d['ma'] <= b], ra, *map(int, k))
