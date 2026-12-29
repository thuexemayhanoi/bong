"""Ghi lại phim/README.md: bảng các tập, tập nào đã dựng xong (có phụ đề, ảnh bìa, seo). Chạy: python cong-cu/bang-tap.py"""
import json, pathlib, re
G = pathlib.Path(__file__).resolve().parent.parent / 'phim'; Y = json.loads((G / 'y-tuong.json').read_text('utf8')); D = []
Y = Y if isinstance(Y, list) else Y.get('tap', Y)
for y in Y:
    n = int(y['tap']); P = G / f'tap-{n:03}'; k = P / 'kich-ban.txt'; s = P / 'seo.json'
    t = re.search(r'^tieude: (.+)$', k.read_text('utf8'), re.M)[1].strip() if k.exists() else y['ten']
    g = json.loads(s.read_text('utf8'))['dai_giay'] if s.exists() else None
    D.append((n, t.replace('|', '·'), f'{int(g // 60)}:{int(g % 60):02}' if g else '', bool(g)))
x = sum(d[3] for d in D)
L = []  # phim dài khung ngang: xong khi có đủ phụ đề, ảnh bìa, seo
for P in sorted(G.glob('dai-*')):
    n = int(P.name[4:]); t = re.search(r'^tieude: (.+)$', (P / 'kich-ban.txt').read_text('utf8'), re.M)[1].strip().replace('|', '·'); o = all((P / f).exists() for f in ('phu-de.srt', 'anh-bia.jpg', 'seo.json')); g = json.loads((P / 'seo.json').read_text('utf8'))['dai_giay'] if o else 0
    L.append(f"| [{n}](dai-{n:03}/) | {t} | {f'{int(g // 60)}:{int(g % 60):02}' if o else ''} | {'✓' if o else 'đang dựng'} |")
(G / 'README.md').write_text(f'''# Các tập Bông Đại Tỷ (mùa 1: 1–100, mùa 2: từ 101)

Đã dựng xong **{x}/{len(D)}** tập có trong bảng ý tưởng. Mỗi thư mục `tap-xxx/` có `kich-ban.txt` (kịch bản), `phu-de.srt` (phụ đề), `anh-bia.jpg` (ảnh bìa), `seo.json` (tiêu đề, mô tả, từ khóa, hashtag, bình luận ghim).

File MP4 không nằm trong repo vì nặng (mỗi tập khoảng 45–60 MB); chủ kênh nhận trực tiếp. Mất thì dựng lại từ kịch bản, xem `xuong/README.md`.

Giọng, nhạc và tiếng mới chỉ được máy kiểm (đo độ to, đối chiếu chữ), **chưa có người nghe duyệt**. Trong `seo.json`, `danh_cho_tre_em` để trống cho chủ kênh tự chọn; khi đăng nhớ bật nhãn nội dung AI.

| Tập | Tiêu đề | Dài | Dựng xong |
|---|---|---|---|
''' + '\n'.join(f"| [{n}](tap-{n:03}/) | {t} | {g} | {'✓' if o else ''} |" for n, t, g, o in D) + '\n\n## Phim dài khung ngang (10–15 phút, 1920×1080)\n\nMỗi thư mục `dai-xxx/` cũng có kịch bản, phụ đề, ảnh bìa, SEO. Chưa phim nào đăng YouTube; chờ chủ kênh chốt kênh.\n\n| Phim | Tiêu đề | Dài | Dựng xong |\n|---|---|---|---|\n' + '\n'.join(L) + '\n', 'utf8'); print(x, 'tập xong')
