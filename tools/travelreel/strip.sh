#!/bin/bash
# 맥(device_bash)용 썸네일 띠 만들기 — 여행 폴더 영상마다 프레임 n장을 가로로 이어 붙임.
# 사용: ./strip.sh <원본폴더> <출력폴더>   (이미 만든 띠는 건너뜀 → 시간 초과 나면 그대로 다시 실행)
# 왜: fps 필터로 HEVC를 통째 디코딩하면 26개 파일에 180초를 넘김. -ss 탐색으로 프레임만 뽑으면 2~3분에 끝남.
# 주의: nohup & 백그라운드는 device_bash 호출이 끝나면 같이 죽음 → 반드시 'timeout 170 ./strip.sh ...' 로 포그라운드 실행.
SRC="$1"; O="$2"; mkdir -p "$O"; cd "$SRC" || exit 1
F=/usr/share/fonts/truetype/lato/Lato-Medium.ttf; T=$(mktemp -d)
for f in *.MOV *.mov *.mp4; do [ -f "$f" ] || continue; b=${f%.*}; [ -s "$O/$b.jpg" ] && continue
 d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f" </dev/null); [ -z "$d" ] && continue
 n=$(python3 -c "print(12 if $d>45 else 6)"); rm -f "$T"/fr_*.jpg
 for i in $(seq 0 $((n-1))); do t=$(python3 -c "print(round($d*($i+0.5)/$n,1))")
  ffmpeg -nostdin -v error -y -ss $t -i "$f" -frames:v 1 \
   -vf "scale=-2:200,drawtext=fontfile=$F:text='$b $t':x=4:y=4:fontsize=15:fontcolor=yellow:box=1:boxcolor=black" \
   "$T/fr_$(printf %02d $i).jpg"; done
 ffmpeg -nostdin -v error -y -i "$T/fr_%02d.jpg" -vf "tile=${n}x1" -frames:v 1 "$O/$b.jpg"
done; rm -rf "$T"
