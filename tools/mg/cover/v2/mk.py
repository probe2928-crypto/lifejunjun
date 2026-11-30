import json,sys,os
from playwright.sync_api import sync_playwright
F='/home/claude/r3/fonts'
C=json.load(open('covers.json'))
tpl=open('tpl.html').read()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for c in C:
        if len(sys.argv)>1 and c['id'] not in sys.argv[1:]: continue
        h=tpl.replace('%BG%','file://'+os.path.abspath(c['bg'])).replace('%L1%',c['l1']).replace('%L2%',c['l2']).replace('%L3%',c.get('l3','')).replace('%PILL%',c.get('pill','')).replace('%TOP%',str(c.get('top',1000))).replace('%S1%',str(c.get('s1',128))).replace('%S2%',str(c.get('s2',128))).replace('%PT%',str(c.get('pt',390))).replace('%HIDE%',''.join(f'<div class=hide style="top:{y}px;height:{h}px"></div>' for y,h in c.get('hide',[]))).replace('%PD%','block' if c.get('pill') else 'none')
        open('t.html','w').write(h); pg.goto('file://'+os.path.abspath('t.html')); pg.wait_for_timeout(300)
        pg.screenshot(path=f"out/{c['id']}.jpg",type='jpeg',quality=94); print('ok',c['id'])
    b.close()
