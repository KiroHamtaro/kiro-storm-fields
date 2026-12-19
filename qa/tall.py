import json,time,random,sys
from playwright.sync_api import sync_playwright
G=lambda r:{"slot":1,"r":r,"def":30,"hp":100,"spd":.35}
base=dict(st=0,key=True,o=True,angel=True,book=True,g=True,slime=True,water=True,wd=True,demon=True,it=True,hb=5,vb=5,god=True,ngT=True,p666=True,tri=6,father=True,shadow=True)
seen={k:1 for k in ['meadow','sky','dark','blossom','hell','void','origin','unified','kmeadow','ksky','kdark','kblossom','khell','kvoid','korigin','father']}
def S(land,k,F,O=1,gear=3):return dict(v=4,ng=0,k=k,gear=[G(gear)]*4,land=land,F=dict(F,seen=seen),O=dict(k=k//2,s=True) if O else {},G=dict(k=k//2,s=True) if O else {},D=dict(k=k//2,s=True) if O else {})
early=dict(st=0,seen=seen)
sc=[('fresh',None,''),
 ('meadow',S('meadow',100,early,0,1),''),
 ('sky-cage',S('sky',300,dict(early,key=True),0),''),
 ('dark',S('dark',500,dict(early,key=True,o=True,angel=True,book=True)),''),
 ('blossom',S('blossom',800,dict(base,water=False,wd=False,demon=False,god=False,father=False,shadow=False,tri=0)),''),
 ('hell',S('hell',1200,dict(base,wd=False,demon=False,god=False,father=False,shadow=False,tri=0)),''),
 ('void',S('void',3000,dict(base,god=False,father=False,shadow=False,tri=0,vb=0,hb=0)),''),
 ('trial',S('origin',20000,dict(base,father=False,shadow=False,tri=3)),''),
 ('father',S('origin',90000,dict(base,father=False,shadow=False)),"localStorage.setItem('kiroArmorU','1');"),
 ('shadow',S('unified',700000,dict(base,shadow=False,shRef=True),1,5),"localStorage.setItem('kiroArmorU','1');localStorage.setItem('kiroInfU','1');"),
 ('unified-tmu',S('unified',700000,base,1,5),"localStorage.setItem('kiroArmorU','1');localStorage.setItem('kiroInfU','1');"),
]
only=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,sv,extra in sc:
        if only and name not in only:continue
        pg=b.new_page(viewport={'width':390,'height':844},has_touch=True);pg.set_default_timeout(8000)
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]));pg.on('console',lambda m:(m.type=='error' and not ('ERR_TUNNEL_CONNECTION_FAILED' in m.text and 'fonts.g' in (m.location or {}).get('url',''))) and errs.append('c:'+m.text[:400]))
        pg.goto('file:///home/claude/storm-fields.html');pg.evaluate("localStorage.clear();"+("localStorage.setItem('sparkitSlotP',%s);"%json.dumps(json.dumps(sv)) if sv else "")+extra);pg.reload();pg.wait_for_timeout(400)
        pg.evaluate("window.__gaps=[];let l=performance.now();(function f(n){__gaps.push(n-l);l=n;requestAnimationFrame(f)})(l)")
        if sv:pg.click('#mCont')
        else:
            pg.click('#mNew')
        t0=time.time();i=0;dlg=0;kills0=None
        jz=pg.locator('#joyZone').bounding_box() if pg.is_visible('#joyZone') else None
        while time.time()-t0<28:
            pg.wait_for_timeout(250);i+=1
            for sel in ['#cineSkip','#dNext','#againBtn','#ngpStay','#evilNo']:
                if pg.is_visible(sel):
                    pg.click(sel);dlg+=1
            if i%6==0:
                k=random.choice(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight']);pg.keyboard.down(k);pg.wait_for_timeout(700);pg.keyboard.up(k)
            if name=='unified-tmu' and i==8:pg.dispatch_event('#fuse','pointerdown')
            if name=='unified-tmu' and i==10:pg.dispatch_event('#rel','pointerdown')
            if i==3:
                try:kills0=pg.inner_text('#kcs')
                except:pass
        g=pg.evaluate("__gaps.slice(5)");g.sort()
        try:obj=pg.inner_text('#obj')[:60];kc=pg.inner_text('#kcs')
        except:obj=kc='?'
        pg.screenshot(path=f'/tmp/all_{name}.png')
        print(f"{name:12} frames {len(g)} p95 {round(g[int(len(g)*.95)])} max {round(g[-1])} dlg {dlg} kills {kills0}->{kc} | {obj} | {errs[:3]}")
        pg.close()
    b.close()
