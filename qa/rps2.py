src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
import base64,sys
sv=S('unified',700000,dict(base,egg=True,emberAdult=True),1,5)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
  pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('sparkitSlotP',%s);localStorage.setItem('kiroArmorU','1');localStorage.setItem('kiroInfU','1');localStorage.setItem('kiroArmor','1')"%json.dumps(json.dumps(sv)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont');pg.wait_for_timeout(2500)
  for n,js in [('norm',''),('fused','fused=true;'),('asc',"ascMode='on';")]:
    u=pg.evaluate("__e(`dlg=null;state='play';"+js+"pause(true);drawShowcase();$('pShow').toDataURL()`)")
    open('/tmp/ps_%s.png'%n,'wb').write(base64.b64decode(u.split(',')[1]));pg.evaluate("__e(`pause(false);fused=false;ascMode='off'`)")
  b.close()
