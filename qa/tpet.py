src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
cases=[('first-run, pet unlocked before',S('unified',700000,base,1,5),0),('NG+',S('unified',700000,base,1,5),1)]
with sync_playwright() as p:
  b=p.chromium.launch()
  for name,sv,ngv in cases:
    sv=dict(sv,ng=ngv)
    pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]))
    pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('sparkitSlotP',%s);localStorage.setItem('kiroPet','1');localStorage.setItem('kiroSeed','1');localStorage.setItem('kiroArmorU','1');localStorage.setItem('kiroInfU','1')"%json.dumps(json.dumps(sv)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont')
    for i in range(30):
      pg.wait_for_timeout(250)
      for sel in ['#cineSkip','#dNext','#againBtn','#ngpStay','#evilNo']:
        if pg.is_visible(sel):pg.click(sel)
    print(name, pg.evaluate("__e(`JSON.stringify({ng,petHave:petHave(),cloudNine,lock:ccLock('C','summoned'),fused,seed:seedOn()})`)"))
    pg.evaluate("__e(`dlg=null;state='play';fused=true;ascMode='on';cloudNine=true`)");pg.wait_for_timeout(1500)
    print("  after:",pg.evaluate("__e(`JSON.stringify({kcl:!!kcl,cloudNine,seed:seedOn(),state,dlg:!!dlg,trans:!!trans})`)"),errs)
  b.close()
