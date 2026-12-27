"""Cho máy nghe thử âm thanh: mô hình CLAP (Xenova/clap-htsat-unfused, ONNX) so từng tiếng với mô tả tiếng Anh.
  python nghe-thu.py [thư mục âm khác để so độ giống]   (cần transformers, librosa, onnxruntime, soundfile, huggingface_hub)"""
import json, sys
from pathlib import Path
import numpy as np, onnxruntime as ort, soundfile as sf
from huggingface_hub import snapshot_download
from transformers import AutoTokenizer
import librosa
G = Path(__file__).resolve().parent.parent / 'tai-san'; p = snapshot_download('Xenova/clap-htsat-unfused', allow_patterns=['*.json', '*.txt', 'onnx/*_model_quantized.onnx'])
A = ort.InferenceSession(p + '/onnx/audio_model_quantized.onnx'); X = ort.InferenceSession(p + '/onnx/text_model_quantized.onnx'); tk = AutoTokenizer.from_pretrained(p)
n = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)
MEL = librosa.filters.mel(sr=48000, n_fft=1024, n_mels=64, fmin=50, fmax=14000, htk=False, norm='slaney')
def nghe(f):
    x, sr = sf.read(f); x = x.mean(1) if x.ndim > 1 else x; x = x[:480000]; x = np.tile(x, max(1, 480000 // len(x))); x = np.pad(x, (0, 480000 - len(x)))
    m = 10 * np.log10(np.maximum(1e-10, MEL @ np.abs(librosa.stft(x, n_fft=1024, hop_length=480, window='hann', pad_mode='reflect')) ** 2)).T.astype(np.float32)[None, None]
    v = {i.name: m if i.name == 'input_features' else np.zeros((1, 1), bool) for i in A.get_inputs()}; return n(A.run(None, v)[0])[0]
def chu(L): r = tk(['This is a sound of ' + t for t in L], padding=True, return_tensors='np'); return n(X.run(None, {i.name: r[i.name].astype(np.int64) for i in X.get_inputs()})[0])
MT = json.loads((G / 'am/mo-ta.json').read_text('utf8')); K = sorted(k for k in MT if int(k[4:]) < 97); E = np.stack([nghe(G / f'am/tep/{k}.ogg') for k in K]); NH = {}
for i, k in enumerate(K): NH.setdefault('nền' if int(k[4:]) <= 22 else 'nhạc' if int(k[4:]) >= 87 else 'hiệu ứng', []).append(i)
kq = {}
for nh, I in NH.items():
    c = chu([MT[K[i]] for i in I]); s = E[I] @ c.T
    for a, i in enumerate(I): kq[K[i]] = {'mo_ta': MT[K[i]], 'hang': int((s[a] > s[a, a]).sum()) + 1, 'trong': len(I), 'may_nghe_ra': MT[K[I[int(s[a].argmax())]]]}
    print(nh, 'hạng giữa', np.median([kq[K[i]]['hang'] for i in I]), 'trong', len(I), '| đúng trong 5 hạng đầu', sum(kq[K[i]]['hang'] <= 5 for i in I))
    for i in I:
        q = kq[K[i]]
        if q['hang'] > 8: print('  ', K[i], q['mo_ta'], '| hạng', q['hang'], '| máy nghe ra:', q['may_nghe_ra'])
if len(sys.argv) > 1:
    F = sorted(f for d in sys.argv[1:] for f in Path(d).glob('*.ogg')); O = np.stack([nghe(f) for f in F]); S = E @ O.T; m = S.max(1); print('giống nhất với kho kia: trung vị', round(float(np.median(m)), 2)); [print('  ', K[i], round(float(m[i]), 2), F[int(S[i].argmax())].name) for i in np.argsort(-m)[:8]]
f = G / 'am/nghe-am.json'; f.write_text(json.dumps({**(json.loads(f.read_text('utf8')) if f.exists() else {}), **kq}, ensure_ascii=False, indent=0), 'utf8')
