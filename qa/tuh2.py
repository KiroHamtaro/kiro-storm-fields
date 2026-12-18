src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
sv=S('unified',700000,base,1,5);sv['ng']=1
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
  pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('sparkitSlotP',%s);localStorage.setItem('kiroInfU','1');localStorage.setItem('kiroArmorU','1');localStorage.setItem('kiroArmor','1')"%json.dumps(json.dumps(sv)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont')
  ev=lambda js:pg.evaluate("__e(`"+js+"`)")
  seen=[]
  def run(cond,secs=20):
    for i in range(int(secs*4)):
      pg.wait_for_timeout(250)
      if pg.is_visible('#dlgOv'):
        t=pg.inner_text('#dlgOv')[:70].replace('\n',' ')
        if not seen or seen[-1]!=t: seen.append(t)
      for sel in ['#cineSkip','#dNext','#againBtn','#evilNo']:
        if pg.is_visible(sel):pg.click(sel)
      if cond and ev(cond):return True
    return False
  run(None,4)
  ev("delete EMBS.triIntro;dlg=null;state='play';fused=true;startTmu();1")
  print('intro',run("false",40), any('Time stops' in x or 'tail over' in x for x in seen))
  ev("if(tmu)endTmu(true);1");ev("startTmu();1")
  print('uh start',run("!!(F.uh)",25),ev("JSON.stringify(F.uh)"))
  ev("goLandNow('void')");print('archive',run("F.uh.st==='trials'",25))
  for L in ['sky','dark','hell']:
    ev("goLandNow('%s')"%L);ok=run("!!(UH.tk)",20);ev("P.k+=45");print(' trial',L,ok,run("!!F.uh.t[{sky:'O',dark:'G',hell:'D'}['%s']]"%L,20))
  print('state',ev("F.uh.st"))
  ev("goLandNow('unified')");print('host spawned',run("!!UH.boss",25),ev("UH.boss?Math.round(UH.boss.hp):0"))
  ev("UH.boss.hp=1;damage(UH.boss,1e30,P,true);1");print('done',run("F.uh.st==='done'",25),ev("JSON.stringify({t:!!titles.undivided})"))
  ev("dlg=null;state='play';fused=true;if(tmu)endTmu(true);startTmu()");run(None,1);print('TB',ev("JSON.stringify({mx:Math.round(TB.maxHp),uL:TB.uL,cd:trinityRespawnCd})"));run(None,9);print('after',ev("TB?TB.uL.toFixed(1):'none'"))
  print(errs);print([x for x in seen if 'Kyu' in x or 'Trinity' in x][:6]);b.close()
