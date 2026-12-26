"""Trộn tiếng cả tập: giọng + nhạc Bông theo đoạn truyện + tiếng động, ra −14 LUFS:  python3 xuong/am.py <thư mục tạm>  -> phim.wav
Lúc có lời dùng bản nhạc nhẹ (bỏ giai điệu); quãng nghỉ dài thì giai điệu hiện lên."""
import json, pathlib, re, subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
G = pathlib.Path(__file__).resolve().parent.parent / 'tai-san'; SR = 48000; db = lambda v: 10 ** (v / 20); d = pathlib.Path(sys.argv[1]); P = json.loads((d / 'phim.json').read_text('utf8')); N = int(P['dai'] * SR)
def nap(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
def dat(b, x, t, g=1.): i = max(0, int(t * SR)); x = x[:max(0, N - i)]; b[i:i + len(x)] += x * g
def tep(m):
    if m.startswith('NBG'): return G / f'nhac/tep/{m}.ogg'
    if m.startswith('TT'): return G / f'am/thu/{m if m.count("-") > 1 else m + "-1"}.ogg'
    return G / f'am/tep/{m}.ogg'
loi, nh, chinh, fx = (np.zeros((N, 2), np.float32) for _ in range(4))
if P['giong']:
    v = nap(d / 'giong.flac')
    for t, a, b in P['giong']: x = v[int(a * SR):int((b + .12) * SR)].copy(); k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)[:, None]; dat(loi, x, t)
D = P['doan'] + [['', P['dai'], 0]]; kho = d / 'nhac'; kho.mkdir(exist_ok=True)
for (_, a, k), (_, b, _) in zip(D, D[1:]):
    f = kho / f'nen-{k}.wav'
    if not f.exists(): subprocess.run([sys.executable, str(G / 'nhac/soan.py'), 'nen', str(k), str(f)], check=True)
    for bus, x in ((nh, nap(f)), (chinh, nap(tep(f'NBG-{k:03}')))):
        n = int((b - a + .25) * SR); x = x[np.arange(n) % len(x)].copy(); m = int(.25 * SR); x[:m] *= np.linspace(0, 1, m)[:, None] if a else 1; x[-m:] *= np.linspace(1, 0, m)[:, None]; dat(bus, x, a - .12 if a else 0)
for t, m, g in P['tieng']: dat(fx, nap(tep(m)), t, db(g))
e = (maximum_filter1d(np.abs(loi).max(1), int(.5 * SR)) > .02).astype(np.float32); e = uniform_filter1d(e, int(.3 * SR))[:, None]
y = loi * db(1.5) + nh * e * db(-10) + chinh * (1 - e) * db(-3) + fx * (1 - e * (1 - db(-3))) * db(-2); m = int(.5 * SR); y[-m:] *= np.linspace(1, 0, m)[:, None]
r = lambda af, *o: subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', af, *o], input=y.astype(np.float32).tobytes(), capture_output=True).stderr.decode(); I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r('ebur128', '-f', 'null', '-'))[-1])
r(f'volume={-14 - I:.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=0,aresample={SR}', '-c:a', 'pcm_s16le', str(d / 'phim.wav')); s = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(d / 'phim.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; s = s[s.rindex('Summary'):]; print('tiếng', re.findall(r'I:\s+(-?[\d.]+)', s)[0], 'LUFS, đỉnh', re.findall(r'Peak:\s+(-?[\d.]+)', s)[0], 'dB')
