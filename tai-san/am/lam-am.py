"""96 âm thanh của Bông, tính bằng công thức: đàn tranh, t'rưng, sáo trúc, đàn môi, mõ, sênh tiền, đồ chơi gỗ, tiếng bật miệng.
  python3 lam-am.py            làm tất cả        python3 lam-am.py 023 087   làm vài mã
Tiếng người trong đám đông là giọng AI dựng sẵn ở nguon/ (xem ../giong). Sáu tiếng 037 056 068 069 070 078 lấy từ bản thu thật CC0 ở thu/. Không dùng mẫu nhạc của ai."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.signal import butter, fftconvolve, lfilter, sosfilt
G = Path(__file__).resolve().parent; SR = 48000; R = np.random.default_rng
T = lambda d: np.arange(int(d * SR)) / SR
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
db = lambda v: 10 ** (v / 20)
nhieu = lambda d, s=1: R(s).standard_normal(int(d * SR))
def loc(x, lo=None, hi=None, n=2):
    k, w = ('band', [lo, hi]) if lo and hi else ('high', lo) if lo else ('low', hi)
    return sosfilt(butter(n, w, k, fs=SR, output='sos'), x, axis=0)
def bao(d, a=.004, r=None, cong=1.):
    t = T(d); return np.minimum(1, t / a) * (np.exp(-t / r) if r else np.minimum(1, (d - t) / max(.004, .15 * d)) ** cong)
def pha(f): return 2 * np.pi * np.cumsum(f) / SR
def truot(d, *f):  # cao độ đi qua các mốc
    return np.exp(np.interp(T(d), np.linspace(0, d, len(f)), np.log(f)))
def st(x, p=0.): return np.stack([x * np.cos((p + 1) * np.pi / 4), x * np.sin((p + 1) * np.pi / 4)], 1) * 1.414 if x.ndim == 1 else x
def dat(b, x, t, g=1., p=0., vong=False):
    x = st(np.asarray(x, float), p) * g; i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    if vong:
        i %= len(b); 
        while len(x): n = min(len(x), len(b) - i); b[i:i + n] += x[:n]; x = x[n:]; i = 0
    else: n = max(0, min(len(x), len(b) - i)); b[i:i + n] += x[:n]
    return b
def ghep(d, *L):
    b = np.zeros((int(d * SR), 2))
    for q in L: dat(b, *q)
    return b
def vang(x, d=.5, muc=-16, lo=250, hi=6000, s=5):
    x = st(x); t = T(d); ir = loc(R(s).standard_normal((len(t), 2)) * np.exp(-6.9 * t / d)[:, None], lo, hi); ir /= np.sqrt((ir ** 2).sum(0)); w = np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1); w[:len(x)] += 0; o = w * db(muc); o[:len(x)] += x; return o
# ---------- nhạc cụ ----------
_n = {}
def nho(f):
    def g(*a):
        k = (f.__name__, *a)
        if k not in _n: _n[k] = f(*a)
        return _n[k]
    return g
@nho
def tranh(f, d=1.4, sang=.5, nhan=0):
    N = SR / f; n = int(N); fr = N - n; e = nhieu(n / SR + .0005, int(f))[:n]; e = loc(e, None, 1800 + 9000 * sang); k = int(n * .13); e = e - np.roll(e, k); x = np.zeros(int(d * SR)); x[:n] = e / (np.abs(e).max() + 1e-9)
    g = .9985 - .0012 * (f / 600); a = np.zeros(n + 2); a[0] = 1; a[n] = -g * (.72 * (1 - fr)); a[n + 1] = -g * (.28 + .72 * fr) if fr < 1 else 0; s = a[n] + a[n + 1]; a[n:] *= g / -s
    y = lfilter([1], a, x); y = y * np.minimum(1, (d - T(d)[:len(y)]) / .08)
    if nhan: t = np.arange(len(y)); w = .0009 * SR * nhan * np.sin(2 * np.pi * 5.6 * t / SR) * np.clip((t / SR - .16) / .2, 0, 1); y = np.interp(t + w, t, y)
    return y + .15 * loc(nhieu(.02, 3), 1500, 7000).__mul__(1).sum() * 0
@nho
def trung(f, d=.55, cung=.5):
    t = T(d); y = np.sin(2 * np.pi * f * t) * np.exp(-t / .16) + .32 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .05) + .14 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .02); y += cung * loc(nhieu(d, 9), 700, 3500) * np.exp(-t / .006); return y * np.minimum(1, t / .0008)
@nho
def sao(f, d=.4, truotvao=1):
    t = T(d); vib = 1 + .008 * np.sin(2 * np.pi * 5.4 * t) * np.clip((t - .14) / .15, 0, 1); fr = f * vib * (1 - .045 * truotvao * np.exp(-t / .028)); p = pha(fr); e = np.minimum(1, t / .035) * np.minimum(1, (d - t) / .05).clip(0); h = np.sin(p) + .28 * np.sin(2 * p) + .1 * np.sin(3 * p); b = loc(nhieu(d, int(f)), f * .8, min(20000, f * 3.2)) * .16; return (h * .8 + b * (1 + 2.5 * np.exp(-t / .03))) * e
@nho
def moi(f=98., d=.45, w0=500., w1=1900., w2=700.):  # đàn môi: miệng đổi âm "oáp"
    t = T(d); F = np.interp(t, [0, d * .35, d], [w0, w1, w2]); y = np.zeros_like(t)
    for k in range(1, 34): y += np.sin(2 * np.pi * f * k * t + k) * (np.exp(-((f * k - F) / 260) ** 2) + .12 / k)
    return y * np.minimum(1, t / .002) * np.exp(-t / (d * .55))
@nho
def mo(f=620., d=.16):
    t = T(d); return (np.sin(2 * np.pi * f * t) * np.exp(-t / .022) + .6 * np.sin(2 * np.pi * f * 1.52 * t) * np.exp(-t / .014) + .4 * loc(nhieu(d, 2), 900, 5000) * np.exp(-t / .003)) * np.minimum(1, t / .0005)
@nho
def trong(f=92., d=.5, cung=.4):
    t = T(d); return np.sin(pha(f * (1 + 1.1 * np.exp(-t / .03)))) * np.exp(-t / .13) + cung * loc(nhieu(d, 4), 300, 2500) * np.exp(-t / .016)
@nho
def senh(d=.22):
    t = T(d); y = sum(np.sin(2 * np.pi * f * t + i) * np.exp(-t / (.03 + .008 * i)) for i, f in enumerate([4100, 5230, 6420, 7810, 9350])); y2 = np.roll(y, int(.018 * SR)); y2[:int(.018 * SR)] = 0; return y + .7 * y2
@nho
def chuong(f, d=2.2):
    t = T(d); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / r) for k, a, r in [(1, 1, .7), (2.01, .5, .42), (2.99, .3, .25), (4.17, .22, .14), (5.43, .12, .07)]) * np.minimum(1, t / .001)
@nho
def tram(f, d=.5):
    t = T(d); return (np.sin(2 * np.pi * f * t) + .45 * np.sin(4 * np.pi * f * t) * np.exp(-t / .1) + .2 * np.sin(6 * np.pi * f * t) * np.exp(-t / .05)) * np.minimum(1, t / .004) * np.exp(-t / (d * .6)) * np.minimum(1, (d - t) / .03).clip(0)
@nho
def votay(s=1, d=.18):
    t = T(d); y = np.zeros_like(t); r = R(s)
    for k in range(3): i = int((k * .009 + r.random() * .004) * SR); y[i:] += (loc(nhieu(d, s * 7 + k), 900 + 300 * r.random(), 3200) * np.exp(-t / .014))[:len(t) - i]
    return y
@nho
def bungngon(d=.12): t = T(d); return loc(nhieu(d, 21), 1500, 4200) * np.exp(-t / .009) + .7 * np.sin(2 * np.pi * 1850 * t) * np.exp(-t / .012)
def bat(f0=380, f1=980, d=.09): t = T(d); return np.sin(pha(truot(d, f0, f1))) * np.minimum(1, t / .002) * np.exp(-t / (d * .38)) + .25 * loc(nhieu(d, 5), 1200, 6000) * np.exp(-t / .004)
def gio(d, f=(500, 1800, 700), q=1.6, s=3, e=None):  # tiếng vụt: nhiễu qua cửa sổ tần số di chuyển
    x = nhieu(d, s); F = truot(d, *f); n = 1024; o = np.zeros(len(x) + n); w = np.hanning(n)
    for i in range(0, len(x) - n, n // 2): S = np.fft.rfft(x[i:i + n] * w); fr = np.fft.rfftfreq(n, 1 / SR); S *= np.exp(-(np.log2((fr + 1) / F[i]) * q) ** 2); o[i:i + n] += np.fft.irfft(S) * w
    o = o[:len(x)]; return o * (np.sin(np.pi * T(d) / d) ** 1.3 if e is None else e)
def thu(d, f, fm, xop=.1, s=1, e=None, tho=.5):  # tiếng con vật: nguồn rung qua khoang miệng
    f = f if hasattr(f, '__len__') and len(np.atleast_1d(f)) > 8 else truot(d, *np.atleast_1d(f)) if len(np.atleast_1d(f)) > 1 else np.full(int(d * SR), float(f)); p = pha(f); F = [np.interp(T(d), np.linspace(0, d, len(q)), q) for q in fm]; y = np.zeros(len(p))
    for k in range(1, 60):
        fk = f * k
        if fk.min() > 14000: break
        y += np.sin(k * p + k * k * .3) * sum(np.exp(-((fk - q) / (120 + .13 * q)) ** 2) / (i + 1) ** tho for i, q in enumerate(F))
    y += xop * loc(nhieu(d, s), 600, 7000) * np.abs(y).max(); return y * (e if e is not None else np.sin(np.pi * np.minimum(1, T(d) / d)) ** .5)
# ---------- nền ----------
def vongkin(x, m=1.2):  # nối đuôi vào đầu
    n = int(m * SR); a = np.linspace(0, 1, n)[:, None]; y = x[:-n].copy(); y[:n] = y[:n] * np.sqrt(a) + x[-n:] * np.sqrt(1 - a); return y
def nen(d, lo, hi, s=1, dong=.25):
    x = np.stack([loc(nhieu(d, s + c * 50), lo, hi) for c in (0, 1)], 1); m = 1 + dong * np.interp(T(d), np.linspace(0, d, 12), R(s).standard_normal(12)).clip(-1.5, 1.5)[:, None]; return x / x.std() * m
_g = {}
def nguoi(k):
    if k not in _g:
        p = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(G / f'nguon/{k}.ogg'), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout; x = np.frombuffer(p, np.float32).astype(float); _g[k] = x / (np.sqrt((x ** 2).mean()) + 1e-9) * .12
    return _g[k]
def doitoc(x, r): n = int(len(x) / r); return np.interp(np.arange(n) * r, np.arange(len(x)), x)
TRE = ['k1', 'k2', 'k3', 'k4', 'k5', 'k6', 'k7', 'k8']; LON = ['n1', 'n2', 'n3', 'n4', 'n5', 'n6', 'n7']
def dong(b, L, n, s=1, xa=1600, g=.5, r=(.92, 1.12)):
    q = R(s); d = len(b) / SR
    for i in range(n): x = doitoc(nguoi(L[q.integers(len(L))]), q.uniform(*r)); x = loc(x, 250, xa * q.uniform(.8, 1.5)); dat(b, x, q.uniform(0, d), g * q.uniform(.4, 1), q.uniform(-.9, .9), True)
    return b
def rai(b, f, n, s=1, g=1., p=.8):
    q = R(s); d = len(b) / SR
    for i in range(n): dat(b, f(q), (i + q.uniform(.1, .9)) * d / n, g * q.uniform(.5, 1), q.uniform(-p, p), True)
    return b
chim = lambda q: np.concatenate([np.sin(pha(truot(.05 + .03 * q.random(), a, a * q.uniform(1.15, 1.5), a * .95))) * np.sin(np.pi * np.linspace(0, 1, len(truot(.05, 1)) if 0 else 1)) if 0 else (lambda z: z * np.hanning(len(z)))(np.sin(pha(truot(q.uniform(.04, .09), a, a * q.uniform(1.1, 1.5), a * .92)))) for a in q.uniform(3000, 5200, q.integers(2, 6))])
chen = lambda q: (lambda f, t: (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.4 * t)) * np.exp(-t / .05))(q.uniform(1700, 3300), T(.25))
buoc = lambda q: loc(nhieu(.12, int(q.integers(999))), 120, 900) * np.exp(-T(.12) / .02)
xe = lambda q: loc(nhieu(3, int(q.integers(99))), 70, 420) * np.sin(np.pi * T(3) / 3) ** 2 * 1.6
def N(k, d=21.2):
    b = nen(d, *{'phong': (90, 700), 'san': (120, 1800), 'im': (70, 380), 'may': (60, 260), 'bep': (100, 900)}[k], s=len(k)) * .02; return b
def ve(tan, d, F): n = int(d * SR); return F
def nuoc(d, s=1, n=60, lo=500, hi=1800):
    q = R(s); b = np.zeros((int(d * SR), 2))
    for i in range(n): f = q.uniform(lo, hi); dd = q.uniform(.02, .07); dat(b, np.sin(pha(truot(dd, f, f * 1.7))) * np.hanning(int(dd * SR)), q.uniform(0, d), q.uniform(.1, .5), q.uniform(-.7, .7), True)
    return b
AM = {}
def am(ma, vong=0, l=-16):
    def g(f): AM[ma] = (f, vong, l); return f
    return g
NEN = {1: lambda: rai(dong(N('phong'), TRE, 26, 1, 1500, .34), lambda q: loc(nhieu(.35, 8), 200, 1500) * np.hanning(int(.35 * SR)) * .1, 5, 2),
 2: lambda: rai(dong(N('phong'), TRE, 64, 2, 2600, .5), lambda q: buoc(q) * .3, 30, 3), 3: lambda: rai(rai(dong(N('san'), TRE, 40, 3, 1900, .34), lambda q: chim(q) * .05, 8, 4), lambda q: trong(150, .3) * .08, 4, 5),
 4: lambda: vang(dong(N('phong'), LON + TRE, 50, 4, 1300, .4), 1.4, -7)[:int(21.2 * SR)], 5: lambda: rai(dong(N('phong'), TRE, 46, 5, 2000, .4), lambda q: chen(q) * .06, 26, 6), 6: lambda: rai(N('im'), lambda q: mo(900, .05) * .05, 21, 7, 1, .1),
 7: lambda: rai(N('bep'), lambda q: chen(q) * .05, 9, 8) + st(loc(nhieu(21.2, 4), 2500, 9000) * .012 * (1 + .5 * np.sin(T(21.2) * 1.7))), 8: lambda: rai(rai(N('san'), lambda q: chim(q) * .1, 16, 9), lambda q: gio(1.8, (300, 900, 400), 1.2, int(q.integers(99))) * .06, 5, 10),
 9: lambda: rai(rai(N('san'), lambda q: chim(q) * .09, 11, 11), lambda q: xe(q) * .05, 3, 12), 10: lambda: rai(rai(dong(N('san'), LON, 16, 12, 1500, .3), lambda q: xe(q) * .09, 5, 13), lambda q: np.sign(np.sin(2 * np.pi * 430 * T(.12))) * .012 * np.hanning(int(.12 * SR)), 5, 14),
 11: lambda: rai(dong(N('san'), LON, 56, 15, 2600, .46), lambda q: loc(nhieu(.2, 3), 1800, 7000) * np.hanning(int(.2 * SR)) * .06, 14, 16), 12: lambda: rai(dong(N('bep'), LON, 34, 17, 1900, .36), lambda q: chen(q) * .09, 34, 18), 13: lambda: rai(rai(dong(N('bep'), LON, 10, 19, 1300, .24), lambda q: chuong(1850, .7) * .05, 3, 20), lambda q: loc(nhieu(.25, 7), 2200, 8000) * np.exp(-T(.25) / .05) * .05, 18, 21),
 14: lambda: rai(dong(N('san') + reo(21.2, 7) * .035, ['c1', 'c2', 'c4', 'c3', 'k7'], 80, 22, 2200, .5), lambda q: trong(110, .4) * .14, 10, 23), 15: lambda: vang(rai(dong(N('phong'), TRE + ['c2'], 24, 24, 1500, .3), lambda q: loc(nhieu(.08, 5), 1500, 4500) * np.exp(-T(.08) / .01) * .3, 16, 25), 1.6, -5)[:int(21.2 * SR)], 16: lambda: rai(rai(N('im') * .8, lambda q: loc(nhieu(.5, int(q.integers(99))), 1500, 6000) * np.hanning(int(.5 * SR)) * .035, 7, 26), lambda q: mo(700, .06) * .04, 4, 27),
 17: lambda: rai(rai(dong(N('san'), TRE, 12, 28, 1300, .25), lambda q: chim(q) * .1, 15, 29), lambda q: gio(2.2, (400, 1200, 500), 1.1, int(q.integers(99))) * .06, 4, 30), 18: lambda: rai(N('san') + nuoc(21.2, 31, 150) * .06, lambda q: (np.sin(pha(truot(.13, 620, 700, 520))) * np.hanning(len(truot(.13, 1, 1)))) * .05, 6, 32),
 19: lambda: rai(dong(N('may') * 2.6 + st(np.sin(2 * np.pi * 58 * T(21.2)) * .02), LON + TRE, 12, 33, 1300, .28), lambda q: chen(q) * .02, 8, 34), 20: lambda: vang(rai(N('im'), lambda q: np.sin(pha(truot(1.6, 260, 330, 240))) * np.hanning(len(truot(1.6, 1, 1))) * .03, 4, 35), 2.4, -3)[:int(21.2 * SR)],
 21: lambda: rai(N('may') * 1.4 + st(sum(np.sin(2 * np.pi * f * T(21.2) + i) * (1 + .4 * np.sin(T(21.2) * (.3 + .1 * i))) for i, f in enumerate([82.4, 123.6, 164.8])) * .012), lambda q: np.sin(2 * np.pi * q.choice([880, 1174, 1568]) * T(.09)) * np.hanning(int(.09 * SR)) * .04, 14, 36), 22: lambda: rai(N('may') * 2 + st(np.sin(2 * np.pi * 49 * T(21.2)) * .03), lambda q: vang(loc(nhieu(.4, int(q.integers(99))), 150, 1200) * np.exp(-T(.4) / .06), 1.2, -4) * .12, 6, 37)}
for k, f in NEN.items(): AM[k] = ((lambda f=f: vongkin(f())), 1, -27)
C = lambda *a: np.concatenate([st(x) if x.ndim == 1 else x for x in a]); LANG = lambda d: np.zeros(int(d * SR))
H = {23: lambda: bat(), 24: lambda: ghep(.3, (bat(), 0), (bat(480, 1300), .11, .9)), 25: lambda: ghep(.7, *[(bat(300 + 90 * i, 800 + 190 * i, .08), .02 + i * .062 + (i % 2) * .012, .8, (i % 3 - 1) * .6) for i in range(8)]),
 26: lambda: moi(110., .4), 27: lambda: ghep(1.5, (moi(82., 1.3, 400., 2400., 500.), 0), (moi(82., .7, 700., 1800., 500.), .42, .5), (moi(82., .5, 700., 1500., 500.), .78, .3)),
 28: lambda: (lambda x: np.stack([x * np.linspace(.35, 1, len(x)), x * np.linspace(1, .12, len(x))], 1))(gio(.38, (500, 2400, 900))), 29: lambda: (lambda x: np.stack([x * np.linspace(1, .12, len(x)), x * np.linspace(.35, 1, len(x))], 1))(gio(.38, (700, 3000, 1100), s=6)),
 30: lambda: (lambda x, t: np.stack([x * (1 + np.sin(t * 34)) / 2, x * (1 - np.sin(t * 34)) / 2], 1))(gio(.85, (400, 1500, 700, 2600, 600), s=8), T(.85)), 31: lambda: loc(nhieu(.3, 3), 60, 420) * np.exp(-T(.3) / .045) * 2 + np.sin(pha(truot(.3, 130, 60))) * np.exp(-T(.3) / .07), 32: lambda: ghep(.4, (mo(240., .25), 0), (mo(330., .2), .012, .6), (trong(120, .3, .2), 0, .5)),
 33: lambda: sum(a * np.sin(2 * np.pi * f * T(.9)) * np.exp(-T(.9) / r) for f, a, r in [(412, 1, .16), (731, .8, .22), (1243, .6, .2), (1987, .4, .12), (3120, .3, .06)]), 34: lambda: sum(np.sin(pha(truot(.7, 180 * k, 130 * k) * (1 + .1 * np.sin(2 * np.pi * 17 * T(.7))))) / k for k in (1, 2, 3, 4)) * np.exp(-T(.7) / .3) * np.minimum(1, T(.7) / .01),
 35: lambda: ghep(.55, (gio(.22, (500, 3600), 2.2, 4, np.linspace(0, 1, int(.22 * SR)) ** 2), 0, .8), (mo(520., .2), .215, 1.3), (sum(np.sin(2 * np.pi * f * T(.3)) * np.exp(-T(.3) / .05) for f in (880, 1490, 2230)), .218, .4)), 36: lambda: ghep(.5, (moi(147., .16, 1800., 700., 400.), 0, .7), (bat(1100, 300, .12), .1, 1.2), (gio(.24, (2600, 600), 2, 5), .13, .5)),
 37: lambda: ghep(.75, *[(mo(1500 + 26 * i, .03), .02 + .62 * (i / 34) ** .82, .5 + .02 * i) for i in range(35)], (loc(nhieu(.66, 6), 2500, 9000) * np.linspace(.1, .5, int(.66 * SR)), .02, .3)), 38: lambda: vang(bungngon(), .35, -13), 39: lambda: vang(ghep(1.2, *[(chuong(hz(m), .7), i * .045, .5, (i % 3 - 1) * .6) for i, m in enumerate([74, 76, 78, 81, 83, 86, 88, 90, 93])], (gio(.5, (1500, 7000), 1.5, 7), 0, .3)), .9, -10),
 40: lambda: ghep(.6, (bat(500, 900, .1), 0), (bat(530, 960, .1), .09, 1, -.8), (bat(530, 960, .1), .1, 1, .8), (moi(196., .3, 900., 2000., 900.), .12, .5)), 41: lambda: np.sin(pha(truot(.5, 420, 700, 1500, 2600) * (1 + .03 * np.sin(2 * np.pi * 22 * T(.5))))) * bao(.5, .01) + .3 * sao(2600., .5), 42: lambda: sum(np.sin(pha(truot(.6, 1500, 700, 260, 150)) * k) / k for k in (1, 2, 3)) * bao(.6, .01) + .6 * np.pad(trong(80, .3, .3), (int(.3 * SR), 0)),
 43: lambda: ghep(1.1, *[(mo(260 - 14 * i + (i % 2) * 40, .16), .02 + i * .115 + .006 * i * i * .3, 1 - i * .08) for i in range(8)]), 44: lambda: loc(nhieu(.7, 11), 1200, 8000) * (.25 + np.abs(np.interp(T(.7), np.linspace(0, .7, 30), R(4).standard_normal(30)))) * bao(.7, .02), 45: lambda: loc(nhieu(.45, 12), 900, 9000) * (.3 + (R(5).random(int(.45 * SR)) > .985)[:] * 2.4) * np.linspace(.5, 1, int(.45 * SR)) * bao(.45, .004), 46: lambda: loc(nhieu(.6, 13), 700, 3800) * np.abs(np.sin(2 * np.pi * 4.6 * T(.6))) ** 1.4 * bao(.6, .02),
 47: lambda: ghep(1.3, (thu(.8, (170, 240, 150, 300), [(500, 900, 600), (1500, 2200, 1700)], .12), 0, .6), (mo(210., .25), .82, 1.2), (moi(98., .4), .86, .5)), 48: lambda: ghep(.25, (mo(1300., .06), 0), (mo(820., .1), .07, 1.1)), 49: lambda: vang(ghep(.5, (np.sin(2 * np.pi * 1318 * T(.4)) * bao(.4, .003, .1), 0), (np.sin(2 * np.pi * 1976 * T(.4)) * bao(.4, .003, .12), .07, .7)), .4, -14), 50: lambda: ghep(.95, *[(sao(f, .14, 0), t, g) for f, t, g in [(1174., 0, 1), (988., .24, .9), (784., .48, .7)]], (sao(660., .22, 0), .7, .45)),
 51: lambda: ghep(.6, *[(sum(np.sin(2 * np.pi * f * k * T(.17)) / k for k in (1, 3, 5)) * bao(.17, .004), t) for f, t in [(311., 0), (233., .23)]]), 52: lambda: loc(nhieu(.8, 14), 500, 7000) * (np.interp(T(.8), np.linspace(0, .8, 40), (R(6).random(40) > .4).astype(float))) * .8 + np.sin(pha(truot(.8, 1800, 1500, 300))) * bao(.8, .01) * .4, 53: lambda: ghep(1.6, *[(trung(hz(m), .3), i * .2, .8, np.sin(i) * .7) for i, m in enumerate([74, 78, 81, 86, 74, 78, 81, 86])]), 54: lambda: vang(ghep(1.3, (gio(.9, (300, 900, 4200, 1200), 1.5, 15), 0), (np.sin(pha(truot(.9, 220, 880, 440) * (1 + .02 * np.sin(2 * np.pi * 9 * T(.9))))) * np.hanning(int(.9 * SR)), 0, .5), (chuong(hz(86), .8), .75, .3)), 1, -8),
 55: lambda: ghep(.8, (np.sin(pha(truot(.7, 600, 2400))) * np.hanning(int(.7 * SR)) * (1 + np.sin(2 * np.pi * 30 * T(.7))) * .4, 0), (bat(1500, 2000, .06), .7, .8)), 56: lambda: ghep(1.5, *[(mo(2300 + 130 * (i % 4), .06), t, .9 * .86 ** i, (i % 3 - 1) * .5) for i, t in enumerate(np.cumsum([0, .3, .24, .19, .15, .11, .09, .07, .055, .045, .04, .03]))]), 57: lambda: ghep(.35, (bat(350, 1250, .1), 0), (mo(780., .12), .045, .8), (senh(.2), .05, .22)), 58: lambda: thu(.75, (392, 392, 350, 300), [(700, 500), (1500, 1100)], .03, e=bao(.75, .03)),
 59: lambda: loc(nhieu(.7, 16), 180, 1500) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 19 * T(.7) + 3 * np.sin(T(.7) * 9)))) * np.hanning(int(.7 * SR)) + .4 * thu(.7, (190, 230, 180), [(600, 800, 600)], .02), 60: lambda: ghep(.25, (bat(900, 2600, .05), 0), (loc(nhieu(.1, 17), 2500, 9000) * np.exp(-T(.1) / .012), .03, .5)), 61: lambda: vang(np.sin(pha(truot(.16, 480, 420, 1250))) * np.hanning(int(.16 * SR)), .6, -11), 62: lambda: loc(nhieu(.7, 18), 1800, 9500) * np.minimum(1, T(.7) / .015) * np.exp(-T(.7) / .2),
 63: lambda: ghep(.9, (tranh(hz(74), .5, .6), 0), (tranh(hz(73.35), .8, .3, 2), .3)), 64: lambda: ghep(2, *[(tranh(hz(m), .6, .35, 1.5), t) for m, t in [(69, 0), (67, .3), (65, .6)]], (moi(73., 1., 900., 500., 300.), .92), (trong(70, .5), .92, .7)), 65: lambda: vang(ghep(1.9, *[(tranh(hz(m), 1.2, .7), i * .085, .8, (i % 3 - 1) * .5) for i, m in enumerate([62, 66, 69, 74, 78, 81])], (trong(100, .4), .5, .8), (senh(), .5, .4), (chuong(hz(86), 1.2), .51, .35)), .7, -13),
 66: lambda: ghep(1.6, (gio(.7, (3000, 300), 1.8, 19, np.linspace(0, 1, int(.7 * SR)) ** 3), 0, .5), (mo(980., .1), .95, .35), (mo(860., .1), 1.35, .3)), 67: lambda: vang(ghep(2.2, *[(doitoc(nguoi(k), r), .05 * i, .8, p) for i, (k, r, p) in enumerate([('c3', 1, -.6), ('c3', .86, .6), ('o1', 1, 0), ('c3', 1.12, .2), ('o1', .9, -.3)])]), .8, -11),
 68: lambda: ghep(.62, *[(loc(nhieu(.09, 20 + i), 260, 2200) * np.exp(-T(.09) / .013) + .5 * mo(420 + 40 * i, .06)[:int(.06 * SR)].sum() * 0, i * .3, .9) for i in range(2)]), 69: lambda: ghep(.95, *[(loc(nhieu(.14, 30 + i), 90, 1100) * np.exp(-T(.14) / .024) * 1.5, i * .48) for i in range(2)]), 70: lambda: ghep(1.15, *[(loc(nhieu(.08, 40 + i), 220, 2600) * np.exp(-T(.08) / .012), i * .155, .8 + .2 * (i % 2), (i % 2 - .5) * .4) for i in range(7)]), 71: lambda: vang(votay(3), .3, -16), 72: lambda: vang(ghep(2.8, *[(votay(int(i) % 40 + 1), t, g, p) for i, t, g, p in zip(range(170), R(8).uniform(0, 2.5, 170), R(9).uniform(.3, 1, 170), R(10).uniform(-.9, .9, 170))]) * np.minimum(1, (2.8 - T(2.8)) / .9)[:, None], .8, -12),
 73: lambda: vang(ghep(2.6, *[(doitoc(nguoi(k), r), t, .8, p) for k, r, t, p in [('h1', 1, 0, -.5), ('h2', 1.05, .15, .5), ('h3', 1, .3, .1), ('h4', .95, .1, -.1), ('k4', 1.02, .5, .7)]]), .6, -14), 74: lambda: loc(nhieu(.45, 50), 1500, 7500) * np.interp(T(.45), [0, .1, .18, .3, .45], [0, 1, .25, .8, 0]), 75: lambda: thu(.6, (210, 260, 230, 290), [(700, 900, 760), (1700, 2100, 1800)], .5, 51) * (.6 + .4 * np.sin(2 * np.pi * 27 * T(.6))), 77: lambda: loc(nhieu(2.4, 52), 2600, 11000) * (.35 + (R(11).random(int(2.4 * SR)) > .9985) * 2.2) * bao(2.4, .06),
 78: lambda: st(np.zeros(int(1.7 * SR))) + nuoc(1.7, 53, 110, 700, 2400) * np.minimum(1, T(1.7) / .1)[:, None] * np.minimum(1, (1.7 - T(1.7)) / .2)[:, None] + st(loc(nhieu(1.7, 54), 900, 4000) * .06 * bao(1.7, .1)), 79: lambda: ghep(.7, (sum(np.sin(2 * np.pi * f * T(.6)) * np.exp(-T(.6) / r) for f, r in [(1980, .16), (3270, .1), (4890, .05)]), 0), (sum(np.sin(2 * np.pi * f * T(.4)) * np.exp(-T(.4) / r) for f, r in [(2210, .08), (3600, .05)]), .085, .5)),
 80: lambda: thu(.7, (520, 760, 740, 480), [(700, 1100, 1000, 600), (1900, 2300, 1700, 1200), (3400, 3600, 3300, 3000)], .02, e=np.interp(T(.7), [0, .06, .45, .7], [0, 1, .8, 0])), 81: lambda: ghep(.55, *[(thu(.13, (640, 820, 460), [(900, 1300, 700), (2100, 2500, 1900)], .25, 60 + i, np.exp(-T(.13) / .045) * np.minimum(1, T(.13) / .006)), i * .26, 1 - i * .1) for i in range(2)]), 82: lambda: ghep(.75, *[(thu(.17, (260, 230, 190), [(900, 800), (1550, 1450), (2700, 2500)], .12, 62 + i, np.minimum(1, T(.17) / .012) * np.minimum(1, (.17 - T(.17)) / .05)), t, g) for i, (t, g) in enumerate([(0, 1), (.24, .85), (.45, .7)])]),
 83: lambda: ghep(.9, *[(chim(R(70 + i)), i * .27, .9, (i - 1) * .4) for i in range(3)]), 84: lambda: ghep(1.25, *[(thu(d, (430, 520, 400) if i < 4 else (480, 900, 620), [(800, 1100, 800), (1900, 2300, 1900)], .1, 72 + i, np.hanning(int(d * SR)) ** .6), t, 1 if i > 3 else .7) for i, (t, d) in enumerate([(0, .09), (.17, .09), (.33, .09), (.48, .1), (.66, .5)])]), 85: lambda: ghep(.95, *[(thu(d, (330, 470, 380), [(750, 1050, 800), (1350, 1700, 1400), (2600, 2800, 2600)], .1, 80 + i, np.minimum(1, T(d) / .02) * np.minimum(1, (d - T(d)) / .06)), t) for i, (t, d) in enumerate([(0, .26), (.36, .34)])]), 86: lambda: vang(thu(1.2, (74, 96, 82, 62), [(260, 420, 300), (700, 950, 700)], .35, 90) * (.7 + .3 * np.sin(2 * np.pi * 26 * T(1.2))), .5, -14)}
def xung(d, f, C, q=.012, s=1, xop=.3):  # xung giật-trượt qua hộp cộng hưởng: bản lề, khóa kéo, cổ họng gà
    f = np.interp(T(d), np.linspace(0, d, len(f)), f); p = np.cumsum(f) / SR; i = np.where(np.diff(np.floor(p)) > 0)[0]; x = np.zeros(int(d * SR)); r = R(s); x[i] = r.uniform(.6, 1.2, len(i)); t = T(q * 6); h = sum(a * np.sin(2 * np.pi * c * t + k) for k, (c, a) in enumerate(C)) * np.exp(-t / q); y = fftconvolve(x, h)[:len(x)]; return y + xop * fftconvolve(x * r.standard_normal(len(x)), loc(nhieu(.02, s), 1500, 9000) * np.exp(-T(.02) / .005))[:len(x)] * .5
def chan(s, t1, xoat=.06): d = .24; t = T(d); return np.sin(pha(truot(d, t1 * 1.5, t1 * .7))) * np.exp(-t / .022) + .5 * loc(nhieu(d, s), 250, 1400) * np.exp(-t / .012) + xoat * loc(nhieu(d, s + 5), 1200, 6000) * np.exp(-((t - .06) / .03) ** 2) * .35
def reo(d, s=1): return np.stack([loc(nhieu(d, s + c), 450, 2600) * (1 + .5 * np.interp(T(d), np.linspace(0, d, int(d * 5) + 2), R(s + c).standard_normal(int(d * 5) + 2))).clip(.1, 2.4) for c in (0, 1)], 1)
H[37] = lambda: xung(.62, (70, 120, 190, 240), [(2600, 1), (4100, .8), (6200, .5)], .003, 3, 1.2) * bao(.62, .02) + .25 * loc(nhieu(.62, 6), 3000, 10000) * np.linspace(.2, 1, int(.62 * SR)) * bao(.62, .02)
H[47] = lambda: ghep(1.5, (xung(1.05, (34, 60, 44, 92, 70, 38), [(640, 1), (1130, .8), (1980, .6), (2900, .3)], .010, 5, .15) * bao(1.05, .05), 0, .7), (mo(210., .25), 1.08, 1.1), (moi(98., .35), 1.12, .4))
H[68] = lambda: ghep(1.1, *[(chan(20 + i, 190), i * .33, .9, (i % 2 - .5) * .3) for i in range(3)])
H[69] = lambda: ghep(1.7, *[(chan(30 + i, 85, .05), i * .56, 1, (i % 2 - .5) * .3) for i in range(3)])
H[70] = lambda: ghep(1.5, *[(chan(40 + i, 140, .08), i * .19, .9, (i % 2 - .5) * .4) for i in range(7)])
H[72] = lambda: vang(ghep(3.4, *[(loc(nhieu(.06, int(i)), a, a * 2.6) * np.exp(-T(.06) / .007), t, g, p) for i, t, g, p, a in zip(range(1100), R(8).uniform(0, 3.3, 1100), R(9).uniform(.2, 1, 1100), R(10).uniform(-1, 1, 1100), R(11).uniform(700, 2200, 1100))]) * (np.minimum(1, T(3.4) / .15) * np.minimum(1, (3.4 - T(3.4)) / 1.1))[:, None], .7, -14)
H[78] = lambda: (nuoc(2., 53, 420, 380, 1300) * 1.4 + np.stack([loc(nhieu(2., 54 + c), 500, 3200) for c in (0, 1)], 1) * .22) * (np.minimum(1, T(2.) / .12) * np.minimum(1, (2. - T(2.)) / .25))[:, None]
H[84] = lambda: ghep(1.5, *[(xung(d, fr, [(980, 1), (1900, .9), (3100, .5), (4300, .3)], .0035, 72 + i, .5) * np.hanning(int(d * SR)) ** .5, t, g) for i, (t, d, g, fr) in enumerate([(0, .1, .7, (330, 420, 300)), (.2, .1, .75, (330, 430, 300)), (.39, .1, .8, (340, 440, 310)), (.57, .1, .85, (350, 460, 320)), (.76, .6, 1.1, (430, 690, 820, 700, 460))])])
H[85] = lambda: ghep(1.1, *[(xung(d, (300, 470, 520, 430, 350), [(820, .8), (1450, 1), (2700, .8), (3900, .4)], .004, 80 + i, .7) * np.minimum(1, T(d) / .015) * np.minimum(1, (d - T(d)) / .05), t) for i, (t, d) in enumerate([(0, .3), (.42, .42)])])
def thuthat(ten, dai, cao=1., lap=None):  # tiếng thu thật CC0 ở thu/ (nguồn ghi trong thu.json)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(G / f'thu/{ten}.ogg'), '-af', f'asetrate={int(SR * cao)},aresample={SR}', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout; x = np.frombuffer(r, np.float32).reshape(-1, 2).astype(float); i = max(0, int(np.argmax(np.abs(x).max(1) > np.abs(x).max() * .08)) - 480); x = x[i:i + int(dai * SR)].copy(); m = min(len(x) // 3, int(.12 * SR)); x[-m:] *= np.linspace(1, 0, m)[:, None]; return x
H[37] = lambda: thuthat('TT-115-1', 1.2)
H[56] = lambda: thuthat('TT-062-1', 1.4, .8)
H[68] = lambda: thuthat('TT-110-1', 1.6, 1.22)
H[69] = lambda: thuthat('TT-110-2', 2.0, .95)
H[70] = lambda: thuthat('TT-113-1', 2.0, 1.08)
H[78] = lambda: thuthat('TT-117-1', 2.6)
for k, f in H.items(): AM[k] = (f, 0, -16)
AM[76] = (lambda: vongkin(st(sum(np.sin(2 * np.pi * f * T(6.5)) * a for f, a in [(98, .4), (196, .2)])) * .3 + nen(6.5, 180, 1600, 5, 0) * .35 * (1 + .45 * np.sin(2 * np.pi * 5 * T(6.5)))[:, None], .5), 1, -24)
# ---------- 10 bản nhạc: ngũ cung, mỗi ô 1 số = bậc thang âm, '.' ngân, '-' nghỉ, mỗi ô là nửa phách ----------
BAC, NAM, OAN, DO = [0, 2, 4, 7, 9], [0, 3, 5, 7, 10], [0, 1, 5, 7, 8], [0, 2, 4, 6, 9]
note = lambda goc, th, b: goc + th[b % 5] + 12 * (b // 5)
def nhacbai(bpm, goc, th, cau, bass, be, lead, dem=None, dempat='', go={}, nhip=8, swing=.0, them=None, g=(1, .5, .6, .7)):
    o = 30 / bpm; n = nhip * len(cau); d = n * o; b = np.zeros((int(round(d * SR)), 2)); at = lambda i: (i + (swing if i % 2 else 0)) * o
    for c, s in enumerate(cau):
        q = s.split(); assert len(q) == nhip, (c, len(q), s)
        for i, x in enumerate(q):
            if x in '.-': continue
            k = 1
            while i + k < nhip and q[i + k] == '.': k += 1
            for z in x.split('+'): dat(b, lead(hz(note(goc, th, int(z))), k * o, c), at(c * nhip + i), g[0], .12 * np.sin(c + i), True)
        r = bass[c % len(bass)]
        for i, x in enumerate(be):
            if x != '-': dat(b, tram(hz(note(goc - 24, th, r + {'0': 0, '3': 3, '5': 5, '1': 1, '2': 2}[x])), o * 1.7), at(c * nhip + i), g[3], 0, True)
        if dem:
            for i, x in enumerate(dempat):
                if x != '-': dat(b, dem(hz(note(goc - 12 if x.isdigit() else goc, th, r + int(x, 36) % 10)), o * 2, c), at(c * nhip + i), g[1], -.35 if i % 2 else .35, True)
        for (f, p), pat in go.items():
            for i, x in enumerate(pat):
                if x != '-': dat(b, f(c * nhip + i), at(c * nhip + i), g[2] * {'x': 1, 'o': .5, '.': .25}[x], p, True)
    if them: them(b, d, o)
    return st(b)
huyt = lambda f, d: (lambda t: np.sin(pha(f * (1 + .012 * np.sin(2 * np.pi * 6.2 * t)) * (1 - .1 * np.exp(-t / .03)))) * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .03).clip(0))(T(d))
Lt = lambda f, d, c: tranh(round(f, 3), max(.5, round(d + .5, 2)), .62, 1 if d > .4 else 0); Lr = lambda f, d, c: trung(round(f, 3), .6, .5); Ls = lambda f, d, c: sao(round(f, 3), round(max(.12, d * .94), 3)) * .8; Lc = lambda f, d, c: chuong(round(f, 3), 1.6) * .8
MO, MO2, TR, TC, SE, VT, BN, CH = (lambda i: mo(720.)), (lambda i: mo(980.)), (lambda i: trong(96)), (lambda i: trong(190, .25, .7) * .7), (lambda i: senh() * .4), (lambda i: votay(i % 9 + 1) * .9), (lambda i: bungngon()), (lambda i: chen(R(i % 5)) * .5)
MM = lambda i: moi(73.4 if i % 16 < 8 else 98., .32, 500., 1900., 600.) * .55
def hoa(*L): return lambda f, d, c: sum((np.pad(x, (0, max(0, m - len(x)))) for x in [l(f, d, c) for l in L] for m in [max(len(l(f, d, c)) for l in L)]), 0)
N10 = {
87: lambda: nhacbai(118, 74, BAC, ['0 2 3 . 5 3 2 .', '3 5 6 5 3 . - -', '0 2 3 . 5 3 2 0', '1 . 2 1 0 . - -', '0 2 3 . 5 3 2 .', '3 5 7 . 6 5 3 .', '5 . 3 5 2 . 1 2', '0 . - 0 5 . - -', '7 . 6 5 6 . 5 3', '5 . 3 2 3 . - -', '7 . 6 5 6 . 5 3', '2 3 5 3 2 . - -', '0 2 3 . 5 3 2 .', '3 5 7 . 6 5 3 .', '5 5 3 5 2 2 1 2', '0 - 5 - 0 . - -'], [0, 0, 0, 1, 0, 3, 1, 0, 3, 0, 3, 1, 0, 3, 1, 0], '0--30-3-', Lt, Lr, '-3-5-3-5', {(MM, 0): 'x---o---', (MO, -.4): '--x---x-', (MO2, .4): '-.-o-.-o', (SE, .2): '---x---x', (TR, 0): 'x---o---'}, swing=.12),
88: lambda: nhacbai(126, 69, NAM, ['0 0 1 0 2 0 1 0'] * 4 + ['1 1 2 1 3 1 2 1'] * 4 + ['2 2 3 2 5 2 3 2'] * 4 + ['3 5 3 6 3 5 3 7', '3 5 3 6 3 5 3 7', '5 6 7 6 5 6 7 8', '7 . . . - - - -'], [0] * 4 + [1] * 4 + [2] * 4 + [3, 3, 4, 3], '0-0-0-0-', Lr, None, '', {(MO, .3): 'x-x-x-x-', (MO2, -.5): '-o-o-oxo', (TR, 0): 'x-----x-', (MM, .1): '----x---'}, them=lambda b, d, o: [dat(b, sao(hz(81 + i), o * 7.5, 0) * .35, (4 * i + 4) * 8 * o - 8 * o * 1, .6, .3) for i in range(1, 4)]),
89: lambda: nhacbai(132, 74, BAC, ['0 . 3 3 5 . 3 .', '6 5 3 5 7 . - -', '7 6 5 3 5 3 2 1', '0 - 0 0 5 . - -'], [0, 3, 1, 0], '0-3-0-3-', Ls, Lt, '3-5-3-5-', {(TC, 0): 'x--xx-x-', (VT, .3): '--x---x-', (MO, -.4): 'x-x-x-xx'}),
90: lambda: nhacbai(110, 67, BAC, ['3 . . 5 3 . 2 .', '1 . 2 . 0 . - -', '3 . . 5 6 . 5 .', '3 . . . - - 2 3', '5 . . 6 7 . 6 5', '3 . 5 . 2 . - -', '1 . 2 3 2 . 1 .', '0 . . . - - - -', '7 . 6 . 5 . 6 5', '3 . . . 2 . 3 .', '5 . 3 . 2 . 1 2', '3 . . . - - - -', '3 . . 5 3 . 2 .', '1 . 2 3 5 . 3 .', '2 . 1 2 0 . 1 .', '0 . . . - - - -'], [0, 1, 0, 3, 3, 1, 1, 0, 3, 0, 1, 3, 0, 3, 1, 0], '0--3-0--', hoa(Lr, lambda f, d, c: huyt(round(f * 2, 3), round(max(.12, d * .8), 3)) * .5), Lt, '-3-5--3-', {(MO, .4): 'x--o-x-o', (BN, -.5): '--x---x-', (TR, 0): 'x--x----', (MM, .1): '------o-'}, swing=.24, g=(1, .5, .6, .9)),
91: lambda: nhacbai(112, 64, NAM, ['0 - - 0 2 - 3 -', '- 5 . 3 - 2 0 -', '0 - - 0 2 - 3 -', '5 - 6 - 5 . - -', '7 - 6 5 - 3 5 -', '- 3 2 - 0 . - -', '0 - 2 - 3 - 2 0', '- - 5 - 0 . - -'] * 2, [0, 0, 0, 3, 3, 1, 0, 0], '0--0-23-', Lt, None, '', {(BN, .3): '--x---x-', (TR, 0): 'x---x---', (MM, -.2): '-----x-o', (SE, .4): 'o-o-o-o-'}, swing=.22, g=(1, .5, .7, 1.1)),
92: lambda: nhacbai(122, 72, BAC, ['0 3 2 3 5 3 2 3', '1 3 2 3 1 . 0 .', '0 3 2 3 5 3 6 5', '3 2 1 2 3 . - -', '5 7 6 7 5 . 3 .', '5 7 6 5 3 . 2 .', '0 3 2 3 5 3 2 1', '0 . 0 0 0 . - -'] * 2, [0, 1, 0, 3, 3, 0, 1, 0], '0-3-0-3-', Lr, Lt, '--3---5-', {(CH, .5): 'x-o-x-oo', (CH, -.6): '-o-x-o-x', (MO, .1): '--x---x-', (TR, 0): 'x---x---'}),
93: lambda: nhacbai(172, 74, BAC, ['0 1 2 3 5 3 2 1', '0 1 2 3 5 6 7 5', '3 5 3 2 3 2 1 0', '1 2 1 0 1 2 3 1', '5 6 7 5 6 7 8 6', '7 6 5 3 5 3 2 3', '5 3 2 1 3 2 1 0', '0 - 5 - 0 - 5 7'] * 2, [0, 0, 3, 1, 3, 0, 1, 0], '0-3-0-3-', Lr, None, '', {(TC, .2): 'x-xxx-xx', (MO2, -.4): 'xoxoxoxo', (TR, 0): 'x---x---'}, them=lambda b, d, o: [dat(b, sao(hz(98 if i % 2 else 93), o * 1.8) * .5, (8 * i + 6) * o, .7, .5) for i in range(1, 16, 2)]),
94: lambda: nhacbai(134, 69, BAC, ['0 - 0 2 3 . 3 .', '5 . 3 5 6 . - -', '7 - 7 6 5 . 6 5', '3 . 2 . 3 . - -', '0 - 0 2 3 . 5 .', '6 . 7 . 8 . - -', '7 6 5 3 5 3 2 1', '0 . 5 . 0 . - -'] * 2, [0, 3, 3, 0, 0, 3, 1, 0], '0-0-3-0-', hoa(Lt, lambda f, d, c: Ls(f * 2, d, c) * .35), None, '', {(TR, 0): 'x-o-x-oo', (TC, .3): '--x---x-', (VT, -.3): '--x---x-', (SE, .5): 'x-x-x-x-'}),
95: lambda: nhacbai(96, 74, DO, ['0 . 2 . 4 .', '5 . . . 4 .', '6 . 5 . 4 .', '2 . . . - -', '4 . 5 . 7 .', '9 . . . 7 .', '6 . 4 . 2 .', '5 . . . - -', '7 . 6 . 5 .', '4 . . . 2 .', '5 . 4 . 2 .', '1 . . . - -', '0 . 2 . 4 .', '5 . 7 . 9 .', '7 . 5 . 2 .', '5 . . . - -'], [0, 0, 1, 3, 0, 2, 1, 0], '0-----', Lc, Lt, '-3-5-3', {(MO2, .5): '--.-.-', (SE, -.4): '----.-'}, nhip=6, g=(1, .5, .5, .7), them=lambda b, d, o: [dat(b, tranh(round(hz(note(62, DO, k)), 3), 1.3, .7), (i * 24 + 18) * o + k * .045, .35, k / 9 - .5) for i in range(4) for k in range(10)]),
96: lambda: nhacbai(88, 69, OAN, ['0 . . . 2 . . .', '3 . . . . . 2 .', '1 . . . 0 . . .', '- - - - 3 - 3 -', '5 . . . 6 . . .', '7 . . . . . 6 .', '5 . 3 . 2 . 1 .', '0 - 5 - 0 - - -'] * 2, [0, 0, 1, 0, 3, 3, 1, 0], '0-0-0-0-', lambda f, d, c: (lambda t: np.sin(pha(f * (1 + .012 * np.sin(2 * np.pi * 5.8 * t)) * (1 + .12 * np.exp(-t / .05)))) * np.minimum(1, t / .06) * np.minimum(1, (d * 1.02 - t) / .08).clip(0))(T(d * 1.02)) * .8, Lc, '--3-----', {(TR, 0): 'x-----o-', (MO, .4): '---x---x', (MM, -.2): '----o---'}, g=(1, .3, .5, .9))}
for k, f in N10.items(): AM[k] = ((lambda f=f: vang(f(), .45, -17)[:0] if 0 else f()), 1, -18)
def do(y):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128=peak=true', '-f', 'null', '-'], input=y.astype(np.float32).tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', p)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', p)[-1])
def lam(k):
    f, vong, l = AM[k]; y = st(np.asarray(f(), float)); y = y - y.mean(0); y = y / np.abs(y).max() * .5; z = y if len(y) > SR * 1 else np.concatenate([y] * (int(SR * 1 / len(y)) + 1)); I, _ = do(z if vong or len(y) > SR else z); y = y * db(np.clip(l - I, -40, 40)); pk = np.abs(y).max(); tran = .8
    if pk > tran:
        if vong and l > -20: y = np.where(np.abs(y) > .55, np.sign(y) * (.55 + .25 * np.tanh((np.abs(y) - .55) / .25)), y)
        else: y = y * tran / pk
    if not vong: n = int(.004 * SR); y[-n:] *= np.linspace(1, 0, n)[:, None]
    ra = G / f'tep/BAT-{k:03}.ogg'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libvorbis', '-q:a', '5', str(ra)], input=y.astype(np.float32).tobytes(), check=True); I, P = do(y)
    X = np.abs(np.fft.rfft(y.mean(1))) ** 2; fr = np.fft.rfftfreq(len(y), 1 / SR); noi = float(np.abs(y[0] - y[-1]).max()) if vong else None
    return dict(giay=round(len(y) / SR, 2), lufs=round(I, 1) if np.isfinite(I) and len(y) > SR * .4 else None, dinh=round(P, 1), sang_hz=int((X * fr).sum() / X.sum()), vong=bool(vong), noi=None if noi is None else round(noi, 4), dau_lang=round(float(np.argmax(np.abs(y).max(1) > np.abs(y).max() * .05)) / SR, 3))
if __name__ == '__main__':
    f = G / 'do-am.json'; D = json.loads(f.read_text('utf8')) if f.exists() else {}; ten = {int(a['ma'][4:]): a['ten'] for a in json.loads((G.parent / 'danh-muc.json').read_text('utf8')) if a['ma'].startswith('BAT')}; loi = 0
    for k in [int(a) for a in sys.argv[1:]] or sorted(AM):
        try: D[f'BAT-{k:03}'] = {'ten': ten[k], **lam(k)}
        except Exception as e: loi += 1; print(k, ten[k], 'LỖI', type(e).__name__, str(e)[:160])
    f.write_text(json.dumps(D, ensure_ascii=False, indent=0), 'utf8'); print(len(AM), 'mã, lỗi', loi, '| thiếu', [k for k in range(1, 97) if k not in AM])
