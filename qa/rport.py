src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
import base64
sv=S('unified',700000,base,1,5);sv['ng']=1
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
  pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('sparkitSlotP',%s);localStorage.setItem('kiroInfU','1')"%json.dumps(json.dumps(sv)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont');pg.wait_for_timeout(1500)
  r=pg.evaluate("""__e(`(()=>{F.emberAdult=1;F.egg=1;const out={},m=ctx;const c=document.createElement('canvas');c.width=1400;c.height=560;const X=c.getContext('2d');X.fillStyle='#202530';X.fillRect(0,0,1400,560);
   const cases=[['kiro','off'],['azm','off'],['sol','off'],['vym','off'],['ember','off'],['trinity','off'],['sol','on'],['azm','on'],['vym','on'],['emberC','x'],['kiroF','x'],['kiro','off']];
   const am=ascMode,ng0=ng,as0=ascSet;ng=2;ascSet=true;cases.forEach(([k,mode],i)=>{ctx=X;ascMode=mode==='on'?'on':'off';let force=null;if(k==='emberC'){emFormForce='crown'}try{ctx.save();const x=130+(i%6)*230,y=(i<6?0:280),h=240;ctx.beginPath();ctx.rect(x-110,y,220,h);ctx.clip();window.__port=true;try{drawActor(k,x,y+h*.66,h)}finally{window.__port=false};ctx.restore()}catch(e){out[k+mode]='ERR '+e.message}finally{emFormForce=null;ctx=m}});ascMode=am;ng=ng0;ascSet=as0;out.img=c.toDataURL();return JSON.stringify(out)})()`)""")
  d=json.loads(r);open('/tmp/port.png','wb').write(base64.b64decode(d.pop('img').split(',')[1]));print(d,errs);b.close()
