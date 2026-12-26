"""25 giọng mang từ xalo2097 về, đọc lời của Bông.
  VIENEU_DIR=<thư mục vieneu_tts.py> ~/.vieneu-tts/venv/bin/python cong-cu/giong_xalo/doc.py mau [XALO-012 ...]
  VIENEU_DIR=... ~/.vieneu-tts/venv/bin/python cong-cu/giong_xalo/doc.py doc loi.json <thư mục ra>   # [{"id","giong":"XALO-012","cam_xuc":"vui","chu"}]
Cảm xúc: binh vui cang quyet met buon am lanh de_doa gian so lo mia bi_an to_mo yeu. Cần ffmpeg có rubberband, pyworld (chỉ cho 006 và 022)."""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path
THO = tempfile.mkdtemp(); os.environ['XALO_THO'] = THO; sys.path[:0] = [str(Path(__file__).resolve().parent), os.environ.get('VIENEU_DIR', '.')]
import librosa, numpy as np, soundfile as sf
import giong as GX, giong_doc as GD, loi_thoai as LT
import audio_qa as aq, textproc as tp, vieneu_tts as vt
G = Path(__file__).resolve().parents[2] / 'tai-san/giong/xalo'; SR = 48000; may = vt.Engine('int8'); lex = tp.Lexicon.load(None); asr = vt.make_asr(type('A', (), dict(asr=True, asr_model=None, threads=0)))
ten = lambda k: f'XALO-{k:03d}'; SO = 'không một hai ba bốn năm sáu bảy tám chín mười'.split(); so = lambda n: SO[n] if n <= 10 else ('mười ' if n < 20 else 'hai mươi ') + ('' if n == 20 else 'lăm' if n % 10 == 5 else 'mốt' if n == 21 else SO[n % 10])
def to(y):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=y.astype('<f4').tobytes(), capture_output=True).stderr.decode(); I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1])
    y = y * 10 ** ((-16 - I) / 20) if I > -60 else y; return np.tanh(y / .89) * .89 if np.abs(y).max() > .84 else y
def doc(k, chu, cx='binh', lan=3):
    noi = tp.to_spoken(chu, lex); chuan = may.norm(noi); tot = None; LT.LOI[k] = (LT.LOI[k][0], [(cx, chu)]); GX.LOI = LT.LOI
    for s in range(lan):
        np.random.seed(GD.hat(k, 1, s)); x = np.asarray(may.tts.infer(noi, voice=GD.GIONG[k], temperature=GD.NHIET[cx], apply_watermark=False), float); f = f'{THO}/{k:03d}-01-{s}.wav'; sf.write(f, x, SR, subtype='PCM_24'); y = to(GX.dung(k, 1, s)); sai = aq.cer(chuan, may.norm(tp.to_spoken(asr.transcribe(y.astype(np.float32), SR), lex)))
        if tot is None or sai < tot[0]: tot = (sai, y, s)
        if sai < .04: break
    f, c, _ = librosa.pyin(librosa.resample(tot[1], orig_sr=SR, target_sr=16000), fmin=55, fmax=500, sr=16000, frame_length=2048); return tot[1], dict(sai_loi=round(tot[0], 3), luot=tot[2], f0_hz=round(float(np.median(f[c]))) if c.any() else 0, giay=round(len(tot[1]) / SR, 2))
if __name__ == '__main__':
    kq = {}
    if sys.argv[1] == 'mau':
        (G / 'mau').mkdir(parents=True, exist_ok=True); do = G / 'do.json'
        for m in sys.argv[2:] or map(ten, LT.LOI):
            k = int(m[-3:]); y, q = doc(k, f'Giọng số {so(k)}. Ở trường Bông có một luật rất kỳ lạ, hễ mặc giống nhau là dính lưng vào nhau!', 'vui' if k in (2, 16, 22, 23) else 'binh'); sf.write('/tmp/x.wav', y, SR); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/x.wav', '-c:a', 'libmp3lame', '-b:a', '128k', '-metadata', 'comment=AI-generated voice', str(G / f'mau/{ten(k)}.mp3')], check=True); kq[ten(k)] = q; print(ten(k), GD.GIONG[k], q, flush=True)
            cu = json.loads(do.read_text('utf8')) if do.exists() else {}; do.write_text(json.dumps({**cu, **kq}, ensure_ascii=False, indent=1), 'utf8')
    else:
        ra = Path(sys.argv[3]); ra.mkdir(parents=True, exist_ok=True)
        for c in json.loads(Path(sys.argv[2]).read_text('utf8')): y, q = doc(int(c['giong'][-3:]), c['chu'], c.get('cam_xuc', 'binh'), c.get('lan', 3)); sf.write(ra / f"{c['id']}.wav", y, SR); print(c['id'], q, flush=True)
