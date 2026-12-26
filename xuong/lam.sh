#!/bin/sh
# Làm trọn một tập: sh xuong/lam.sh phim/tap-001 <thư mục tạm> <phim.mp4>
set -e
cd "$(dirname "$0")/.."; P=$1; T=$2; RA=$3; PY=${PY:-$HOME/.vieneu-tts/venv/bin/python}
[ -d tai-san/kho/node_modules ] || (cd tai-san/kho && npm install --silent)
$PY xuong/dich.py "$P" "$T" >/dev/null; $PY xuong/doc.py "$T"; $PY xuong/dich.py "$P" "$T"
$PY xuong/am.py "$T"
node xuong/quay.mjs "$T" --bia "$P/anh-bia.jpg"; node xuong/quay.mjs "$T"
ffmpeg -v error -y -framerate 24 -i "$T/khung/%05d.jpg" -i "$T/phim.wav" -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -metadata comment="Giọng đọc AI (VieNeu-TTS). Hình, nhạc, tiếng động tự làm bằng mã." "$RA"
ffprobe -v error -show_entries stream=width,height,codec_name:format=duration,size -of default=nw=1 "$RA"
