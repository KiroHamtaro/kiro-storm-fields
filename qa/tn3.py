import json,sys
src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
from playwright.sync_api import sync_playwright
kf=sys.argv[1] if len(sys.argv)>1 else 'on'
s=S('unified',700000,dict(base,egg=1,emberRide=1,emberCloak=1,emberAdult=1,nimbus=1,emberCrown=1,n2=dict(st='done')),1,5);s['ng']=1
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':760},device_scale_factor=2);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
  pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('kiroKF','%s');localStorage.setItem('kiroArmorU','1');localStorage.setItem('kiroInfU','1');localStorage.setItem('kiroEmberS',JSON.stringify({egg:1,emberRide:1,emberCloak:1,emberAdult:1,nimbus:1,emberCrown:1,kFinal:1}));localStorage.setItem('sparkitSlotP',%s)"%(kf,json.dumps(json.dumps(s))));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont');pg.wait_for_timeout(1000)
  E=lambda c:pg.evaluate("__e(`"+c+"`)")
  E("window.__adv=()=>{let n=0;while(dlg&&n<300){nextDlg();n++}if(cine)endCine();document.querySelectorAll('#dlgOv').forEach(o=>o.hidden=true);document.body.classList.remove('indlg');if(state!=='play'&&state!=='cine'&&state!=='pause')state='play';return n};1")
  for k in range(10):
    pg.wait_for_timeout(250);E("__adv();1")
  E("(()=>{F.n3={a:4,st:'wait',k0:P.k-500};return 1})()")
  out=E("""(()=>{const log=[];let last='',T=0;for(let i=0;i<30*400;i++){
     update(1/30);T+=1/30;__adv();const s=F.n3;if(!s)continue;const key=s.a+':'+s.st+':'+(s.i||0)+':'+land;if(key!==last){log.push(key+'@'+T.toFixed(0));last=key}
     if(s.st==='site'&&s.sp&&s.sp.l===land){P.x=s.sp.x;P.y=s.sp.y}
     if(s.st==='boss'&&N3.boss&&!N3.boss.dead&&T%3<1/30){N3.boss.hp=Math.min(N3.boss.hp,N3.boss.max*.0001)}
     if(s.st==='choosing'){const b=document.querySelector('#n3Choice button[data-c=live]');if(b)b.click()}
     const cr=document.getElementById('n3Credits');if(cr)cr.click();
     if(s.st==='done')break}
   return log.join(' | ')+' || title='+titles.unwritten+' choice='+F.n3.choice+' nimFirst='+EMBS.nimFirst})()""")
  print(out);print(errs[:5]);b.close()
