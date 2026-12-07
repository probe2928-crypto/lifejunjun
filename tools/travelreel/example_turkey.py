"""튀르키예 '5일, 이 4장면' 리스트형 숏츠 (2026-12-07 한장면).
12/2 검토 지적 반영: 컷 0.5~1.25초(한 장면 2초 이상 단일 샷 금지, 섹션당 앵글 2~5개), 훅 컷 본편 재사용 금지,
간판으로 확인된 지명만(호텔 술탄아흐메트 간판·알라차트 간판), look.match_groups(낮·노을·밤 따로 색 맞춤),
위치 칩·진행 점 2배, 엔딩 2.5초 + 문구 0.5초 순차 등장, 컷 길이 120BPM 반박(0.25초) 배수.
사용: python3 example_turkey.py SEG_DIR music.wav AB KK_2592.mp4 → trA.mp4, trB.mp4
"""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import look
S = sys.argv[1].rstrip('/') + '/'
MUSIC = sys.argv[2]
KKF = sys.argv[4]
F = '/home/claude/fonts/package/dist/public/static/Pretendard-'
def font(w, s): return ImageFont.truetype(F + w + '.otf', s)
W, H = 1080, 1920
YEL = (255, 214, 10)
def png(name, fn):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fn(d); im.save(name); return name
def ctext(d, y, txt, f, fill='white', box=None, pad=(30, 16)):
    b = d.textbbox((0, 0), txt, font=f); tw = b[2] - b[0]; x = (W - tw) // 2 - b[0]
    if box: d.rounded_rectangle((x + b[0] - pad[0], y + b[1] - pad[1], x + b[2] + pad[0], y + b[3] + pad[1]), radius=22, fill=box)
    d.text((x, y), txt, font=f, fill=fill, stroke_width=0 if box else 8, stroke_fill=(0, 0, 0, 210))
