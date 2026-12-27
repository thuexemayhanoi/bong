#!/bin/bash
# nén từng tập sang AV1 (hình không phân biệt được với bản gốc) để gửi vào Chrome
cd /home/claude/dang/k
for i in $(seq $1 $2); do n=$(printf %03d $i); [ -f $n.ok ] && continue
 S=/home/claude/ra/$n/tap-$n.mp4
 ffmpeg -v error -y -i $S -map 0:v:0 -map 0:a:0 -c:v libsvtav1 -preset 10 -crf 50 -g 240 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 128k -ar 48000 -movflags +faststart -metadata comment="Giong doc AI" x$n.mp4 >/dev/null 2>$n.err || { echo "$n LOI" >> nhat-ky.txt; continue; }
 mv x$n.mp4 t$n.mp4
 a=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $S); b=$(ffprobe -v error -show_entries format=duration -of csv=p=0 t$n.mp4)
 echo "$n $(stat -c %s t$n.mp4) - $a $b $(sha256sum t$n.mp4 | cut -c1-64)" > $n.tam; mv $n.tam $n.ok; cat $n.ok >> nhat-ky.txt
done
