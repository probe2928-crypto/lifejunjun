"""발리 '처음이면 이 5곳' 리스트형 숏츠 (2026-12-02 한장면).
엔진 개선: 리스트 진행 점(●●○○○)을 번호 칩 아래에 고정 + 섹션 첫 컷 2프레임 화이트 플래시
+ loudnorm(-14 LUFS, TP -1) 마스터 + 현장음(파도·폭포) 믹스.
사용: python3 example_bali.py SEG_DIR music.wav AB KK_SEG_DIR/  → baliA.mp4, baliB.mp4
"""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
S = sys.argv[1].rstrip('/') + '/'
MUSIC = sys.argv[2]
F = '/home/claude/fonts/package/dist/public/static/Pretendard-'
def font(w, s): return ImageFont.truetype(F + w + '.otf', s)
W, H = 1080, 1920
YEL = (255, 214, 10)
def png(name, fn):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fn(d); im.save(name); return name
def ctext(d, y, txt, f, fill='white', box=None, pad=(30, 16)):
    b = d.textbbox((0, 0), txt, font=f); tw = b[2] - b[0]; th = b[3] - b[1]; x = (W - tw) // 2 - b[0]
    if box: d.rounded_rectangle((x + b[0] - pad[0], y + b[1] - pad[1], x + b[2] + pad[0], y + b[3] + pad[1]), radius=20, fill=box)
    d.text((x, y), txt, font=f, fill=fill, stroke_width=0 if box else 7, stroke_fill=(0, 0, 0, 210))
