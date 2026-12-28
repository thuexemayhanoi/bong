"""Ghi điểm QA (0-10) sau khi nhìn bảng ảnh: python3 cong-cu/diem.py BDC-076..BDC-337=8 BDC-210=7 …  (món ghi sau đè món ghi trước)"""
import json, sys
from pathlib import Path
G = Path(__file__).resolve().parent.parent / 'tai-san'; f = G / 'diem-phim.json'; D = json.loads(f.read_text('utf8')) if f.exists() else {}; M = [d['ma'] for t in ('danh-muc-phim.json', 'danh-muc-phim-2.json') for d in json.loads((G / t).read_text('utf8'))]
for a in sys.argv[1:]:
    k, v = a.split('='); x, _, y = k.partition('..'); y = y or x
    for m in M:
        if x <= m <= y: D[m] = float(v) if '.' in v else int(v)
f.write_text(json.dumps(dict(sorted(D.items())), indent=0) + '\n', 'utf8'); T = [D[m] for m in M if m in D]; print(len(T), '/', len(M), 'món có điểm, thấp nhất', min(T), 'trung bình', round(sum(T) / len(T), 2))
