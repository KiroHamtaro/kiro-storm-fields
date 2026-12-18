import json
src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
from playwright.sync_api import sync_playwright
s=S('unified',700000,dict(base,egg=1,emberRide=1,emberCloak=1,emberAdult=1,nimbus=1),1,5);s['ng']=1
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':760},device_scale_factor=2);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:300]))
  pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('kiroArmorU','1');localStorage.setItem('kiroInfU','1');localStorage.setItem('kiroEmberS',JSON.stringify({egg:1,emberRide:1,emberCloak:1,emberAdult:1,nimbus:1}));localStorage.setItem('sparkitSlotP',%s)"%json.dumps(json.dumps(s)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont');pg.wait_for_timeout(1200)
  E=lambda c:pg.evaluate("__e(`"+c+"`)")
  E("window.__adv=()=>{let n=0;while(dlg&&n<200){nextDlg();n++}if(cine)endCine();document.querySelectorAll('#dlgOv').forEach(o=>o.hidden=true);document.body.classList.remove('indlg');if(state!=='play'&&state!=='cine')state='play';return n};window.__run=(n)=>{for(let k=0;k<n;k++){update(1/30);__adv()}};1")
  def st(tag):print(tag,E("JSON.stringify({land,n2:F.n2,obj:(objTarget()||[])[1],crown:!!F.emberCrown,dlg:!!dlg,state,boss:N2.boss&&N2.boss.boss,emb:EMB&&[Math.round(EMB.x),Math.round(EMB.y)]})"))
  def shot(n):E("(()=>{prev=0;draw();return 1})()");pg.screenshot(path='/tmp/'+n+'.png')
  E("__adv();__run(5);1");st('start')
  E("F.n2.k0=P.k-600;enemies.forEach(e=>{if(e.boss)e.dead=true});__run(5);1");st('hades')
  E("__run(150);1");st('hollow')
  for i in range(3):
    E(f"(()=>{{const p=n2Pos({i});P.x=p.x;P.y=p.y+60;if({i}==0){{update(1/30)}};__run(3);return 1}})()")
    if i==0: pass
  st('shards');E("(()=>{const p=n2Pos(2);P.x=p.x;P.y=p.y+200;for(let k=0;k<10;k++)update(1/30);return 1})()")
  E("__run(5);1");st('crown');E("(()=>{const b=N2.boss;P.x=b.x;P.y=b.y+330;for(let k=0;k<20;k++)update(1/30);return 1})()");shot('n2_crown')
  E("(()=>{const b=N2.boss;damage(b,b.hp*10+1e30,P);__run(10);return 1})()");st('taken')
  E("(()=>{const A=n2Alt();P.x=A.x;P.y=A.y+40;for(let k=0;k<60;k++)update(1/30);return 1})()");st('rescue');shot('n2_rescue')
  E("F.n2.t=.05;__run(5);1");pg.wait_for_timeout(1500)
  for k in range(8):
    pg.wait_for_timeout(600);E("__run(5);1")
  pg.wait_for_timeout(2500);E("__run(40);1")
  print(E("""(()=>{const log=[];const src={};const D0=damage;damage=function(e,a,s,q){if(e.boss==='purged'&&kFinalOn()){const st=new Error().stack.split(String.fromCharCode(10)).slice(2,7).map(l=>l.trim().split(' ')[1]).join('<');src[st]=(src[st]||0)+a/e.max}return D0.apply(this,arguments)};let last='',T=0,clo=0,unb=0,pul=0;const P0=kfPulse;kfPulse=function(){pul++;return P0()};for(let k=0;k<30*240;k++){update(1/30);T+=1/30;__adv();const st=F.n2.st;if(KF.clones.length&&!clo){clo=1;log.push('clones@'+T.toFixed(1))}if(!KF.clones.length)clo=0;if(KF.inv>4.95&&kFinalOn())unb++;if(st!==last){log.push(st+'@'+T.toFixed(1)+' bhp='+(N2.boss?(N2.boss.hp/N2.boss.max).toFixed(2):'-'));last=st}if(st==='final'&&Math.abs(T%10)<1/30)log.push('t'+T.toFixed(0)+' bhp='+(N2.boss?(N2.boss.hp/N2.boss.max).toFixed(3):'-')+' R='+(N2.boss?N2.boss.R|0:0)+' P='+(P.hp/pMax()).toFixed(2));if(st==='done')break}log.push('crownHf='+EMT.hf.toFixed(0)+' asc='+ascU());log.push('pulses='+pul+' unbroken~'+unb);for(const k in src)log.push(k+':'+src[k].toFixed(3));return log.join(' | ')})()"""))
  print(errs);b.close()
