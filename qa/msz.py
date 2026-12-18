src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
import base64
sv=S('unified',700000,base,1,5);sv['ng']=1
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});pg.on('console',lambda m:'CE' in m.text and print(m.text[:600]))
  pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('sparkitSlotP',%s)"%json.dumps(json.dumps(sv)));pg.reload();pg.wait_for_timeout(400);pg.click('#mCont');pg.wait_for_timeout(2000)
  r=pg.evaluate("""__e(`(()=>{const out={},m=ctx,c=document.createElement('canvas');c.width=900;c.height=900;const X=c.getContext('2d');
   const meas=(name,fn)=>{X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,900,900);ctx=X;try{ctx.save();fn();ctx.restore()}catch(e){out[name]='ERR '+e.message;ctx=m;return}ctx=m;const d=X.getImageData(0,0,900,900).data;let t=900,bm=0,l=900,rr=0;for(let y=0;y<900;y++)for(let x=0;x<900;x++){if(d[(y*900+x)*4+3]>200){if(y<t)t=y;if(y>bm)bm=y;if(x<l)l=x;if(x>rr)rr=x}}out[name]=[bm-t,rr-l,t,bm];(window.__imgs=window.__imgs||{})[name]=c.toDataURL()};
   for(const k of['O','G','D']){const bb={O,G,D}[k];meas(k,()=>{const o=Object.assign({},bb,{x:450,y:650,ascended:true,hf:1,hs:null,ha:0,sing:0,hz:0,face:1,atk:0});drawHeroBody(k,o)})}
   meas('EmberAdult',()=>{ctx.translate(450,650);const AS=emAdultSc(),z=lkSize('E');ctx.translate(0,40);ctx.scale(AS*z,AS*z);drawEmberAdult({})});
   meas('EmberCrown',()=>{ctx.translate(450,650);const AS=emAdultSc(),z=lkSize('E');ctx.translate(0,40);ctx.scale(AS*z,AS*z);emFormForce='crown';emWorldDraw=true;try{drawEmberAdult({atk:0})}catch(e){console.log('CE',e.stack);throw e}finally{emFormForce=null;emWorldDraw=false}});
   meas('KiroFinal',()=>{ctx.translate(450,650);const k=1.31*hH('O',O)/140;ctx.scale(k,k);ctx.translate(0,16);drawKiroFinal({})});
   out.hH=[hH('O',O),hH('G',G),hH('D',D)];out.AS=emAdultSc();return JSON.stringify(out)})()`)""")
  print(r)
  for n in ['O','G','D','EmberAdult','EmberCrown','KiroFinal']:
    u=pg.evaluate("__imgs['%s']"%n)
    if u:open('/tmp/m_'+n+'.png','wb').write(base64.b64decode(u.split(',')[1]))
  b.close()
