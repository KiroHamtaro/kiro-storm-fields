src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
sv=S('unified',700000,dict(base,egg=True),1,5);sv['ng']=1
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
  pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('sparkitSlotP',%s)"%json.dumps(json.dumps(sv)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont')
  def skip(n):
    for i in range(n):
      pg.wait_for_timeout(200)
      for sel in ['#cineSkip','#dNext','#againBtn','#evilNo']:
        if pg.is_visible(sel):pg.click(sel)
  skip(15)
  pg.evaluate("__e(`goLandNow('hollow')`)");skip(15)
  pg.evaluate("__e(`const s=hwS();s.st='grow';s.endSeen=1;F.emberAdult=0;F.nimbus=0;save()`)")
  seen=[]
  for step in range(40):
    skip(6)
    st=pg.evaluate("__e(`(()=>{const s=hwS();return JSON.stringify({st:s.st,w:['w1','w2','w3','w4'].map(k=>s[k]?(s[k].done?'D':'run'):'-'),ad:F.emberAdult,nb:F.nimbus,land,en:enemies.filter(e=>!e.dead).length})})()`)")
    if not seen or seen[-1]!=st: seen.append(st);print(st)
    if '"st":"done"' in st or '"land":"unified"' in st:break
    pg.evaluate("__e(`P.k+=12`)")
  print(errs);b.close()
