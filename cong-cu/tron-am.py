"""Trộn tiếng cho clip theo file mốc giờ: python cong-cu/tron-am.py dinh-nhau <ra.wav>. Lời làm chuẩn, nhạc và nền tự lùi khi có lời, ra −14 LUFS."""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.ndimage import maximum_filter1d, uniform_filter1d
G = Path(__file__).resolve().parent.parent / 'tai-san'; ten, ra = sys.argv[1:3]; TL = json.loads((G / f'clip/{ten}/{ten}.json').read_text('utf8')); SR = 48000; n = int(TL['dai'] * SR); db = lambda v: 10 ** (v / 20)
def doc(f): x, sr = sf.read(f, dtype='float32', always_2d=True); assert sr == SR; return np.repeat(x, 2, 1) if x.shape[1] == 1 else x
def dat(B, x, t, g=1.): i = int(t * SR); x = x[:max(0, n - i)]; B[i:i + len(x)] += x * g
Z = lambda: np.zeros((n, 2), np.float32); loi, nen, am = Z(), Z(), Z()
for i, t, _ in TL['loi']:
    x = doc(G / f'clip/{ten}/loi/{i}.ogg'); dat(loi, x, t); print(i, t, round(t + len(x) / SR, 2))
def keo(m, a, b, g):
    x = doc(G / f'am/tep/{m}.ogg'); d = int((b - a) * SR)
    while len(x) < d: k = SR // 4; r = np.linspace(0, 1, k)[:, None]; y = doc(G / f'am/tep/{m}.ogg'); x = np.concatenate([x[:-k], x[-k:] * (1 - r) + y[:k] * r, y[k:]])
    x = x[:d].copy(); k = int(.18 * SR); x[:k] *= np.linspace(0, 1, k)[:, None] if a > 0 else 1; k2 = int(.35 * SR); x[-k2:] *= np.linspace(1, 0, k2)[:, None]; dat(nen, x, a, db(g))
for q in TL['nhac'] + TL['nen']: keo(*q)
for m, t, g in TL['am']: dat(am, doc(G / f'am/tep/{m}.ogg'), t, db(g))
e = np.abs(loi).max(1); e = (maximum_filter1d(e, int(.16 * SR)) > .02).astype(np.float32); e = uniform_filter1d(e, int(.14 * SR))[:, None]
Y = loi * db(1.5) + nen * (1 - e * (1 - db(-6.5))) + am * (1 - e * (1 - db(-3.5))) * db(-1); sf.write('/tmp/tron.wav', Y, SR, subtype='FLOAT')
c = lambda f, *o: subprocess.run(['ffmpeg', '-hide_banner', '-y', '-i', '/tmp/tron.wav', '-af', f, *o], capture_output=True, text=True).stderr
s = c('loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'); j = json.loads(s[s.rindex('{'):s.rindex('}') + 1])
c(f"volume={-14 - float(j['input_i']):.2f}dB,alimiter=limit=0.8:attack=3:release=60:level=0,aresample=48000", '-ar', '48000', '-c:a', 'pcm_s16le', ra)
s = subprocess.run(['ffmpeg', '-hide_banner', '-i', ra, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; print(s[s.rindex('Summary'):].replace('\n', ' ')[:420])