def chip(d, num, txt, total=5):
    # 1.5배 번호 칩 + 아래 진행 점 (지난 회차 숙제: 챕터 라벨 1.5배·구간 고정)
    f = font('Black', 96); y = 380
    b = d.textbbox((0, 0), txt, font=f); tw = b[2] - b[0]
    tot = 140 + 26 + tw; x = (W - tot) // 2
    d.ellipse((x, y, x + 140, y + 140), fill=YEL)
    nf = font('Black', 100); nb = d.textbbox((0, 0), str(num), font=nf)
    d.text((x + 70 - (nb[2] + nb[0]) // 2, y + 70 - (nb[3] + nb[1]) // 2), str(num), font=nf, fill='black')
    d.text((x + 166, y + 70 - (b[3] + b[1]) // 2), txt, font=f, fill='white', stroke_width=7, stroke_fill=(0, 0, 0, 200))
    r = 16; gap = 54; x0 = W // 2 - (total - 1) * gap // 2; yy = y + 186
    for i in range(total):
        c = YEL if i < num else (255, 255, 255, 140)
        d.ellipse((x0 + i * gap - r, yy - r, x0 + i * gap + r, yy + r), fill=c, outline=(0, 0, 0, 120), width=2)
def sub(d, txt): ctext(d, 1150, txt, font('Black', 98), fill='white', box=(0, 0, 0, 165), pad=(34, 20))
def loc(d):
    f = font('SemiBold', 46); t = '발리 · 인도네시아'
    b = d.textbbox((0, 0), t, font=f); d.rounded_rectangle((60, 240, 60 + b[2] + 92, 316), radius=38, fill=(0, 0, 0, 125))
    d.ellipse((84, 260, 116, 292), fill=YEL); d.ellipse((94, 270, 106, 282), fill='black')
    d.text((130, 248), t, font=f, fill='white')
os.makedirs('ov', exist_ok=True)
O = {}
O['hookA'] = png('ov/hookA.png', lambda d: (ctext(d, 690, '발리 처음이면', font('Black', 132)), ctext(d, 885, '이 5곳은 꼭', font('Black', 144), fill='black', box=YEL)))
O['hookB'] = png('ov/hookB.png', lambda d: (ctext(d, 690, '발리 바다 색,', font('Black', 132)), ctext(d, 885, '실화?', font('Black', 160), fill='black', box=YEL)))
for k, (n, t) in enumerate([(1, '계단식 논'), (2, '정글 폭포'), (3, '블루라군'), (4, '원숭이 숲'), (5, '타나롯 사원')]):
    O[f'c{n}'] = png(f'ov/c{n}.png', lambda d, n=n, t=t: chip(d, n, t))
SUBS = {'s1': '입장료 5만 루피아', 's2': '정글 속 숨은 폭포', 's3': '스노클링 명소', 's4': '소지품 꼭 챙기기', 's5': '16세기 바다 위 사원', 's6': '저장해두고 가요'}
for k, v in SUBS.items(): O[k] = png(f'ov/{k}.png', lambda d, v=v: sub(d, v))
O['loc'] = png('ov/loc.png', loc)
def endov(d):
    # 화면 전체 부드러운 그라데이션(경계선 없이) + 정보 한 번에
    for y in range(H):
        a = int(150 * max(0.0, 1 - abs(y - 960) / 760) ** 1.2); d.line((0, y, W, y), fill=(0, 0, 0, a))
    ctext(d, 560, '다음 바다는', font('Black', 116))
    ctext(d, 740, '코타키나발루', font('Black', 132), fill='black', box=YEL)
    ctext(d, 975, '2027년 2월 말 3박 4일', font('ExtraBold', 76))
    ctext(d, 1085, '3명 모이면 출발', font('ExtraBold', 76))
    ctext(d, 1235, '관심 신청 → 프로필', font('Black', 80), fill='black', box=(255, 255, 255))
O['end'] = png('ov/end.png', endov)

KK = sys.argv[4] if len(sys.argv) > 4 else ''
def C(n): return [(f'c{n}', 0, None)]
SAT = 'eq=saturation=0.86'
FALL = 'eq=contrast=1.14:brightness=-0.03:saturation=1.08'
MONK = 'scale=1210:-2,crop=1080:1920:65:0,eq=contrast=1.08'
# (seg, dur, overlays, start, extra_filter, speed)
RICE = [('r2', 1.5, C(1) + [('s1', 0, None)], 0.6, SAT), ('r3', 1.0, C(1) + [('s1', 0, None)], 0.2, SAT)]
FALLS = [('h2', 1.5, C(2) + [('s2', 0, None)], 0.6, FALL), ('w2', 1.0, C(2) + [('s2', 0, None)], 0.1, FALL)]
LAGA = [('b2', 1.5, C(3) + [('s3', 0, None)], 1.3, ''), ('b1', 1.0, C(3) + [('s3', 0, None)], 0.6, ''), ('b3', 1.0, C(3), 0.8, '')]
LAGB = [('b1', 1.5, C(3) + [('s3', 0, None)], 0.6, ''), ('b3', 1.0, C(3) + [('s3', 0, None)], 0.8, ''), ('b2', 1.0, C(3), 2.0, '')]
MONKEY = [('m2', 2.0, C(4) + [('s4', 0, None)], 0.8, MONK)]
TANAH = [('t1', 2.0, C(5) + [('s5', 0, None)], 0.4, ''), ('h1', 1.0, C(5) + [('s6', 0, None)], 0.8, '')]
END = [('KK:IMG_2592', 3.5, [('end', 0, None)], 0.0, '', 0.42)]
A = [('t2', 1.5, [('hookA', 0, None)], 0.2, '')] + RICE + FALLS + LAGA + MONKEY + TANAH + END
B = [('b2', 1.5, [('hookB', 0, None)], 1.3, '')] + RICE + FALLS + LAGB + MONKEY + TANAH + END
FLASH = {'r2', 'h2', 'b2', 'b1', 'm2', 't1', 'KK:IMG_2592'}
SFX = {'t2': 0.9, 'h2': 0.7, 'h1': 0.8}

def build(tl, out):
    inputs = []; fc = []; t = 0; ovs = []; starts = {}; endst = None
    for k, item in enumerate(tl):
        seg, dur, ol, ss, ex = item[:5]; sp = item[5] if len(item) > 5 else 1.0
        src = (KK + seg[3:] + '.mp4') if seg.startswith('KK:') else S + seg + '.mp4'
        inputs += ['-i', src]
        z = 0.06 if k == 0 else 0.045
        fl = f",eq=brightness='if(lt(t,0.067),0.35,0)':eval=frame" if (seg in FLASH and k) else ''
        exf = (',' + ex) if ex else ''
        spf = f',setpts=PTS/{sp}' if sp != 1.0 else ''
        fc.append(f"[{k}:v]trim={ss}:{ss+dur*sp},setpts=PTS-STARTPTS{spf}{exf},scale=w='trunc(1080*(1+{z}*t/{dur})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,fps=30{fl}[v{k}]")
        for key, s0, e in ol: ovs.append((key, t + s0, t + dur if e is None else t + e))
        if seg.startswith('KK:'): endst = t
        starts[seg] = (k, t, ss, dur); t += dur
    n = len(tl)
    fc.append(''.join(f'[v{k}]' for k in range(n)) + f'concat=n={n}:v=1:a=0[base]')
    # 같은 오버레이가 이어지는 구간은 키별로 합쳐 컷마다 다시 뜨는 깜빡임을 없앤다
    m = []
    for key in dict.fromkeys(k for k, _, _ in ovs):
        for _, s0, e in sorted((x for x in ovs if x[0] == key), key=lambda x: x[1]):
            if m and m[-1][0] == key and s0 - m[-1][2] < 0.01: m[-1] = (key, m[-1][1], max(e, m[-1][2]))
            else: m.append((key, s0, e))
    m.append(('loc', 1.5, endst))
    cur = 'base'; idx = n
    for j, (key, s0, e) in enumerate(m):
        inputs += ['-loop', '1', '-t', str(t), '-i', O[key]]
        # 페이드 없이 즉시 표시(첫 프레임부터 불투명)
        fc.append(f"[{cur}][{idx}:v]overlay=0:0:enable='between(t,{s0},{e})'[x{j}]"); cur = f'x{j}'; idx += 1
    fc.append(f"[{cur}]null[vout]")
    inputs += ['-ss', '2.0', '-i', MUSIC]; mi = idx; idx += 1
    drop = starts['t1'][1]
    fc.append(f"[{mi}:a]atrim=0:{t},asetpts=PTS-STARTPTS,volume='if(between(t,{drop-0.35},{drop}),0.08,if(gte(t,{endst}),0.7,1))':eval=frame,afade=out:st={t-0.5}:d=0.5[mus]")
    mix = ['[mus]']
    for seg, g in SFX.items():
        if seg not in starts: continue
        k, t0, ss, dur = starts[seg]; ai = idx; idx += 1
        inputs += ['-i', S + seg + '.wav']
        fc.append(f"[{ai}:a]atrim={ss}:{ss+dur},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume={g},afade=in:d=0.06,afade=out:st={dur-0.2}:d=0.2,adelay={int(t0*1000)}|{int(t0*1000)}[s{k}]")
        mix.append(f'[s{k}]')
    fc.append(''.join(mix) + f"amix=inputs={len(mix)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]', '-t', str(t),
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True); print(out, t)
if __name__ == '__main__':
    which = sys.argv[3] if len(sys.argv) > 3 else 'AB'
    if 'A' in which: build(A, 'baliA.mp4')
    if 'B' in which: build(B, 'baliB.mp4')
