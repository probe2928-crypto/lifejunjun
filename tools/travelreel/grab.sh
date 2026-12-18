#!/bin/bash
# grab.sh — 맥(device_bash)에서 후보 컷 프레임을 '짧게 끊어' 뽑는 스크립트 (2026-12-18 한장면)
# 왜: device_bash 한 번이 80초 넘게 걸리면 'did not respond' → 곧이어 'not connected to the bridge'로
#     맥 연결이 끊기는 일이 12/4·12/7·12/11·12/18 네 번 반복됨. 한 호출을 BUDGET초(기본 40) 안에서 끝내고,
#     이미 뽑은 프레임은 건너뛰어 같은 명령을 여러 번 다시 불러도 이어서 진행되게 함.
# 사용: bash grab.sh SRC_DIR OUT_DIR "IMG_4230.MOV:0.5,2,3.5" "IMG_4233.MOV:5,20,40" ...
#   출력 마지막 줄이 'DONE'이면 끝, 'MORE n'이면 같은 명령을 한 번 더 부름. (-nostdin 필수: README 참고)
SRC=$1; OUT=$2; shift 2
BUDGET=${BUDGET:-40}; START=$(date +%s); left=0
mkdir -p "$OUT"
for spec in "$@"; do
  f=${spec%%:*}; ts=${spec#*:}
  for t in ${ts//,/ }; do
    o="$OUT/${f%.*}_$t.jpg"
    [ -s "$o" ] && continue
    if [ $(( $(date +%s) - START )) -ge "$BUDGET" ]; then left=$((left+1)); continue; fi
    # 파일명이 '-'로 시작하는 경우 대비해 ./ 붙임(12/11 기록)
    timeout 20 ffmpeg -nostdin -v error -y -ss "$t" -i "$SRC/./$f" -frames:v 1 \
      -vf "scale='if(gt(iw,ih),360,-2)':'if(gt(iw,ih),-2,360)'" "$o" || echo "FAIL $f $t"
  done
done
[ $left -eq 0 ] && echo DONE || echo "MORE $left"
