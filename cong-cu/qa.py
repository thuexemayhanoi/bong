"""Lập bảng QA 700 mã từ số đo thật: python cong-cu/qa.py → tai-san/qa.csv"""
import csv, json
from collections import Counter
from pathlib import Path
G = Path(__file__).resolve().parent.parent / 'tai-san'; J = lambda f: json.loads((G / f).read_text('utf8')); do, da, ng, gi = J('anh-mau/do.json'), J('am/do-am.json'), J('am/nghe-am.json'), J('giong/do-giong.json'); R = []
for d in J('danh-muc.json'):
    m, n = d['ma'], d['ma'][:3]
    if n == 'BAT':
        f, h = f'am/tep/{m}.ogg', ng[m]['hang']; tt = 'NÊN NGHE LẠI TRƯỚC' if h > 20 else 'CHỜ NGƯỜI NGHE'; gc = f"máy xếp hạng {h}/{ng[m]['trong']} so với mô tả"
    elif n == 'BGI':
        f, q = f'giong/mau/{m}.mp3', gi[m]; tt = 'NÊN NGHE LẠI TRƯỚC' if q['sai_sau_chinh'] > .12 else 'CHỜ NGƯỜI NGHE'; gc = f"máy nghe sai {q['sai_sau_chinh']:.0%} chữ, cao độ {q['f0_hz']} Hz"
    else:
        f, q = f'anh-mau/{m}.webp', do[m]; ok = q.get('nan', 0) == 0 and not q.get('hoanNguyen'); tt = 'ĐẠT HÌNH' if ok else 'LỖI'; gc = (f"{q['tg']:.0f} tam giác" if 'tg' in q else 'module chung') + (', về lại như cũ sau khi chạy' if 'hoanNguyen' in q else '')
    if m == 'BGI-001': tt = 'ĐÃ DUYỆT'; gc += ', chủ kênh nghe và duyệt 27/12/2026'
    if not (G / f).exists(): tt = 'THIẾU'
    R.append([m, d['nhom'], d['ten'], d['dot'], tt, f, gc])
with open(G / 'qa.csv', 'w', newline='', encoding='utf-8-sig') as o: w = csv.writer(o); w.writerow(['ma', 'nhom', 'ten', 'dot', 'trang_thai', 'tep', 'ghi_chu']); w.writerows(R)
print(len(R), Counter(r[4] for r in R)); [print(r[0], r[2], r[6]) for r in R if r[4] in ('THIẾU', 'LỖI', 'NÊN NGHE LẠI TRƯỚC')]
