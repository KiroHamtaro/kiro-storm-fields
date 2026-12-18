src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
import base64
sv=S('unified',700000,base,1,5)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
  pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('sparkitSlotP',%s);localStorage.setItem('kiroInfU','1')"%json.dumps(json.dumps(sv)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont');pg.wait_for_timeout(1500)
  pg.evaluate("__e(`dlg=null;ccLock=()=>'';EMBS.kFinal=1;EMBS.emberCrown=1;F.egg=1`)")
  for id,f in [('O','transformed'),('G','transformed'),('D','transformed'),('E','crown'),('F','summoned'),('T','summoned'),('F','heart'),('K','sprout')]:
    pg.evaluate("__e(`openCC();ccId='%s';ccForm='%s';if('%s'==='K')skin='true';buildCC()`)"%(id,f,id));pg.wait_for_timeout(500)
    pg.locator('#ccPrev').screenshot(path='/tmp/g_%s_%s.png'%(id,f))
  u=pg.evaluate("""__e(`(()=>{const c=document.createElement('canvas');c.width=400;c.height=400;const m=ctx;ctx=c.getContext('2d');ctx.fillStyle='#3a2020';ctx.fillRect(0,0,400,400);ctx.translate(200,230);ctx.scale(1.3,1.3);try{drawHadesSprite(time)}finally{ctx=m}return c.toDataURL()})()`)""")
  open('/tmp/g_hades.png','wb').write(base64.b64decode(u.split(',')[1]))
  print(errs);b.close()
