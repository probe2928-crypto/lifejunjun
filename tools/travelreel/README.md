# 여행 영상 엔진 (세준 직접 촬영 여행 영상 → 숏츠·브이로그)

세준 지시(2026-11-08): "세번째 영상 빼고 나머지 올리고 너가 알아서 앞으로 운영해 (퀄리티는 다음엔 조금 더 올려보자)".
피드백 누적: 흔들림 싫음(손떨림 보정 필수), AI 남자 성우 멘트 넣기, '코인' 단어 금지(비즈니스·투자·AI 행사로), 촌스러운 글씨·싼 티 금지, 잘 나가는 여행 릴스 수준.

## 원본
- **원본 위치(확정 2026-11-30)**: 세준 맥 `~/Downloads/여행영상/<YYYY-MM_장소>/` (device_request_folder_access로 한 번 요청 → 승인됨). `_중복`은 쓰지 않음. 작업물은 `_한장면_미리보기/` 안에(시트·조각·초안). 맥(Linux VM) ffmpeg에서 while-read 루프 쓸 땐 `-nostdin` 필수(안 그러면 heredoc을 삼켜 파일명이 깨짐).
- 2026-07 오키나와: GoPro 1920×1080 가로(H.265, 원본 오디오 있음) → 608×1080 크롭 후 1080×1920 업스케일이라 약간 무름(hqdn3d+unsharp로 보정). 아이·가족 얼굴이 많아 수중 물고기·동굴·풍경·뒷모습 위주로만 쓸 것
- (예전) 윈도우 PC 경로는 더 이상 안 씀:
- PC `C:\Users\bluec\Videos\TripDownloads\<YYYY-MM_Place>\` (여행별 폴더, 아이폰 원본). 2025-11 아이슬란드, 2026-04 유럽(644개), 05 방콕(폴더 안 대부분은 한국 가족 영상 — 방콕은 5/19~20뿐, 아이 나오는 가족 영상 쓰지 말 것), 06 체코·베를린, 07 오키나와, 08 터키, 09 발리, 10 싱가포르·말레이시아.
- 가져오기: mcp__remote-devices__device_list_dir → device_stage_files(50개·500MB/회, 400MB 넘는 파일 불가) → /mnt/user-data/uploads/Videos/TripDownloads/<폴더>/
- proc.py / ov.py: 메타(meta.jsonl)·컨택트 시트·개요 이미지 → 장면 고르기(다른 여행·아이·사적인 장면 제외).

## 만들기
- 폰트: `npm pack pretendard` → package/dist/public/static/Pretendard-*.otf 를 /home/claude/fonts/package/... 에 (reel.py FD 경로).
- 성우: lifejunjun `fetch` 브랜치 fetch/jobs.json 에 {"type":"tts","name":..,"voice":"ko-KR-HyunsuMultilingualNeural","rate":"+10%","texts":[...]} push → 워크플로가 fetch/out/<name>_NN.mp3 생성(1분) → pull. 컨테이너에서 edge-tts 직접 호출은 막혀 있음.
- reel.py: 박자 컷·펀치 줌·화이트 플래시·vidstab 손떨림 보정·색보정·Pretendard 자막(노란 박스 강조)·위치 칩·번호 칩·CTA·성우(문장 길이에 맞춰 컷 길이 자동)·음악 자동 더킹. 원본이 짧으면 슬로모로 늘림(편집본 릴스 소스는 max로 컷 경계 지정).
- beat.py: 자체 제작 비트(저작권 걱정 없음).
- example_bangkok.py: 숏츠(먹방 리스트형·출장형·밤 분위기) + 가로 브이로그 예시.

## 올리기
- **2026-11-27~: 인스타는 vidIQ 일반 릴스로 (Trial Reels는 Meta 권한 거부 code 10). Metricool은 한도 초과로 안 씀.**
- 웹용 재인코딩(crf 22, 50MB 이하) → main `media/ownNN-*.mp4` + 커버 jpg + media/queue.json 항목(skip:true, note에 tag) → push → Pages 배포 확인(gh run list).
- Metricool brand 7580610: IG·FB 릴스·Threads 한 게시물 + YouTube 쇼츠 따로. 첫 댓글 링크 https://probe2928-crypto.github.io/yeobaek/go/?r=<tag>. 캡션 끝에 '영상: 인생준준 직접 촬영 · 음악 자체 제작 · 내레이션 AI 음성'. 기존 예약과 시간 겹치지 않게(getScheduledPosts).

## 개선 기록
- 2026-12-26 한장면: look.py `make_lut(path, style='food')` — 먹방 편 전용 LUT(국물·소스·튀김의 빨강/주황 채도 +10%, 채소 초록 +8%, 파랑 그대로, 하이라이트 따뜻하게). 기존 travel LUT는 노랑/주황을 -12% 깎아 국물이 회색빛·칠리소스가 탁해졌음. example_vietnam.py: 음식 그룹은 food LUT, 밤 그룹은 LUT 없이 따로 match_groups, 현장음(SFX) 구간 음악 0.55배 자동 덕킹(duck), 음악 끝 페이드 0.08초(루프 끊김 방지), FLASH 끄기(검토자 둘 다 '노출 튐'으로 봄), 맥 조각은 vidstab 대신 `deshake=rx=32:ry=32` 원해상도(1080 세로 원본을 540에서 안정화 후 업스케일하면 무름) — deshake 엣지 미러가 휙 돌리는 구간에서 보이니 그런 컷은 0.88배 크롭하거나 버릴 것. 맥 seg.sh(40초 예산·이어하기)로 13조각 6번 호출, 연결 안 끊김.
- 2026-12-18 한장면: grab.sh — 맥에서 후보 컷 프레임을 한 호출당 40초(BUDGET) 안에서만 뽑고, 이미 뽑은 프레임은 건너뛰어 같은 명령을 다시 부르면 이어서 진행('DONE'/'MORE n' 출력). device_bash 한 번이 80초를 넘기면 'did not respond' 뒤 'not connected to the bridge'로 맥 연결이 끊기는 일이 4번째(12/4·12/7·12/11·12/18)라, 맥 작업은 전부 짧은 호출로 쪼갤 것. 파일명 앞 '-' 대비 ./ 자동 부착.
- 2026-12-11 한장면: strip.sh — 맥에서 영상별 썸네일 띠(6장, 45초 넘으면 12장)를 -ss 탐색으로 뽑음(fps 필터 전체 디코딩은 베트남 26개에 180초 초과로 실패 → 탐색 방식은 약 4분에 27개 완료). 이미 만든 띠는 건너뛰어 시간 초과 시 그대로 재실행. nohup 백그라운드는 device_bash 종료 때 같이 죽으니 `timeout 170` 포그라운드로. 베트남 띠 27장은 맥 _한장면_미리보기/vn/strip/에 있음.
- 2026-12-07 한장면: look.py `match_groups(seg_dir, {'day':[..],'sunset':[..],'night':[..]}, lut, wb={'day':0.15})` — 낮·노을·밤을 한 중앙값에 맞추면 밤 컷이 들뜨고 바다가 누레지던 문제(12/4 버전 실측: 밤 컷 밝기 +0.08, 청록 바다 R+0.06)를 그룹별 목표로 해결. example_turkey.py: 컷 끝을 프레임 단위로 고정(tpad+trim=end_frame, 30fps 반올림으로 컷이 0.02~0.27초씩 밀려 박과 어긋나던 문제 해결 — 2R에서 컷 경계 전부 0.5초 그리드 실측 일치), 위치·번호·진행 점을 상단 한 블록으로 합침, 엔딩 문구 프레임 앞당김 방지(+0.034초), alimiter로 트루 피크 -1.2dBFS. 남은 숙제: 현장음 원본이 너무 작음(-35dB) → 스테이징 때 맥에서 loudnorm, 0.25초 더블컷·스피드램프, KK 엔딩용 선명한 바다 조각 새로.
- 2026-12-04 한장면: look.py — 편 전체 공통 LUT(.cube 33³: 그림자 청록·하이라이트 따뜻·파랑 채도+12%·노랑/주황 -12%·약한 S커브) + 조각별 평균 밝기·채도·색온도 측정 → 중앙값에 맞추는 컷별 필터(eq·colorbalance·lut3d) 자동 생성(filters.json). `python3 look.py SEG_DIR` 후 example_*.py 컷 extra_filter 앞에 붙여 씀(맥 ffmpeg에 lut3d 있는지 먼저 확인, 없으면 컨테이너에서 적용). 12/2 지적 ④(장면마다 색 다름) 해결용. 남은 숙제: 한 장소 2초 이상 단일 샷 금지, 엔딩 문구 박자 순차 등장, 위치 칩·진행 점 2배.
- 2026-12-02 한장면: example_bali.py — ① 컷 단위 보정·안정화를 맥에서 vidstab 2패스(detect→transform smoothing 18, zoom 5)로(deshake보다 확실, 가로 원본은 crop=ih*9/16 후 lanczos+unsharp) ② 리스트 진행 점(●●○○○)을 번호 칩 아래 고정 ③ 오버레이를 키별로 합쳐 컷마다 다시 페이드되던 깜빡임 제거, 훅·자막은 페이드 없이 첫 프레임부터 불투명 ④ 마스터 loudnorm I=-14·TP=-1.5(지난 숙제 트루 피크 해결: -1.5~-1.8dBFS 실측) ⑤ 컷별 추가 필터(채도·대비·리프레임)와 속도(슬로모) 지원, KK: 접두어로 다른 여행 조각을 엔딩에 쓰기. 남은 숙제: 한 장소 2초 이상 단일 샷 금지(섹션 안에서 0.5~1초로 앵글 바꾸기), 공통 LUT 1개로 색 통일, 엔딩 문구 박자 순차 등장, 위치 칩·진행 점 2배.
- 2026-11-30 한장면: example_okinawa.py — ① 원본 현장음 SFX 믹스(물속 소리·입수 소리를 해당 컷 위치에 adelay로) ② 하이라이트 직전 0.35초 음악 드롭 ③ 엔딩 문구 순차 등장(end1→0.5초 뒤 end2) ④ 컷별 시작 오프셋(4번째 값)으로 얼굴 나오는 구간 피하기 ⑤ 같은 오버레이가 이어지는 컷은 하나로 합쳐 깜빡임 방지(단, 다음 컷에 다시 붙으면 페이드 재시작 — 다음엔 챕터 라벨을 구간 전체 1개로). 남은 숙제: 트루 피크 +0.5dBFS → alimiter 0.9로 부족, loudnorm TP=-1 추가 필요 / 챕터 라벨·위치 칩 1.5배 / 현장음 게인 더 크게.
- 2026-11-09 이한결: 하단 노란 진행 바(spec progress, 기본 켬) + vo_span(멘트 하나를 여러 컷에 걸쳐 깔아 한 컷을 길게 끌지 않음) + 컷별 minspeed(정지 피사체 슬로모)·cap_y(자막 높이). 예시 example_prague.py. 검수용 1초 프레임 시트는 /home/claude/reel/fsheet.py 방식(영상 경로, 출력 jpg).
- 2026-11-09 2회차 이한결: 휩 전환(컷 경계 앞뒤 2~3프레임 가로 모션 블러 dblur, 플래시 없는 컷에 기본 적용, spec/컷 whip=False로 끔). 예시 example_berlin.py. 성우가 길면 로컬 atempo 1.12로 30초 안에 맞춤(vo/be_a3).
