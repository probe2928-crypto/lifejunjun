"""베트남 '아침 2번, 둘 다 쌀국수' 먹방 리스트형 숏츠 (2026-12-26 한장면). example_turkey.py 기반.
바뀐 점: look.make_lut(style='food') 음식 룩, 진행 점 3개, 엔딩 KK 선명한 컷 3개(바다·랍스터·바다) 정속 3.5초.
사용: python3 example_vietnam.py SEG_DIR music.wav AB → vnA.mp4, vnB.mp4 (KK1~3은 SEG_DIR 안)
(아래는 터키 편 원래 설명)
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
def chip(d, num, txt, place, total=3):
    # 2R: 위치·번호·진행 점을 상단 한 블록으로 합침(겹 레이어 줄이기), 제목 뒤 반투명 박스
    f = font('Black', 88); y = 300
    b = d.textbbox((0, 0), txt, font=f); tw = b[2] - b[0]
    tot = 132 + 24 + tw; x = (W - tot) // 2
    d.rounded_rectangle((x - 26, y - 20, x + tot + 34, y + 152), radius=40, fill=(0, 0, 0, 150))
    d.ellipse((x, y, x + 132, y + 132), fill=YEL)
    nf = font('Black', 96); nb = d.textbbox((0, 0), str(num), font=nf)
    d.text((x + 66 - (nb[2] + nb[0]) // 2, y + 66 - (nb[3] + nb[1]) // 2), str(num), font=nf, fill='black')
    d.text((x + 156, y + 66 - (b[3] + b[1]) // 2), txt, font=f, fill='white')
    pf = font('Bold', 72); pt = '📍 ' if False else ''
    pb = d.textbbox((0, 0), place, font=pf); px = (W - (pb[2] - pb[0]) - 60) // 2; py = y + 186
    d.ellipse((px, py + 14, px + 40, py + 54), fill=YEL); d.ellipse((px + 13, py + 27, px + 27, py + 41), fill='black')
    d.text((px + 60, py), place, font=pf, fill='white', stroke_width=6, stroke_fill=(0, 0, 0, 200))
    r = 30; gap = 96; x0 = W // 2 - (total - 1) * gap // 2; yy = py + 120
    for i in range(total):
        c = YEL if i < num else (255, 255, 255, 150)
        d.ellipse((x0 + i * gap - r, yy - r, x0 + i * gap + r, yy + r), fill=c, outline=(0, 0, 0, 140), width=3)
def sub(d, txt): ctext(d, 1240, txt, font('Black', 100), fill='white', box=(0, 0, 0, 165), pad=(36, 22))
os.makedirs('ov', exist_ok=True)
O = {}
# A=숫자형, B=질문형
O['hookA'] = png('ov/hookA.png', lambda d: (ctext(d, 700, '베트남 아침 2번', font('Black', 140), box=(0, 0, 0, 120), pad=(30, 14)), ctext(d, 900, '둘 다 쌀국수', font('Black', 150), fill='black', box=YEL)))
O['hookB'] = png('ov/hookB.png', lambda d: (ctext(d, 700, '베트남 아침은', font('Black', 140), box=(0, 0, 0, 120), pad=(30, 14)), ctext(d, 900, '뭐 먹어요?', font('Black', 150), fill='black', box=YEL)))
for n, t in [(1, '첫날 아침 쌀국수'), (2, '점심 두부튀김'), (3, '둘째 날 또 쌀국수')]:
    O[f'c{n}'] = png(f'ov/c{n}.png', lambda d, n=n, t=t: chip(d, n, t, '베트남'))
SUBS = {'s0': '새벽 2시 반 도착', 's1': '아침 9시, 첫 끼', 's1b': '채소 듬뿍 넣고', 's1c': '칠리소스 한 스푼',
        's2': '점심 12시', 's2b': '파 듬뿍 두부튀김', 's3': '다음 날 아침도', 's3b': '결국 또 쌀국수'}
for k, v in SUBS.items(): O[k] = png(f'ov/{k}.png', lambda d, v=v: sub(d, v))
def grad(d):
    for y in range(H):
        a = int(160 * max(0.0, 1 - abs(y - 960) / 760) ** 1.2); d.line((0, y, W, y), fill=(0, 0, 0, a))
O['end1'] = png('ov/end1.png', lambda d: (grad(d), ctext(d, 560, '쌀국수 다음은', font('Black', 96)), ctext(d, 730, '코타키나발루 바다', font('Black', 130), fill='black', box=YEL)))
O['end2'] = png('ov/end2.png', lambda d: (ctext(d, 990, '27년 2월 말 3박 4일 동행', font('ExtraBold', 76), box=(0, 0, 0, 160), pad=(26, 14)),
                                          ctext(d, 1150, '관심 신청 → 프로필', font('Black', 86), fill='black', box=(255, 255, 255))))
LOOK = {}
LOOK.update(look.match_groups(S, {'food': ['hA', 'hB', 'p1', 'h1', 'h2', 'h3', 'c1', 't1', 'q1', 'q2']}, lut=S + 'food.cube', wb={'food': 0.1}))
LOOK.update(look.match_groups(S, {'night': ['n1', 'n2']}, wb={'night': 0.2}))
for k in ('q1', 'q2', 'hB'): LOOK[k] += ',colorbalance=rm=-0.04:bm=-0.02:gm=0.02'
LOOK['t1'] += ',eq=saturation=0.88'
LOOK['s1'] = 'eq=contrast=1.05:saturation=1.08'
for k in ('KK4', 'KK2'): LOOK[k] = 'eq=contrast=1.04:saturation=1.06'
def C(n, s=None):
    r = [(f'c{n}', 0, None)]
    if s: r.append((s, 0, None))
    return r
Z = 'crop=iw*0.72:ih*0.72:iw*0.14:ih*0.14,scale=1080:1920'
INTRO = [('n1', 0.5, [('s0', 0, None)], 1.7, 'hqdn3d=4:3:6:6,eq=brightness=0.05')]
SEC1 = [('p1', 1.0, C(1, 's1'), 0.5, ''), ('p1', 0.5, C(1, 's1'), 2.2, Z), ('h1', 1.0, C(1, 's1b'), 0.8, ''), ('h1', 0.5, C(1, 's1b'), 2.4, Z), ('h2', 0.5, C(1, 's1b'), 1.5, ''),
        ('h3', 1.0, C(1, 's1b'), 0.8, ''), ('c1', 1.0, C(1, 's1c'), 1.8, ''), ('c1', 1.0, C(1, 's1c'), 3.0, 'crop=iw*0.8:ih*0.8:iw*0.1:ih*0.05,scale=1080:1920')]
SEC2 = [('s1', 0.5, C(2, 's2'), 0.5, ''), ('t1', 1.0, C(2, 's2'), 0.0, ''), ('t1', 0.5, C(2, 's2b'), 1.5, ''), ('t1', 1.5, C(2, 's2b'), 1.8, '')]
SEC3 = [('q1', 1.0, C(3, 's3'), 0.0, ''), ('q1', 0.5, C(3, 's3'), 1.5, Z), ('q1', 0.5, C(3, 's3b'), 2.0, ''), ('q2', 1.5, C(3, 's3b'), 0.5, '')]
END = [('KK4', 1.0, [('end1', 0.034, None)], 0.3, ''), ('KK2', 1.5, [('end1', 0, None), ('end2', 0.0, None)], 0.0, '')]
A = [('hA', 1.5, [('hookA', 0, None)], 1.0, 'crop=iw*0.88:ih*0.88:iw*0.06:ih*0.06,scale=1080:1920')] + INTRO + SEC1 + SEC2 + SEC3 + END
B = [('hB', 1.5, [('hookB', 0, None)], 1.2, '')] + INTRO + SEC1 + SEC2 + SEC3 + END
FLASH = set()  # 2R: 화이트 플래시가 '노출 튐'으로 보인다는 지적 → 하드컷
SFX = {'hA': 5.0, 'c1': 5.0, 'q1': 4.0}
DROP = 'p1'

def build(tl, out):
    inputs = []; fc = []; t = 0; ovs = []; starts = {}; endst = None
    for k, item in enumerate(tl):
        seg, dur, ol, ss, ex = item[:5]; sp = item[5] if len(item) > 5 else 1.0
        src = S + seg + '.mp4'
        inputs += ['-i', src]
        z = 0.06 if k == 0 else 0.045
        fl = f",eq=brightness='if(lt(t,0.067),0.35,0)':eval=frame" if (seg in FLASH and k) else ''
        lk = LOOK.get(seg, '')
        exf = ''.join(',' + x for x in (lk, ex) if x)
        spf = f',setpts=PTS/{sp}' if sp != 1.0 else ''
        fc.append(f"[{k}:v]trim={ss}:{ss+dur*sp},setpts=PTS-STARTPTS{spf}{exf},scale=w='trunc(1080*(1+{z}*t/{dur})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=end_frame={round(dur*30)}{fl}[v{k}]")
        for key, s0, e in ol: ovs.append((key, t + s0, t + dur if e is None else t + e))
        if seg == 'KK4': endst = t
        starts.setdefault(seg, (k, t, ss, dur)); t += dur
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
    drop = starts[DROP][1]
    # 2R: 현장음(SFX) 구간은 음악 0.55배로 덕킹
    duck = '+'.join(f"between(t,{starts[k][1]:.2f},{starts[k][1]+starts[k][3]:.2f})" for k in SFX if k in starts) or '0'
    fc.append(f"[{mi}:a]atrim=0:{t},asetpts=PTS-STARTPTS,volume='if(between(t,{drop-0.35},{drop}),0.08,if(gte(t,{endst}),0.75,if({duck},0.55,1)))':eval=frame,afade=out:st={t-0.08}:d=0.08[mus]")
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
    if 'A' in which: build(A, 'vnA.mp4')
    if 'B' in which: build(B, 'vnB.mp4')
