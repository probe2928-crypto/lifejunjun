"""편 전체 한 가지 룩(공통 LUT) + 컷별 노출·채도 자동 맞춤 (2026-12-04 한장면).
12/2 발리 검토 공통 지적 ④ '색이 장면마다 다름(논 과채도·원숭이 노랑)' 해결용.

1) make_lut(path): 여행 숏츠용 3D LUT(.cube 33^3) — 그림자 살짝 청록, 하이라이트 따뜻하게,
   하늘·바다 파랑 채도 +, 피부·노랑 채도 억제(원숭이 노랑·논 과채도 방지), S커브 약하게.
2) measure(seg): 조각 영상의 중간 3프레임에서 평균 밝기(Y)·채도·색온도(B-R) 측정.
3) match_filters(segs, target=None): 모든 조각을 목표값(기본: 조각들 중앙값)에 맞추는
   컷별 ffmpeg 필터 문자열 {seg: "eq=...,colorbalance=...,lut3d=..."} 반환.
   example_*.py 의 컷별 extra_filter 대신(또는 앞에) 붙여 쓰면 된다.

사용: python3 look.py SEG_DIR [out.cube]  → 측정표 출력 + filters.json 저장
"""
import json, os, subprocess, sys, statistics
import numpy as np

N = 33


def _curve(x):  # 약한 S커브: 원본 85% + smoothstep 15%
    return 0.85 * x + 0.15 * x * x * (3 - 2 * x)


def make_lut(path, style='travel'):
    """style='travel'(바다·하늘 위주, 노랑/주황 -12%) | 'food'(2026-12-26 한장면: 먹방 편 — 국물·소스·튀김의
    주황/빨강 채도 +10%, 채소 초록 +8%, 파랑 그대로, 하이라이트 조금 더 따뜻하게. travel LUT를 음식에 쓰면
    국물이 회색빛·소스가 탁해짐)"""
    g = np.linspace(0, 1, N)
    lines = [f'TITLE "lifejunjun_{style}"', f'LUT_3D_SIZE {N}']
    food = style == 'food'
    for b in g:          # .cube 순서: R이 가장 빨리 변함
        for gg in g:
            for r in g:
                rgb = np.array([r, gg, b])
                y = 0.2126 * r + 0.7152 * gg + 0.0722 * b
                # 그림자 청록 / 하이라이트 따뜻
                sh = (1 - y) ** 2 * (0.02 if food else 0.035); hi = y ** 2 * (0.045 if food else 0.03)
                rgb = rgb + np.array([-sh + hi, sh * 0.4, sh - hi * 0.8])
                # 채도: 파랑·청록 +, 노랑·주황(피부·논 과채도) -
                mx, mn = rgb.max(), rgb.min(); c = mx - mn
                if c > 1e-4:
                    hue = (np.degrees(np.arctan2(np.sqrt(3) * (rgb[1] - rgb[2]), 2 * rgb[0] - rgb[1] - rgb[2])) + 360) % 360
                    if food:
                        k = 1.10 if (hue <= 50 or hue >= 340) else 1.08 if 75 <= hue <= 160 else 1.0
                    elif 170 <= hue <= 250: k = 1.12
                    elif 30 <= hue <= 75: k = 0.88
                    else: k = 1.0
                    yy = 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
                    rgb = yy + (rgb - yy) * k
                rgb = np.clip(_curve(np.clip(rgb, 0, 1)), 0, 1)
                lines.append('%.5f %.5f %.5f' % tuple(rgb))
    with open(path, 'w') as f: f.write('\n'.join(lines) + '\n')
    return path


def measure(seg):
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', seg],
                             capture_output=True, text=True).stdout.strip() or 1)
    vals = []
    for t in (d * 0.25, d * 0.5, d * 0.75):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', seg, '-frames:v', '1',
                              '-vf', 'scale=96:-2', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        if not raw: continue
        a = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(float) / 255
        y = a @ np.array([0.2126, 0.7152, 0.0722])
        sat = (a.max(1) - a.min(1)).mean()
        vals.append((y.mean(), sat, (a[:, 2] - a[:, 0]).mean()))
    if not vals: return None
    v = np.array(vals).mean(0)
    return {'y': round(float(v[0]), 3), 'sat': round(float(v[1]), 3), 'cool': round(float(v[2]), 3)}


def match_filters(segs, lut=None, target=None, wb_scale=0.5):
    m = {s: measure(s) for s in segs}
    ok = {s: v for s, v in m.items() if v}
    if not target:
        target = {k: statistics.median(v[k] for v in ok.values()) for k in ('y', 'sat', 'cool')}
    out = {}
    for s, v in ok.items():
        br = max(-0.08, min(0.08, (target['y'] - v['y']) * 0.8))          # 노출 차이 80%만 보정
        sa = max(0.8, min(1.2, target['sat'] / max(v['sat'], 1e-3)))     # 채도 ±20% 안에서
        wb = max(-0.06, min(0.06, (v['cool'] - target['cool']) * wb_scale))   # 색온도: 차가우면 +R
        f = f'eq=brightness={br:.3f}:saturation={sa:.3f},colorbalance=rm={wb:.3f}:bm={-wb:.3f}'
        if lut: f += f",lut3d='{lut}'"
        out[os.path.basename(s)] = {'measure': v, 'filter': f}
    return target, out


def match_groups(seg_dir, groups, lut=None, wb=None):
    """(2026-12-07 한장면) 그룹별 목표 매칭: 낮·노을·밤을 한 중앙값에 맞추면 밤이 들뜨고 바다가 누레진다.
    groups={'day': ['a1', ...], 'night': [...]} → 그룹마다 따로 중앙값에 맞춘다.
    wb={'day': 0.15} 처럼 그룹별 색온도 보정 강도(기본 0.5, 바다·하늘 위주 낮 컷은 0.1~0.2 권장).
    반환: {seg이름(확장자 없음): filter}"""
    res = {}
    for g, names in groups.items():
        segs = [os.path.join(seg_dir, n + '.mp4') for n in names]
        _, out = match_filters(segs, lut, wb_scale=(wb or {}).get(g, 0.5))
        for k, v in out.items(): res[k[:-4]] = v['filter']
    return res


if __name__ == '__main__':
    seg_dir = sys.argv[1]; cube = sys.argv[2] if len(sys.argv) > 2 else os.path.join(seg_dir, 'travel.cube')
    make_lut(cube)
    segs = sorted(os.path.join(seg_dir, f) for f in os.listdir(seg_dir) if f.endswith('.mp4'))
    target, out = match_filters(segs, cube)
    print('목표', target)
    for k, v in out.items(): print(k, v['measure'], '→', v['filter'])
    json.dump({'target': target, 'cuts': out}, open(os.path.join(seg_dir, 'filters.json'), 'w'), ensure_ascii=False, indent=1)
