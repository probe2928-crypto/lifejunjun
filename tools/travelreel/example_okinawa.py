import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
S='/mnt/user-data/uploads/여행영상/_한장면_미리보기/ok/seg/'
F='/home/claude/fonts/package/dist/public/static/Pretendard-'
def font(w,s): return ImageFont.truetype(F+w+'.otf',s)
W,H=1080,1920
def png(name, draw_fn):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); draw_fn(d,im); im.save(name); return name
def center_text(d,y,txt,f,fill='white',box=None,pad=(28,14)):
    b=d.textbbox((0,0),txt,font=f); tw=b[2]-b[0]; th=b[3]-b[1]
    x=(W-tw)//2
    if box: d.rounded_rectangle((x-pad[0],y-pad[1],x+tw+pad[0],y+th+pad[1]+b[1]),radius=18,fill=box)
    d.text((x,y),txt,font=f,fill=fill,stroke_width=0 if box else 6,stroke_fill=(0,0,0,200))
def chip(d,num,txt):
    f=font('ExtraBold',76); y=400
    b=d.textbbox((0,0),txt,font=f); tw=b[2]-b[0]
    total=110+20+tw; x=(W-total)//2
    d.ellipse((x,y-6,x+110,y+104),fill=(255,214,10))
    nb=d.textbbox((0,0),num,font=font('Black',76)); 
    d.text((x+55-(nb[2]-nb[0])//2-nb[0],y+2),num,font=font('Black',76),fill='black')
    d.text((x+130,y+4),txt,font=f,fill='white',stroke_width=6,stroke_fill=(0,0,0,190))
def sub(d,txt): center_text(d,1340,txt,font('ExtraBold',88),fill='white',box=(0,0,0,150))
def loc(d):
    f=font('SemiBold',46); t='오키나와 · 일본'
    b=d.textbbox((0,0),t,font=f); d.rounded_rectangle((60,250,60+b[2]+90,326),radius=38,fill=(0,0,0,120))
    d.ellipse((84,270,116,302),fill=(255,214,10)); d.ellipse((94,280,106,292),fill='black')
    d.text((130,260),t,font=f,fill='white')
os.makedirs('ov',exist_ok=True)
O={}
O['hookA']=png('ov/hookA.png',lambda d,i:(center_text(d,700,'이 물 색,',font('Black',130)),center_text(d,880,'실화?',font('Black',150),fill='black',box=(255,214,10))))
O['hookB']=png('ov/hookB.png',lambda d,i:(center_text(d,700,'오키나와 바다',font('Black',120)),center_text(d,880,'이 3개는 꼭',font('Black',140),fill='black',box=(255,214,10))))
O['c1']=png('ov/c1.png',lambda d,i:chip(d,'1','바다 동굴'))
O['c2']=png('ov/c2.png',lambda d,i:chip(d,'2','물고기 떼'))
O['c3']=png('ov/c3.png',lambda d,i:chip(d,'3','배 타고 풍덩'))
O['s1']=png('ov/s1.png',lambda d,i:sub(d,'물속으로 빛이 들어와요'))
O['s2']=png('ov/s2.png',lambda d,i:sub(d,'코앞까지 와요'))
O['s4']=png('ov/s4.png',lambda d,i:sub(d,'풍덩!'))
O['s3']=png('ov/s3.png',lambda d,i:sub(d,'바다 한가운데로'))
O['loc']=png('ov/loc.png',lambda d,i:loc(d))
def end(d,i):
    center_text(d,560,'다음 바다는',font('Black',110))
    center_text(d,730,'코타키나발루',font('Black',130),fill='black',box=(255,214,10))
    center_text(d,950,'2027년 2월 말',font('ExtraBold',84))
    center_text(d,1060,'3박 4일 · 3명 모이면 출발',font('ExtraBold',64))
    center_text(d,1210,'관심 신청 → 프로필 링크',font('ExtraBold',70),fill='black',box=(255,255,255))
O['end']=png('ov/end.png',end)
# timelines: list of (seg, dur, [overlays with (key, start_rel, end_rel or None)])
A=[('a1',1.5,[('hookA',0,None)]),('b1',1.0,[('c1',0,None)]),('c2',1.0,[('c1',0,None),('s1',0.1,None)]),('g5',1.0,[('c1',0,None),('s1',0,None)]),
   ('d1',1.5,[('c2',0,None)]),('d2',1.0,[('c2',0,None),('s2',0.1,None)]),('g3',1.0,[('c2',0,None),('s2',0,None)]),('d3',1.0,[]),('d4',1.0,[]),
   ('e1',1.5,[('c3',0,None),('s3',0.2,None)]),('g1',1.0,[('c3',0,None),('s3',0,None)]),('j1',1.0,[('c3',0,None)],0.5),('e2',1.0,[('c3',0,None),('s4',0.1,None)]),('f1',4.0,[('end1',0.15,None),('end2',0.65,None)])]
B=[('b1',1.5,[('hookB',0,None)]),('c2',1.0,[('c1',0,None),('s1',0.1,None)]),('g5',1.0,[('c1',0,None),('s1',0,None)]),
   ('d1',1.5,[('c2',0,None)]),('a1',1.5,[('c2',0,None)]),('d2',1.0,[('c2',0,None),('s2',0.1,None)]),('g3',1.0,[('c2',0,None),('s2',0,None)]),('d3',1.0,[]),
   ('e1',1.5,[('c3',0,None),('s3',0.2,None)]),('g1',1.0,[('c3',0,None),('s3',0,None)]),('j1',1.0,[('c3',0,None)],0.5),('e2',1.0,[('c3',0,None),('s4',0.1,None)]),('f1',4.0,[('end1',0.15,None),('end2',0.65,None)])]
SFX={'a1':(0,1.5,0.9),'j1':(0,1.0,0.5),'e2':(0,1.0,1.4)}
def build(tl,out,music):
    inputs=[];fc=[];t=0;ovs=[];starts={}
    for k,item in enumerate(tl):
        seg,dur,ol=item[:3]; ss=item[3] if len(item)>3 else 0
        inputs+=['-i',S+seg+'.mp4']
        z=0.035
        fc.append(f"[{k}:v]trim={ss}:{ss+dur},setpts=PTS-STARTPTS,scale=w='trunc(1080*(1+{z}*t/{dur})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,fps=30[v{k}]")
        for key,s0,e in ol: ovs.append((key,t+s0,t+dur if e is None else t+e))
        starts[seg]=(k,t,ss,dur); t+=dur
    n=len(tl)
    fc.append(''.join(f'[v{k}]' for k in range(n))+f'concat=n={n}:v=1:a=0[base]')
    m=[]
    for key,s0,e in ovs:
        if m and m[-1][0]==key and abs(m[-1][2]-s0)<0.01: m[-1]=(key,m[-1][1],e)
        else: m.append((key,s0,e))
    endst=starts['f1'][1]
    m.append(('loc',0,endst))
    cur='base'; idx=n
    for j,(key,s0,e) in enumerate(m):
        inputs+=['-loop','1','-t',str(t),'-i',O[key]]
        fc.append(f"[{idx}:v]format=rgba,fade=in:st={s0}:d=0.12:alpha=1[o{j}]")
        fc.append(f"[{cur}][o{j}]overlay=0:0:enable='between(t,{s0},{e})'[x{j}]"); cur=f'x{j}'; idx+=1
    fc.append(f"[{cur}]null[vout]")
    inputs+=['-ss','2.0','-i',music]; mi=idx; idx+=1
    sp=starts['e2'][1]
    fc.append(f"[{mi}:a]atrim=0:{t},asetpts=PTS-STARTPTS,volume='if(between(t,{sp-0.35},{sp}),0.05,if(gte(t,{endst}),0.6,1))':eval=frame,afade=out:st={t-0.3}:d=0.3[mus]")
    mix=['[mus]']
    for seg,(a,b,g) in SFX.items():
        if seg not in starts: continue
        k,t0,ss,dur=starts[seg]
        fc.append(f"[{k}:a]atrim={ss+a}:{ss+b},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume={g},afade=in:d=0.05,afade=out:st={b-a-0.15}:d=0.15,adelay={int(t0*1000)}|{int(t0*1000)}[s{k}]")
        mix.append(f'[s{k}]')
    fc.append(''.join(mix)+f"amix=inputs={len(mix)}:normalize=0,alimiter=limit=0.9[aout]")
    cmd=['ffmpeg','-y','-loglevel','error']+inputs+['-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-t',str(t),
         '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out]
    subprocess.run(cmd,check=True); print(out,t)
def end1(d,i):
    center_text(d,560,'다음 바다는',font('Black',110))
    center_text(d,730,'코타키나발루',font('Black',130),fill='black',box=(255,214,10))
def end2(d,i):
    center_text(d,950,'2027년 2월 말',font('ExtraBold',84))
    center_text(d,1060,'3박 4일 · 3명 모이면 출발',font('ExtraBold',64))
    center_text(d,1210,'관심 신청 → 프로필 링크',font('ExtraBold',70),fill='black',box=(255,255,255))
O['end1']=png('ov/end1.png',end1); O['end2']=png('ov/end2.png',end2)
build(A,'okA.mp4','music.wav'); build(B,'okB.mp4','music.wav')
