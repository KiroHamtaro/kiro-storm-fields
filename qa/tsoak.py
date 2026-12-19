import json,random,time as T
src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
from playwright.sync_api import sync_playwright
random.seed(7)
for land in ['unified','hollow']:
  s=S(land,700000,dict(base,egg=1,emberRide=1,emberCloak=1,emberAdult=1,nimbus=1,emberAct=1,hw=dict(b=31,tr=0,st='wyrm')),1,5);s['ng']=1
  with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':760});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:220]));pg.on('console',lambda m:(m.type=='error' and not ('ERR_TUNNEL_CONNECTION_FAILED' in m.text and 'fonts.g' in (m.location or {}).get('url',''))) and errs.append('c:'+m.text[:220]))
    pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('kiroArmorU','1');localStorage.setItem('kiroInfU','1');localStorage.setItem('kiroEmberS',JSON.stringify({egg:1,emberRide:1,emberCloak:1,emberAdult:1,nimbus:1}));localStorage.setItem('sparkitSlotP',%s)"%json.dumps(json.dumps(s)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont');pg.wait_for_timeout(1000)
    acts=["partyShow='ember'","partyShow='heroes'","partyShow='both'","emberUlt(true)","if(!tmu)startTmu()","if(tmu&&typeof endTmu==='function')endTmu(true)","pause(true)","pause(false)","P.hp=1e-6;hurtP(pMax()*3,enemies.find(e=>!e.dead)||{x:P.x,y:P.y,id:1})","emberHurt(emberMax()*3)","for(let i=0;i<20;i++){const a=i/20*6.28;spawnAt(P.x+Math.cos(a)*300,P.y+Math.sin(a)*300,LANDS[land].e[i%LANDS[land].e.length],1)}","cloudNine=!cloudNine","openCC();closeCC()"]
    t0=T.time();n=0
    while T.time()-t0<60:
      a=random.choice(acts)
      try:pg.evaluate("__e(`(()=>{try{"+a+"}catch(e){console.error('ACT '+e)}if(dlg){while(dlg)nextDlg()}if(state==='over'){state='play';P.hp=pMax()}return 1})()`)")
      except Exception as ex:errs.append('EVAL '+str(ex)[:150])
      for sel in ['#dNext','#cineSkip','#againBtn','#ngpStay']:
        try:
          if pg.is_visible(sel):pg.click(sel,timeout=500)
        except:pass
      k=random.choice(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight']);pg.keyboard.down(k);pg.wait_for_timeout(250);pg.keyboard.up(k);n+=1
    st=pg.evaluate("__e(`JSON.stringify({state,land,en:enemies.length,crk:crk.length,emFx:emFx.length,parts:parts.length,hw:F.hw&&F.hw.st,wtd:WTD})`)")
    print(land,'actions',n,st);print(' errors:',sorted(set(errs))[:12]);b.close()
