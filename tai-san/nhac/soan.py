"""Bộ nhạc riêng của Bông: tự soạn, tự phối, tự tạo tiếng nhạc cụ bằng công thức. Không dùng bản thu, mẫu nhạc hay bài có sẵn của ai.
  python3 soan.py                 làm đủ bộ          python3 soan.py 1 12 45        làm vài bài
  python3 soan.py nen 12 <ra.wav>  bản nhẹ bỏ giai điệu, để dưới lời đọc
Mỗi bài: mở – chính – chính (dày hơn) – phụ – nghỉ gõ – cao trào – vòng lại, nối vòng không hở. Bảng bài ở BAI cuối file."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
G = Path(__file__).resolve().parent; sys.path.insert(0, str(G.parent / 'am'))
import importlib.util as _u
_s = _u.spec_from_file_location('lam_am', G.parent / 'am/lam-am.py'); A = _u.module_from_spec(_s); _s.loader.exec_module(A)
from scipy.signal import fftconvolve
SR, T, R, hz, db, loc, nhieu, pha, truot, dat, nho, st = A.SR, A.T, A.R, A.hz, A.db, A.loc, A.nhieu, A.pha, A.truot, A.dat, A.nho, A.st
env = lambda t, d, a, r: np.minimum(1, t / a) * np.clip((d - t) / r, 0, 1)
def hai(f, t, w, vib=0., rv=5.6, tre=.12):  # cộng họa âm, chặn trên 15 kHz
    p = pha(f * (1 + vib * np.sin(2 * np.pi * rv * t) * np.clip((t - tre) / .15, 0, 1))) if vib else 2 * np.pi * f * t
    return sum(a * np.sin((k + 1) * p + k * .7) for k, a in enumerate(w) if a and f * (k + 1) < 15000)
# ---- nhạc cụ thêm ----
@nho
def uke(f, d=.6): return A.tranh(f, max(.45, d), .28) * np.exp(-T(max(.45, d))[:int(max(.45, d) * SR)] / .32)
@nho
def nguyet(f, d=.7): x = A.tranh(f, max(.5, d), .85); return x * np.exp(-np.arange(len(x)) / SR / .38) + .12 * loc(x, 1800, 5200)
@nho
def gay(f, d=.3): t = T(.42); return hai(f, t, [1, .55, .32, .2, .1, .06]) * np.exp(-t / .085) * np.minimum(1, t / .002) + .18 * loc(nhieu(.42, 7), 500, 3000) * np.exp(-t / .006)
@nho
def ken(f, d): t = T(d); x = hai(f, t, [1 / (k + 1) ** .55 for k in range(22)], .012); return (loc(x, 650, 1500) * 1.3 + loc(x, 2300, 3600) * .7 + x * .12) * env(t, d, .015, .04) * .8
@nho
def vuong(f, d): t = T(d); return hai(f, t, [np.sin(np.pi * k * .25) / k for k in range(1, 26)], .006) * env(t, d, .003, .03) * (.55 + .45 * np.exp(-t / .1))
@nho
def dong(f, d):
    t = T(d); e = env(t, d, .03, .07); b = np.minimum(1, t / .07) * (.6 + .4 * np.exp(-t / .25)); return sum(np.sin((k + 1) * 2 * np.pi * f * t * 1 + k) * b ** (1 + k * .5) / (k + 1) ** .8 for k in range(12) if f * (k + 1) < 12000) * e * .6
@nho
def xep(f, d): t = T(d); return (hai(f * 1.003, t, [1, .7, .6, .35, .3, .2, .15, .1]) + hai(f * .997, t, [1, .7, .6, .35, .3, .2, .15, .1])) * .4 * env(t, d, .03, .05) * (1 + .1 * np.sin(2 * np.pi * 6 * t))
@nho
def dochoi(f, d=.9): t = T(1.1); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / r) for k, a, r in [(1, 1, .34), (2.76, .35, .12), (5.4, .2, .05), (8.9, .08, .03)]) * np.minimum(1, t / .001)
@nho
def bau(f, d): d = max(.35, d); t = T(d); g = 1 - .16 * np.exp(-t / .045); return (np.sin(pha(f * g * (1 + .013 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - .15) / .2, 0, 1)))) + .22 * np.sin(2 * pha(f * g))) * np.exp(-t / (.35 + d * .5)) * env(t, d, .004, .06)
@nho
def ma(f, d): t = T(d * 1.03); return np.sin(pha(f * (1 + .013 * np.sin(2 * np.pi * 5.8 * t)) * (1 + .1 * np.exp(-t / .05)))) * env(t, d * 1.03, .05, .07)
@nho
def huyt(f, d): f = f * 2 if f < 700 else f; t = T(d); return (np.sin(pha(f * (1 + .011 * np.sin(2 * np.pi * 6.1 * t)) * (1 - .09 * np.exp(-t / .03)))) + .06 * loc(nhieu(d, 8), f * .8, min(20000, f * 1.6))) * env(t, d, .02, .04) * .8
@nho
def dem(f, d): t = T(d); return (hai(f, t, [1, .3, .12]) + hai(f * 1.004, t, [1, .3, .1])) * .4 * env(t, d, .12, .18)
@nho
def tuba(f, d=.4): t = T(d); return hai(f, t, [1, .8, .5, .3, .18, .1, .06]) * env(t, d, .012, .05) * (.55 + .45 * np.exp(-t / .12)) * .7
@nho
def bamvi(f, d=.35): t = T(d); return np.tanh(1.6 * hai(f, t, [1, .5, .34, .2, .15])) * env(t, d, .004, .04) * .55
@nho
def piano(f, d):  # dương cầm: họa âm hơi lệch, tắt nhanh dần theo bậc
    d = max(.25, d) + .25; t = T(d); y = 0
    for k in range(1, 14):
        fk = f * k * np.sqrt(1 + .0006 * k * k)
        if fk > 11000: break
        y = y + np.sin(2 * np.pi * fk * t + k) * np.exp(-t * (1.6 + .55 * k) * (f / 330) ** .4) / k ** 1.15
    return (y + .1 * loc(nhieu(d, 31), 300, 2600) * np.exp(-t / .008)) * np.minimum(1, t / .0015) * np.clip((d - t) / .12, 0, 1)
@nho
def clar(f, d): t = T(d); return hai(f, t, [1, .06, .62, .08, .34, .06, .2, .04, .1], .006) * env(t, d, .025, .05) * .75
@nho
def vi(f, d):  # vĩ cầm: vuốt vào nốt, rung chậm
    t = T(d); x = hai(f * (1 - .02 * np.exp(-t / .05)), t, [1 / (k + 1) ** .95 for k in range(20)], .009, 5.4, .1) if False else hai(f, t, [1 / (k + 1) ** .95 for k in range(20)], .009, 5.4, .1); return (loc(x, 250, 4200) + .5 * loc(x, 900, 1500)) * env(t, d, .07, .09) * .6
@nho
def dayd(f, d): t = T(d); return sum(hai(f * u, t, [1 / (k + 1) ** 1.25 for k in range(12)], .005, 4.6 + j * .5, 0) for j, u in enumerate((.996, 1, 1.0045))) * .3 * env(t, d, .16, .22)
@nho
def dan_ong(f, d): t = T(d); return (np.sin(2 * np.pi * f * t) + .6 * np.sin(4 * np.pi * f * t) + .35 * np.sin(6 * np.pi * f * t) + .25 * np.sin(8 * np.pi * f * t)) * env(t, d, .008, .03) * (1 + .14 * np.sin(2 * np.pi * 6.3 * t)) * .5
@nho
def chai(k): t = T((.12, .3)[k]); return loc(nhieu(len(t) / SR, 40 + k), 1800, 9000)[:len(t)] * (np.sin(np.pi * np.minimum(1, t / t[-1])) ** (1.2, .6)[k]) * .7
@nho
def ride(): t = T(.5); return (sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate((3170, 4230, 5310, 6670, 8120))) * .16 * np.exp(-t / .14) + .4 * loc(nhieu(.5, 44), 5500, None) * np.exp(-t / .05))
@nho
def snare(d=.18): t = T(d); return .7 * np.sin(2 * np.pi * 195 * t) * np.exp(-t / .03) + loc(nhieu(d, 45), 1200, 8500) * np.exp(-t / .055)
@nho
def lac_(): t = T(.09); return loc(nhieu(.09, 46), 5000, 13000) * np.sin(np.pi * t / .09) ** 2
r3 = lambda f, d: (round(float(f), 2), round(float(d), 2))
LE = {'tranh': lambda f, d: A.tranh(r3(f, d)[0], max(.6, round(d + .5, 2)), .62, 1 if d > .35 else 0), 'trung': lambda f, d: A.trung(r3(f, d)[0], .6, .5), 'sao': lambda f, d: A.sao(*r3(f, max(.1, d * .93))) * .75, 'chuong': lambda f, d: A.chuong(r3(f, d)[0], 1.5) * .8, 'ken': lambda f, d: ken(*r3(f, max(.09, d * .85))), 'vuong': lambda f, d: vuong(*r3(f, max(.07, d * .8))), 'dong': lambda f, d: dong(*r3(f, max(.1, d * .85))), 'xep': lambda f, d: xep(*r3(f, max(.12, d * .95))), 'dochoi': lambda f, d: dochoi(r3(f, d)[0]), 'bau': lambda f, d: bau(*r3(f, d * 1.1)), 'ma': lambda f, d: ma(*r3(f, d)) * .8, 'huyt': lambda f, d: huyt(*r3(f, max(.1, d * .92))) * .7, 'gay': lambda f, d: gay(r3(f, d)[0]), 'nguyet': lambda f, d: nguyet(*r3(f, d + .3)), 'uke': lambda f, d: uke(*r3(f, d + .2)), 'piano': lambda f, d: piano(*r3(f, d)), 'clar': lambda f, d: clar(*r3(f, max(.09, d * .9))), 'vi': lambda f, d: vi(*r3(f, max(.16, d * 1.02))), 'day': lambda f, d: dayd(*r3(f, d)), 'ong': lambda f, d: dan_ong(*r3(f, max(.09, d * .85))), 'moi': lambda f, d: A.moi(round(f / 4, 1), round(max(.25, d), 2)) * .7}
MUC = dict(tranh=1, trung=1., sao=.7, chuong=.62, ken=.62, vuong=.5, dong=.6, xep=.62, dochoi=.8, bau=.95, ma=.62, huyt=.52, gay=1., nguyet=.95, uke=1., moi=.6, piano=.95, clar=.72, vi=.72, day=.5, ong=.5)
BT = {'piano': lambda f, d: piano(f, d) * .9, 'tuba': tuba, 'tram': lambda f, d: A.tram(f, max(.25, d)), 'vi': bamvi, 'gay': lambda f, d: gay(f) * 1.2, 'dan': lambda f, d: A.tranh(f, max(.5, d + .3), .3) * 1.2}
TH = dict(truong=[0, 2, 4, 5, 7, 9, 11], thu=[0, 2, 3, 5, 7, 8, 10], dori=[0, 2, 3, 5, 7, 9, 10], lydi=[0, 2, 4, 6, 7, 9, 11], oan=[0, 1, 4, 5, 7, 8, 11], mixo=[0, 2, 4, 5, 7, 9, 10])
NGU = dict(truong=(0, 1, 2, 4, 5), mixo=(0, 1, 2, 4, 5), lydi=(0, 1, 2, 3, 4, 5, 6), thu=(0, 2, 3, 4, 6), dori=(0, 2, 3, 4, 6, 5), oan=(0, 1, 2, 4, 5))
RY = {'thua': [[(0, 6), (6, 2), (8, 8)], [(0, 4), (4, 4), (8, 8)], [(0, 8), (8, 4), (12, 4)]], 'vua': [[(0, 4), (4, 2), (6, 2), (8, 4), (12, 4)], [(0, 3), (3, 3), (6, 2), (8, 4), (12, 2), (14, 2)], [(0, 2), (2, 2), (4, 4), (8, 2), (10, 2), (12, 4)], [(0, 6), (6, 2), (8, 2), (10, 2), (12, 4)]], 'day': [[(i * 2, 2) for i in range(8)], [(0, 2), (2, 1), (3, 1), (4, 2), (6, 2), (8, 2), (10, 1), (11, 1), (12, 4)], [(0, 1), (1, 1), (2, 2), (4, 1), (5, 1), (6, 2), (8, 2), (10, 2), (12, 2), (14, 2)]], 'nghich': [[(0, 2), (6, 2), (8, 2), (14, 2)], [(2, 2), (4, 2), (10, 2), (12, 3)], [(0, 1), (2, 1), (6, 2), (10, 1), (12, 3)], [(0, 2), (3, 2), (6, 2), (12, 2)]]}
CAD = [[(0, 4), (4, 4), (8, 6)], [(0, 2), (2, 2), (4, 4), (8, 5)], [(0, 3), (3, 3), (6, 7)]]
BONG = ([(0, 3), (3, 3), (6, 2), (8, 4), (12, 4)], [0, 2, 3, 2, 1])  # câu nhạc nhận diện của Bông
GO = {  # bộ gõ 16 bước: x mạnh, o vừa, . nhẹ
 'nhay': {('TR', 0): 'x-------x-------', ('MO', .3): '----x-------x---', ('MO2', -.4): '--o---o---o---oo', ('SE', .2): 'o---.---o---.---'}, 'ruoc': {('TR', 0): 'x-------x-------', ('TC', .1): '----x--.----x-..', ('SE', .3): '--o---o---o---o-'},
 'lac': {('TR', 0): 'x-----x-x-------', ('BN', .3): '----x-------x---', ('SE', -.3): 'o-.-o-.-o-.-o-.-', ('MO', -.4): '---o------o-----'}, 'ron': {('MO', .3): 'x-------o-------', ('MO2', -.3): '------o-------o-', ('BN', .1): '------------x---'},
 'duoi': {('TR', 0): 'x---x---x---x---', ('TC', .1): '--x---x---x---x-', ('MO2', -.4): 'x.o.x.o.x.o.x.oo', ('SE', .4): 'o---o---o---o---'}, 'bat': {('CH', .5): 'x---o--x--o-x---', ('CH2', -.6): '--o---x---o---xo', ('MO', .1): '----x-------x---', ('TR', 0): 'x-------x--o----'},
 'van': {('TR', 0): 'x-----------', ('SE', .3): '----o---o---', ('MO2', -.4): '--------.-.-'}, 'may': {('KB', 0): 'x---x---x---x---', ('CL', .1): '----x-------x---', ('HH', -.2): '--o---o---o---oo'},
 'hoi': {('TR', 0): 'x--x--x-x--x--x-', ('TC', .2): '--x---x---x-x-x-', ('VT', -.3): '----x-------x---', ('SE', .4): 'x-o-x-o-x-o-x-o-'}, 'em': {('SE', .3): '--------.-------', ('MO', -.3): '----.-------.---'}, 'cho': {('TR', 0): 'x-------x--x----', ('CON', .2): '--o-xo--o-o-x-o-', ('SE', -.4): 'x---x---x---x---'}, 'choi': {('RI', .35): 'x---x-o-x---x-o-', ('BR', -.1): '----x-------x---', ('KB', 0): 'x-------o-------'}, 'stride': {('BR', 0): '----o-------o---'}, 'dieu': {('SN', .1): 'x-..x-..x-..x.xx', ('KB', 0): 'x-------x-------', ('RI', -.4): '--------------x-'}, 'rock': {('KB', 0): 'x-----x-x-------', ('SN', .05): '----x-------x---', ('HH', -.3): 'x-o-x-o-x-o-x-o-'}, 'lacnhe': {('LA', .35): 'o-.-o-.-o-.-o-.-', ('KB', 0): 'x-------o-------'}, 'bongo': {('CON', -.3): 'x-oox-o-x-oox-oo', ('LA', .4): '--o---o---o---o-'}, 'samba': {('KB', 0): 'x--xx--xx--xx--x', ('LA', .3): 'x.o.x.o.x.o.x.o.', ('CON', -.35): '----x-o-----x-oo', ('CH', .5): 'x--x---x--x-x---'}, 'tango': {('SN', .1): 'x---x---x-x-x---', ('KB', 0): 'x-------x-------'}, 'khong': {}, 'tim': {('TR', 0): 'x--o------------', ('MO', .4): '--------.-------'}}
@nho
def kb(): t = T(.22); return np.sin(pha(150 * np.exp(-t / .03) + 46)) * np.exp(-t / .07)
@nho
def cl(): t = T(.16); return loc(nhieu(.16, 12), 900, 6000) * np.exp(-t / .035)
@nho
def hh(): t = T(.05); return loc(nhieu(.05, 13), 7000, None) * np.exp(-t / .012)
@nho
def con(k): t = T(.25); f = (210, 285)[k]; return (np.sin(pha(f * (1 + .25 * np.exp(-t / .015)))) * np.exp(-t / .07) + .25 * loc(nhieu(.25, 14), 600, 3000) * np.exp(-t / .005))
TG = dict(TR=lambda i: A.trong(96), TC=lambda i: A.trong(190, .25, .7) * .6, MO=lambda i: A.mo(720.), MO2=lambda i: A.mo(980.) * .8, SE=lambda i: A.senh() * .32, VT=lambda i: A.votay(i % 9 + 1) * .8, BN=lambda i: A.bungngon() * .9, CH=lambda i: A.chuong(1568. if i % 3 else 1760., .5) * .3, CH2=lambda i: A.chuong(2093. if i % 2 else 1865., .4) * .22, KB=lambda i: kb() * 1.1, CL=lambda i: cl() * .5, HH=lambda i: hh() * .35, CON=lambda i: con(i % 2) * .7, RI=lambda i: ride() * .4, BR=lambda i: chai(0) * .6, SN=lambda i: snare() * .42, LA=lambda i: lac_() * .5)
def cong(b, x, i, g, p):  # đặt vòng tròn, nhanh
    x = np.asarray(x); L, Rr = np.cos((p + 1) * np.pi / 4) * 1.414 * g, np.sin((p + 1) * np.pi / 4) * 1.414 * g; n = len(b); i %= n
    while len(x): m = min(len(x), n - i); b[i:i + m, 0] += x[:m] * L; b[i:i + m, 1] += x[:m] * Rr; x = x[m:]; i = 0
def soan(q, nhe=False):
    """q: thông số bài; nhe=True: bỏ giai điệu, bớt gõ, để dưới lời đọc"""
    r = R(q['hat']); o = 15 / q['bpm']; nb = 12 if q.get('ba') else 16; th = TH[q['the']]; ngu = NGU[q['the']]; k0 = q['khoa']; xoay = q.get('xoay', 0.)
    dang = q.get('dang') or ['mo', 'A', 'A2', 'B', 'nghi', 'A3']; dai = dict(mo=2, A=8, A2=8, B=8, nghi=4, A3=8, B2=8, ket=2); nk = sum(dai[x] for x in dang); n = int(round(nk * nb * o * SR)); BE = {k: np.zeros((n, 2)) for k in ('le', 'dem', 'bas', 'go')}
    bac = lambda b, dich=0: k0 + dich + th[b % 7] + 12 * (b // 7); trong_ngu = lambda b: b % 7 in ngu
    def gan(b, hop):  # bậc gần nhất thuộc tập cho phép
        for e in range(8):
            for s in (0, 1, -1) if e == 0 else (e, -e):
                if (b + s) % 7 in hop: return b + s
        return b
    ti = lambda l: [(int(a * nb / 16), max(1, int(round(d * nb / 16)))) for a, d in l]
    def motip(kieu): ry = RY[kieu][r.integers(len(RY[kieu]))]; c = [0]; [c.append(int(np.clip(c[-1] + r.choice([-2, -1, -1, 1, 1, 2, 3]), -3, 5))) for _ in ry[1:]]; return ry, c
    M = {'A': (BONG if q.get('bong') else motip(q['ry'])), 'A_': motip(q['ry']), 'B': motip(q.get('ry2', q['ry'])), 'B_': motip(q.get('ry2', q['ry']))}; cA, cB = CAD[r.integers(3)], CAD[r.integers(3)]
    def cau(loai, hop8):  # 8 ô giai điệu: m1 m2 m1 lửng | m1 m2 m2' kết
        kh = ['x', 'y', 'x', 'l', 'x', 'y', 'y', 'k'] if len(hop8) == 8 else ['x', 'k', 'x', 'k']; ra = []; neo = 7 if loai == 'A' else 9; tr = None
        for i, k in enumerate(kh):
            goc = hop8[i]; hop = [(goc + j) % 7 for j in (0, 2, 4)]; ry, c = (M[loai] if k == 'x' else M[loai + '_']) if k in 'xy' else ((cA, [2, 1, 1]) if k == 'l' else (cB, [2, 1, 0])); a = gan(neo + (0 if i < 4 else r.integers(0, 2)), hop) if k != 'k' else 7; L = []
            for j, (t, d) in enumerate(ti(ry)):
                b = a + c[min(j, len(c) - 1)]
                if k == 'k' and j == len(ry) - 1: b = 7 if (tr or 7) < 11 else 14
                b = gan(b, hop) if t % 8 == 0 else b if trong_ngu(b) else gan(b, ngu)
                if tr is not None and abs(b - tr) > 5: b += -7 if b > tr else 7
                b = int(np.clip(b, 3, 16)); L.append((t, d, b)); tr = b
            ra.append(L)
        return ra
    PA, PB = q['A'], q['B']; GA = cau('A', PA); GB = cau('B', PB); ban = lambda L: L * (8 // len(L))
    o_ = 0; g0 = r
    def bat(t16): return (t16 + (xoay if int(t16) % 4 == 2 else 0)) * o
    for x in dang:
        dich = q.get('nang', 0) * {'A2': 1, 'B': 2, 'nghi': 2, 'A3': 3, 'B2': 3}.get(x, 0); hop = ban(PB if x[0] == 'B' else PA); gd = {'A': GA, 'A2': GA, 'A3': GA, 'B': GB, 'B2': GB}.get(x)
        for i in range(dai[x]):
            t0 = (o_ + i) * nb; c = hop[i % 8]; f = lambda b, dd=0: hz(bac(b, dich + dd)); I = lambda t: int(bat(t0 + t) * SR + r.normal(0, .003) * SR)
            if gd and not nhe:
                for (t, d, b) in gd[i % 8]:
                    v = (.92 + .16 * r.random()) * (1.08 if t == 0 else 1); l1 = q['le'] if x[0] == 'A' else q['le2']; pl = .12 * np.sin(o_ + i)
                    cong(BE['le'], LE[l1](f(b, 12 * q.get('cao', 0)), d * o), I(t), MUC[l1] * v, pl)
                    if x == 'A3': cong(BE['le'], LE[q['le2']](f(b, 12), d * o), I(t), MUC[q['le2']] * .38 * v, -.45)
                    if x == 'A2' and t % 4 == 0: cong(BE['le'], LE[q['le2']](f(gan(b - 2, ngu), 0), d * o), I(t), MUC[q['le2']] * .3 * v, .45)
            # hợp âm đệm
            if x != 'nghi' or q.get('dem') == 'rai':
                hb = [c, c + 2, c + 4]; hb = [b + (7 if b < 5 else 0) for b in hb]; de = q.get('dem', 'ukulele'); dl = q.get('nd', 'uke'); g = .34 * MUC[dl] * (.8 if x == 'mo' else 1)
                if de == 'cham': P = [(4, 2), (12, 2)] if nb == 16 else [(4, 2), (8, 2)]
                elif de == 'stride': P = [(4, 2), (12, 2)] if nb == 16 else [(4, 2), (8, 2)]
                elif de == 'tango': P = [(0, 2), (4, 2), (8, 2), (11, 1), (12, 2)] if nb == 16 else [(4, 2), (8, 2)]
                elif de == 'uke': P = [(2, 2), (6, 1), (7, 1), (10, 2), (14, 2)] if nb == 16 else [(0, 2), (4, 2), (6, 2), (8, 2)]
                elif de == 'nen': P = [(0, nb)]
                elif de == 'dam': P = [(0, 2), (6, 2), (12, 2)] if nb == 16 else [(0, 2), (6, 2)]
                else: P = []
                for t, d in P:
                    for j, b in enumerate(hb): cong(BE['dem'], (dem if de == 'nen' else lambda f_, d_: LE[dl](f_, d_))(*r3(f(b), d * o)), I(t) + int(j * .009 * SR), g * (.9 if de == 'nen' else 1), (j - 1) * .3)
                if de == 'rai':
                    S = [0, 1, 2, 3, 2, 1] if nb == 12 else [0, 1, 2, 3, 4, 3, 2, 1]; hh_ = hb + [hb[0] + 7, hb[1] + 7]
                    for j, s in enumerate(S): cong(BE['dem'], LE[dl](*r3(f(hh_[s]), 2 * o)), I(j * 2), g * 1.05, .5 * np.sin(j * 1.1))
            if q.get('nen'):
                for j, b in enumerate((c, c + 4, c + 9)): cong(BE['dem'], LE[q['nen']](*r3(f(b - (7 if b > 9 else 0)), nb * o * 1.04)), I(0), .3 * MUC[q['nen']], (j - 1) * .5)
            # bè trầm
            cb = c - 14 if c > 2 else c - 7; cb = cb if bac(cb) < 53 else cb - 7; bs = q.get('bas', 'om'); B = {'om': [(0, 0, 4), (8, 4, 4)], 'di': [(0, 0, 4), (4, 2, 4), (8, 4, 4), (12, 5, 4)], 'lech': [(0, 0, 3), (6, 0, 2), (8, 4, 3), (14, 4, 2)], 'giu': [(0, 0, 14)], 'nhun': [(j * 2, 0 if j % 2 == 0 else 7, 2) for j in range(8)], 'khong': []}[bs]
            if nb == 12: B = [(0, 0, 4)] if bs != 'di' else [(0, 0, 4), (4, 2, 4), (8, 4, 4)]
            if x != 'mo' or i == 1:
                for t, k, d in B: cong(BE['bas'], BT[q.get('nb', 'tuba')](*r3(f(cb + k), d * o * .9)), I(t), .62, 0)
            # gõ
            go = GO[q['go']]
            for (tn, p), pat in go.items():
                if x == 'mo' and tn in ('TR', 'KB', 'TC'): continue
                if nhe and tn in ('SE', 'CH', 'CH2', 'VT', 'TC', 'HH'): continue
                for t, k in enumerate((pat * 2)[:nb]):
                    if k != '-': cong(BE['go'], TG[tn](t0 + t), I(t), {'x': .5, 'o': .28, '.': .14}[k] * (.9 + .2 * r.random()), p)
            if go and i % 4 == 3 and x not in ('mo',) and q['go'] in ('nhay', 'lac', 'ron', 'cho', 'may', 'tim', 'hoi'):  # chuyển câu
                for j, t in enumerate(range(nb - 4, nb)): cong(BE['go'], (A.mo(620. + 90 * j) if q['go'] != 'may' else hh()), I(t), .3 + .07 * j, .5 - .3 * j)
        if not nhe:  # gia vị cuối đoạn
            te = int(bat((o_ + dai[x]) * nb - 4) * SR); gv = q.get('gv', 'bat')
            if gv == 'bat' and x in ('A', 'A2', 'B'): cong(BE['go'], A.bat(420, 1150, .11), te + int(2 * o * SR), .35, .3)
            if gv == 'truot' and x in ('A2', 'B', 'nghi'): cong(BE['le'], (lambda t: np.sin(pha(truot(.42, 500, 1900))) * np.sin(np.pi * t / .42) ** .6)(T(.42)), te, .26, -.3)
            if gv == 'vuot' and x in ('mo', 'A2', 'nghi'):
                for j in range(9): cong(BE['le'], A.chuong(round(f(7 + j), 2), 1.2), te + int(j * .05 * SR), .2, j / 5 - .8)
            if gv == 'moi' and x in ('A', 'B', 'nghi'): cong(BE['go'], A.moi(98., .5, 500., 1900., 600.), te, .4, .1)
            if gv == 'trong' and x in ('A2', 'nghi', 'B'):
                for j in range(8): cong(BE['go'], A.trong(190, .25, .7), te + int(j * o * .5 * SR), .16 + .05 * j, .2)
        o_ += dai[x]
    g = dict(le=1., dem=1., bas=.9, go=.9); g.update(q.get('tron', {})); nen = sum(BE[k] * g[k] for k in BE)
    m = int(q.get('phong', .55) * SR); ir = loc(R(9).standard_normal((m, 2)) * np.exp(-6.9 * np.arange(m) / m)[:, None], 300, 6500); ir /= np.sqrt((ir ** 2).sum(0)); xa = BE['le'] + BE['dem'] * .8 + BE['go'] * .5
    F = np.fft.rfft(xa, axis=0) * np.fft.rfft(np.pad(ir, ((0, n - m), (0, 0))), axis=0); y = nen + np.fft.irfft(F, n, axis=0) * db(q.get('vang', -15)); return y
def cao(q):  # nhạc ngắn: nhạc hiệu, chuyển cảnh. q['not']: [(giây, bậc, dài, nhạc cụ, mức)]
    k0, th = q['khoa'], TH[q['the']]; b = np.zeros((int(q['giay'] * SR), 2))
    for t, bc, d, nc, g in q['not']: dat(b, LE[nc](hz(k0 + th[bc % 7] + 12 * (bc // 7)), d) * MUC[nc], t, g, .25 * np.sin(bc))
    for t, tn, g in q.get('goo', []): dat(b, TG[tn](0), t, g, 0)
    for t, fn in q.get('them', []): dat(b, fn(), t, 1, 0)
    y = A.vang(b, .6, -14)[:len(b)]; m = int(.25 * SR); y[-m:] *= np.linspace(1, 0, m)[:, None]; return y
def chuan(y, l):
    y = y - y.mean(0); f = np.fft.rfft(y, axis=0); w = np.fft.rfftfreq(len(y), 1 / SR); f *= (1 / (1 + (38 / np.maximum(w, 1)) ** 4))[:, None]; y = np.fft.irfft(f, len(y), axis=0); y /= np.abs(y).max() * 1.25; I, _ = A.do(y); y = y * db(l - I); a = np.abs(y); return np.where(a > .5, np.sign(y) * (.5 + .32 * np.tanh((a - .5) / .32)), y)
def ghi(y, ra, q='4'): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', *(['-c:a', 'libvorbis', '-q:a', q] if str(ra).endswith('ogg') else []), str(ra)], input=y.astype(np.float32).tobytes(), check=True)
from bai import BAI, NGAN
import bai_phim, bai_mua2, bai_phim2  # thêm NBG-061 đến 110, 111 đến 122 và 123 đến 182 vào BAI
def lam(k, nhe=False): q = {**BAI, **NGAN}[k]; return chuan(cao(q) if k in NGAN else soan(q, nhe), -18)
if __name__ == '__main__':
    if sys.argv[1:2] == ['nen']: ghi(lam(int(sys.argv[2]), True), sys.argv[3]); sys.exit()
    f = G / 'nhac.json'; D = {d['ma']: d for d in json.loads(f.read_text('utf8'))} if f.exists() else {}; (G / 'tep').mkdir(exist_ok=True)
    for k in [int(a) for a in sys.argv[1:]] or sorted({**BAI, **NGAN}):
        q = {**BAI, **NGAN}[k]; y = lam(k); ma_ = f'NBG-{k:03}'; ghi(y, G / f'tep/{ma_}.ogg'); I, P = A.do(y); D[ma_] = dict(ma=ma_, ten=q['ten'], nhom=q['nhom'], dung=q['dung'], bpm=q.get('bpm'), giay=round(len(y) / SR, 2), vong=k in BAI, lufs=round(I, 1), dinh=round(P, 1), tep=f'tep/{ma_}.ogg'); print(ma_, q['ten'], D[ma_]['giay'], 's', round(I, 1), round(P, 1), flush=True)
        f.write_text(json.dumps([D[m] for m in sorted(D)], ensure_ascii=False, indent=1), 'utf8')
