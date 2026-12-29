"""Đọc lời cả tập bằng giọng Trúc Ly đã chốt (BGI-001):  VIENEU_DIR=... ~/.vieneu-tts/venv/bin/python xuong/doc.py <thư mục tạm> [--phan 2/5: chỉ đọc một phần cụm, để nhiều máy cùng đọc]
Cụm nào không đổi chữ thì dùng lại bản đã đọc. Ra giong.flac, giong.json."""
import hashlib, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'cong-cu')); import giong as GI
import numpy as np, soundfile as sf
TG = {x['ma']: x for x in GI.C['giong']}; khoa = lambda g: json.dumps({k: g[k] for k in ('pha', 'nhip', 'cao', 'nhanh', 'nhiet')}, sort_keys=True)
A = sys.argv[1:]; phan = list(map(int, A.pop(A.index('--phan') + 1).split('/'))) if '--phan' in A else None; A = [a for a in A if a != '--phan']
for d in map(pathlib.Path, A):
    (d / 'cum').mkdir(exist_ok=True); X, M, t = [], [], 0.
    for i_, chu in enumerate(json.loads((d / 'loi.json').read_text('utf8'))):  # chữ thường: giọng Bông; {chu, giong}: vai phụ
        if phan and i_ % phan[1] != phan[0] - 1: continue
        g, chu = (TG[chu['giong']], chu['chu']) if isinstance(chu, dict) else (TG[GI.C['chinh']], chu)
        f = d / 'cum' / (hashlib.md5((khoa(g) + chu).encode()).hexdigest()[:14] + '.npz')
        if f.exists(): z = np.load(f, allow_pickle=True); x, q = z['x'], json.loads(str(z['q']))
        else: x, q = GI.doc(g, chu, 4); np.savez(f, x=x, q=json.dumps(q))
        M.append(dict(a=round(t, 3), b=round(t + len(x) / GI.SR, 3), chu=chu, giong=g['ma'], **q)); X += [x, np.zeros(int(.3 * GI.SR), np.float32)]; t += len(x) / GI.SR + .3
        if q['sai_sau_chinh'] > .12: print('  nên nghe lại:', chu[:70], q['sai_sau_chinh'], flush=True)
    if phan: print(len(M), 'cụm phần', phan); continue
    sf.write(d / 'giong.flac', np.concatenate(X), GI.SR, subtype='PCM_16'); (d / 'giong.json').write_text(json.dumps(M, ensure_ascii=False, indent=1), 'utf8'); print(f'{len(M)} cụm, {t:.1f} giây, sai chữ trung bình {np.mean([m["sai_sau_chinh"] for m in M]):.1%}')
