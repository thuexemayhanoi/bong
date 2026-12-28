"""Lập bảng QA kho phim dài: python3 cong-cu/qa_phim.py → tai-san/qa-phim.csv (phim 1–50) và tai-san/qa-phim-2.csv (phim 51–110)
Hình: điểm người dựng (AI) tự chấm khi nhìn bảng ảnh, ghi bằng diem.py. Tiếng: điểm suy từ máy đo và máy nghe, KHÔNG phải tai người. Nhạc: chỉ đo được độ to, vòng lặp, độ khác nhau."""
import csv, json
from collections import Counter
from pathlib import Path
G = Path(__file__).resolve().parent.parent / 'tai-san'; J = lambda f: json.loads((G / f).read_text('utf8')); DI, do, da, ng = J('diem-phim.json'), J('anh-mau/do.json'), J('am/do-am.json'), J('am/nghe-am.json'); nh = {d['ma']: d for d in J('nhac/nhac.json')}
def lap(dm, ra):
  M = J(dm); R = []
  for d in M:
      m, n = d['ma'], d['ma'][:3]
      if n == 'BAT':
          f, h, a = f'am/tep/{m}.ogg', ng[m]['hang'], da[m]; do_ok = a['dinh'] <= -.5 and (a['lufs'] is None or -29 <= a['lufs'] <= -13) and (not a['vong'] or a['noi'] < .05)
          p = 6 if not do_ok else 8 if h <= 5 else 7.5 if h <= 10 else 7 if h <= 20 else ''; tt = 'LỖI SỐ ĐO' if not do_ok else 'NÊN NGHE TRƯỚC' if h > 20 else 'CHỜ NGƯỜI NGHE'; gc = f"điểm máy; máy nghe xếp hạng {h}/{ng[m]['trong']}; {a['giay']} giây, {a['lufs']} LUFS" + (', nối vòng' if a['vong'] else '')
      elif n == 'NBG':
          q = nh[m]; f = 'nhac/' + q['tep']; ok = abs(q['lufs'] + 18) < .6 and q['dinh'] < -1; p = 7 if ok else 6; tt = 'CHỜ NGƯỜI NGHE' if ok else 'LỖI SỐ ĐO'; gc = f"điểm máy đo, chưa ai nghe; {q['giay']} giây, {q['bpm']} nhịp/phút, {q['lufs']} LUFS"
      else:
          f, q = f'anh-mau/{m}.webp', do[m]; p = DI[m]; ok = q.get('nan', 0) == 0 and not q.get('hoanNguyen'); tt = 'ĐẠT HÌNH' if ok and p >= 7 else 'SỬA'; gc = 'tự chấm qua ảnh'
      if not (G / f).exists(): tt = 'THIẾU'
      R.append([m, d['nhom'], d['ten'], d['phim'], d['dot'], p, tt, f, gc])
  with open(G / ra, 'w', newline='', encoding='utf-8-sig') as o: w = csv.writer(o); w.writerow(['ma', 'nhom', 'ten', 'phim', 'dot', 'diem', 'trang_thai', 'tep', 'ghi_chu']); w.writerows(R)
  print(len(R), Counter(r[6] for r in R)); [print(*r[:3], r[5], r[6], r[8]) for r in R if r[6] in ('THIẾU', 'SỬA', 'LỖI SỐ ĐO', 'NÊN NGHE TRƯỚC')]
lap('danh-muc-phim.json', 'qa-phim.csv'); lap('danh-muc-phim-2.json', 'qa-phim-2.csv')