def chip(d, num, txt, place, total=4):
    # 2R: 위치·번호·진행 점을 상단 한 블록으로 합침(겹 레이어 줄이기), 제목 뒤 반투명 박스
    f = font('Black', 88); y = 300
    b = d.textbbox((0, 0), txt, font=f); tw = b[2] - b[0]
    tot = 132 + 24 + tw; x = (W - tot) // 2
    d.rounded_rectangle((x - 26, y - 20, x + tot + 34, y + 152), radius=40, fill=(0, 0, 0, 150))
    d.ellipse((x, y, x + 132, y + 132), fill=YEL)
    nf = font('Black', 96); nb = d.textbbox((0, 0), str(num), font=nf)
    d.text((x + 66 - (nb[2] + nb[0]) // 2, y + 66 - (nb[3] + nb[1]) // 2), str(num), font=nf, fill='black')
    d.text((x + 156, y + 66 - (b[3] + b[1]) // 2), txt, font=f, fill='white')
    pf = font('Bold', 58); pt = '📍 ' if False else ''
    pb = d.textbbox((0, 0), place, font=pf); px = (W - (pb[2] - pb[0]) - 60) // 2; py = y + 186
    d.ellipse((px, py + 14, px + 40, py + 54), fill=YEL); d.ellipse((px + 13, py + 27, px + 27, py + 41), fill='black')
    d.text((px + 60, py), place, font=pf, fill='white', stroke_width=6, stroke_fill=(0, 0, 0, 200))
    r = 24; gap = 80; x0 = W // 2 - (total - 1) * gap // 2; yy = py + 120
    for i in range(total):
        c = YEL if i < num else (255, 255, 255, 150)
        d.ellipse((x0 + i * gap - r, yy - r, x0 + i * gap + r, yy + r), fill=c, outline=(0, 0, 0, 140), width=3)
def sub(d, txt): ctext(d, 1240, txt, font('Black', 100), fill='white', box=(0, 0, 0, 165), pad=(36, 22))
os.makedirs('ov', exist_ok=True)
O = {}
# A=질문형(바다), B=숫자형(노을)
O['hookA'] = png('ov/hookA.png', lambda d: (ctext(d, 700, '튀르키예에', font('Black', 140), box=(0, 0, 0, 120), pad=(30, 14)), ctext(d, 900, '이런 바다가?', font('Black', 150), fill='black', box=YEL)))
O['hookB'] = png('ov/hookB.png', lambda d: (ctext(d, 700, '튀르키예 5일', font('Black', 140)), ctext(d, 900, '저장각 4곳', font('Black', 150), fill='black', box=YEL)))
for n, t, pl in [(1, '모스크 뷰', '이스탄불 술탄아흐메트'), (2, '이스탄불 노을', '이스탄불'), (3, '튀르키예 바다', '튀르키예 · 8월 말'), (4, '알라차트 밤골목', '알라차트 · 튀르키예')]:
    O[f'c{n}'] = png(f'ov/c{n}.png', lambda d, n=n, t=t, pl=pl: chip(d, n, t, pl))
SUBS = {'s1': '조식 테라스에서 본 뷰', 's2': '저녁 7시 반 노을', 's3': '8월 말 바다 색', 's4': '밤 9시, 골목마다 조명', 's5': '저장해두고 가요'}
for k, v in SUBS.items(): O[k] = png(f'ov/{k}.png', lambda d, v=v: sub(d, v))
def grad(d):
    for y in range(H):
        a = int(160 * max(0.0, 1 - abs(y - 960) / 760) ** 1.2); d.line((0, y, W, y), fill=(0, 0, 0, a))
O['end1'] = png('ov/end1.png', lambda d: (grad(d), ctext(d, 560, '튀르키예 다음 바다는', font('Black', 96)), ctext(d, 730, '코타키나발루', font('Black', 140), fill='black', box=YEL)))
O['end2'] = png('ov/end2.png', lambda d: (ctext(d, 990, '27년 2월 말 3박 4일 동행', font('ExtraBold', 76), box=(0, 0, 0, 160), pad=(26, 14)),
                                          ctext(d, 1150, '관심 신청 → 프로필', font('Black', 86), fill='black', box=(255, 255, 255))))

LOOK = look.match_groups(S, {'day': ['hA', 'i1', 'i1b', 'i2', 'a1', 'a2', 'a3', 'a4', 'a5'], 'sunset': ['hB', 'i5', 'i5b'],
                             'night': ['n1', 'n2', 'n2b', 'n3', 'n4', 'n5']}, lut=S + 'travel.cube', wb={'day': 0.15, 'sunset': 0.3, 'night': 0.3})
def C(n, s=None):
    r = [(f'c{n}', 0, None)]
    if s: r.append((s, 0, None))
    return r
# (seg, dur, overlays, start, extra_filter, speed) — 2R: 모든 컷 0.5초(120BPM 한 박) 배수, 섹션 첫 컷은 정박
SEC1 = [('i1', 1.0, C(1, 's1'), 1.0, ''), ('i2', 1.0, C(1, 's1'), 1.2, ''), ('i1b', 1.0, C(1), 1.4, 'crop=iw*0.7:ih*0.7:iw*0.3:ih*0.12,scale=1080:1920')]
SEC2 = [('i5', 1.0, C(2, 's2'), 0.3, ''), ('i5b', 1.0, C(2, 's2'), 1.2, 'crop=iw*0.72:ih*0.72:iw*0.14:ih*0.1,scale=1080:1920')]
SEC3 = [('a1', 1.0, C(3, 's3'), 0.8, ''), ('a2', 0.5, C(3, 's3'), 1.2, 'crop=iw*0.82:ih*0.82:iw*0.09:0,scale=1080:1920'),
        ('a3', 0.5, C(3, 's3'), 0.9, ''), ('a4', 0.5, C(3), 1.6, 'eq=brightness=-0.06:contrast=1.05'), ('a5', 1.0, C(3, 's3'), 0.6, '')]
NIGHT5 = 'rotate=0.1,scale=iw*1.22:-2,crop=1080:1920,eq=saturation=0.8'
SEC4 = [('n2', 1.5, C(4), 0.2, ''), ('n5', 0.5, C(4), 0.3, NIGHT5), ('n3', 0.5, C(4, 's4'), 0.6, ''),
        ('n2b', 0.5, C(4, 's4'), 1.7, 'crop=iw*0.75:ih*0.75:iw*0.12:ih*0.05,scale=1080:1920'), ('n4', 1.5, C(4, 's5'), 0.5, '')]
END = [('KK', 3.5, [('end1', 0.034, None), ('end2', 0.534, None)], 0.0, '', 0.42)]
A = [('hA', 1.5, [('hookA', 0, None)], 0.6, '')] + SEC1 + SEC2 + SEC3 + SEC4 + END
B = [('hB', 1.5, [('hookB', 0, None)], 0.4, 'crop=iw:ih*0.84:0:0,scale=-2:1920,crop=1080:1920')] + SEC1 + SEC2 + SEC3 + SEC4 + END
FLASH = {'i1', 'i5', 'a1', 'n2', 'KK'}
SFX = {'hA': 4.0, 'a1': 6.0, 'a3': 3.5}
KKLOOK = 'eq=contrast=1.04:saturation=1.05'

def build(tl, out):
    inputs = []; fc = []; t = 0; ovs = []; starts = {}; endst = None
    for k, item in enumerate(tl):
        seg, dur, ol, ss, ex = item[:5]; sp = item[5] if len(item) > 5 else 1.0
        src = KKF if seg == 'KK' else S + seg + '.mp4'
        inputs += ['-i', src]
        z = 0.06 if k == 0 else 0.045
        fl = f",eq=brightness='if(lt(t,0.067),0.35,0)':eval=frame" if (seg in FLASH and k) else ''
        lk = KKLOOK if seg == 'KK' else LOOK.get(seg, '')
        exf = ''.join(',' + x for x in (lk, ex) if x)
        spf = f',setpts=PTS/{sp}' if sp != 1.0 else ''
        fc.append(f"[{k}:v]trim={ss}:{ss+dur*sp},setpts=PTS-STARTPTS{spf}{exf},scale=w='trunc(1080*(1+{z}*t/{dur})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=end_frame={round(dur*30)}{fl}[v{k}]")
        for key, s0, e in ol: ovs.append((key, t + s0, t + dur if e is None else t + e))
        if seg == 'KK': endst = t
        starts[seg] = (k, t, ss, dur); t += dur
    n = len(tl)
    fc.append(''.join(f'[v{k}]' for k in range(n)) + f'concat=n={n}:v=1:a=0[base]')
    m = []
    for key in dict.fromkeys(k for k, _, _ in ovs):
        for _, s0, e in sorted((x for x in ovs if x[0] == key), key=lambda x: x[1]):
            if m and m[-1][0] == key and s0 - m[-1][2] < 0.01: m[-1] = (key, m[-1][1], max(e, m[-1][2]))
            else: m.append((key, s0, e))
    cur = 'base'; idx = n
    for j, (key, s0, e) in enumerate(m):
        inputs += ['-loop', '1', '-t', str(t), '-i', O[key]]
        fc.append(f"[{cur}][{idx}:v]overlay=0:0:enable='between(t,{s0:.3f},{e:.3f})'[x{j}]"); cur = f'x{j}'; idx += 1
    fc.append(f"[{cur}]null[vout]")
    inputs += ['-ss', '2.0', '-i', MUSIC]; mi = idx; idx += 1
    drop = starts['n2'][1]
    fc.append(f"[{mi}:a]atrim=0:{t},asetpts=PTS-STARTPTS,volume='if(between(t,{drop-0.35},{drop}),0.08,if(gte(t,{endst}),0.75,1))':eval=frame,afade=out:st={t-0.5}:d=0.5[mus]")
    mix = ['[mus]']
    for seg, g in SFX.items():
        if seg not in starts: continue
        k, t0, ss, dur = starts[seg]; ai = idx; idx += 1
        inputs += ['-i', S + seg + '.wav']
        fc.append(f"[{ai}:a]atrim={ss}:{ss+dur},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume={g},afade=in:d=0.06,afade=out:st={dur-0.2}:d=0.2,adelay={int(t0*1000)}|{int(t0*1000)}[s{k}]")
        mix.append(f'[s{k}]')
    fc.append(''.join(mix) + f"amix=inputs={len(mix)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.79:level=false:attack=2:release=40[aout]")
    cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]', '-t', str(t),
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True); print(out, t)
if __name__ == '__main__':
    which = sys.argv[3] if len(sys.argv) > 3 else 'AB'
    if 'A' in which: build(A, 'trA.mp4')
    if 'B' in which: build(B, 'trB.mp4')
