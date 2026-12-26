"""Ghép ảnh mẫu thành bảng: python3 cong-cu/bang.py [nhóm]  -> tai-san/bang/<nhóm>-<n>.jpg"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
G = Path(__file__).resolve().parent.parent / 'tai-san'
DM = json.loads((G / 'danh-muc.json').read_text('utf8'))
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
KIEU = {'BNV': (8, 1), 'BTR': (7, 1), 'BSV': (6, 1), 'BBC': (6, 1), 'BSC': (10, 1), 'BDC': (10, 1), 'BFX': (3, 3), 'BLU': (3, 3), 'BMD': (0, 0)}
def bang(ds, ten, cot, rong, w=200):
    nh = 34; H = max(1, -(-len(ds) // cot)); cao = w if rong != .5625 else int(w / .5625)
    W = int(cot * (w * (rong if rong >= 1 else 1) + 8) + 8); im = Image.new('RGB', (W, H * (cao + nh + 8) + 8), '#fff6e6'); d = ImageDraw.Draw(im)
    for i, a in enumerate(ds):
        x = 8 + i % cot * (w * (rong if rong >= 1 else 1) + 8); y = 8 + i // cot * (cao + nh + 8); p = Image.open(G / f'anh-mau/{a["ma"]}.webp').convert('RGB')
        im.paste(p.resize((int(w * (rong if rong >= 1 else 1)), cao), Image.LANCZOS), (int(x), y)); d.text((x + 2, y + cao + 2), a['ma'], font=F(12), fill='#d8482f')
        t = a['ten']; f = F(11); m = w * (rong if rong >= 1 else 1) - 6
        while d.textlength(t, font=f) > m: t = t[:-2] + '…' if not t.endswith('…') else t[:-2] + '…'
        d.text((x + 2, y + cao + 17), t, font=f, fill='#2d2529')
    (G / 'bang').mkdir(exist_ok=True); im.save(G / f'bang/{ten}.jpg', quality=88); print(ten, im.size)
for n, (c, r) in KIEU.items():
    if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
    ds = [a for a in DM if a['ma'].startswith(n)]
    if n == 'BMD':
        s = lambda a, b: [x for x in ds if a <= int(x['ma'][4:]) <= b]
        bang(s(1, 63), 'BMD-1', 9, 1); bang(s(64, 103), 'BMD-2-dong-tac', 3, 4, 170); bang(s(104, 127), 'BMD-3', 6, 1); bang(s(128, 135), 'BMD-4-may-quay', 3, 3); bang(s(136, 138), 'BMD-5-do-hoa', 3, .5625, 260)
    else:
        k = 34 if n == 'BLU' else len(ds)
        for i in range(0, len(ds), k): bang(ds[i:i + k], f'{n}-{i // k + 1}', c, r, 230 if n == 'BBC' else 200 if r == 1 else 190)
