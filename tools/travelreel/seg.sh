#!/bin/bash
# seg.sh — 맥(device_bash)에서 컷 조각 만들기(1080x1920, deshake 원해상도) · 40초 예산 · 이어하기 (2026-12-26 한장면)
# segs.txt 한 줄: 이름 파일명 시작초 길이 P|L  (L=가로 원본 → 가운데 9:16 크롭)
# 출력 마지막 줄 DONE / MORE n → MORE면 같은 명령 다시 호출. 오디오는 loudnorm I=-20(현장음용)
SRC=${SRC:-../../2026-11_베트남}; OUT=${OUT:-seg2}; BUDGET=${BUDGET:-40}; START=$(date +%s); left=0
mkdir -p "$OUT"
while read name f ss dur land; do
  [ -z "$name" ] && continue
  o=$OUT/$name.mp4; [ -s "$o" ] && continue
  if [ $(( $(date +%s) - START )) -ge "$BUDGET" ]; then left=$((left+1)); continue; fi
  if [ "$land" = L ]; then CR="crop=ih*9/16:ih,"; else CR=""; fi
  timeout 70 ffmpeg -nostdin -v error -y -ss $ss -t $dur -i "$SRC/./$f" -vf "${CR}scale=1080:1920:flags=lanczos,deshake=rx=32:ry=32:edge=mirror,crop=1032:1836,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,setsar=1,fps=30" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 128k -af loudnorm=I=-20 "$o.tmp.mp4" && mv "$o.tmp.mp4" "$o" || echo "FAIL $name"
done < segs.txt
[ $left -eq 0 ] && echo DONE || echo "MORE $left"
