src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
sv=S('unified',700000,dict(base,ngU=True,ub=2000,ukP=True),1,5)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
  pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('sparkitSlotP',%s);localStorage.setItem('kiroInfU','1');localStorage.setItem('kiroArmorU','1')"%json.dumps(json.dumps(sv)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont');pg.wait_for_timeout(1500)
  def skip(n=20):
    for i in range(n):
      pg.wait_for_timeout(200)
      for sel in ['#cineSkip','#dNext','#againBtn','#evilNo']:
        if pg.is_visible(sel):pg.click(sel)
  skip(10)
  pg.evaluate("__e(`dlg=null;state='play';startNGP()`)");skip(25)
  print('after start',pg.evaluate("__e(`JSON.stringify({ng,orbs:F.ngOrbs,on:[O.on,G.on,D.on],op:F.ngOP&&F.ngOP.length})`)"))
  for k in range(3):
    pg.evaluate("__e(`const o=F.ngOP.find(q=>!q.got);if(o){P.x=o.x;P.y=o.y}`)");pg.wait_for_timeout(400);skip(15)
    print(' orb',k,pg.evaluate("__e(`JSON.stringify({orbs:F.ngOrbs,on:[O.on,G.on,D.on],dlg:!!dlg})`)"))
  pg.wait_for_timeout(1500);print('final',pg.evaluate("__e(`JSON.stringify({orbs:F.ngOrbs,on:[O.on,G.on,D.on],fo:[F.o,F.g,F.it]})`)"),errs);b.close()
