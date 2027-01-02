"""Run with python tests/gameplay.py after pip install playwright and playwright install chromium."""
import shutil
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

html = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "index.html").read_text()
# Expose block-scoped game state only in the intercepted test document.
head, tail = html.split("}\n</script>", 1)
html = head + "window.scenario = code => eval(code);}\n</script>" + tail
setup = """
try{localStorage.setItem('kiroBolV','1');localStorage.setItem('kiroTmuKeep','1');localStorage.setItem('kiroHotbV','1');localStorage.setItem('kiroHotb','3')}catch(e){}
slot='P'; fresh(); setupLand('meadow'); state='play'; dlg=null; trans=null;
infU=armorSet=allyAtk=true; infOff=false;
F.o=F.g=F.it=O.on=G.on=D.on=HERO.O=HERO.G=HERO.D=true;
cam.x=P.x; cam.y=P.y;
const party=[O,G,D], nearEq=(a,b)=>Math.abs(a-b)<1e-6;
const e={x:P.x+60,y:P.y,id:123,hp:1e9,max:1e9,k:1,r:20,R:20,dots:[]};
enemies=[e];
"""
cases = {
    "fresh slot saves immediately from menu": """
state='start';localStorage.removeItem(key('F'));startNew('F');
const s=loadSave('F');return !!s&&s.v===4&&s.k===0&&s.land==='meadow'
""",
    "legacy flags migrate before first game tick": """
const s=saveObj();s.F={...s.F,p666:true};
for(const k of ['K','O','G','D']){delete s.F['p'+k];delete s.F['q'+k]}
applySave(s);return ['K','O','G','D'].every(k=>F['p'+k]&&F['q'+k])
""",
    "backup includes and restores hero and Nyxara progression": """
localStorage.setItem('kiroHero',JSON.stringify({O:1,G:1,D:1}));
localStorage.setItem('kiroEmberS',JSON.stringify({egg:1,nimbus:1,emberAdult:1}));
const bk=backupObj();if(!bk.kiroHero||!bk.kiroEmberS)return false;
HERO={};EMBS={};applyBackup(bk);
return heroU('O')&&!!EMBS.emberAdult&&!!EMBS.nimbus
""",
    "mobile Nyxara and Dravoryn animation bounds": """
const cv=document.createElement('canvas');document.body.appendChild(cv);
cv.style.cssText='width:300px;height:300px';ccOpen=true;
for(const [id,form] of [['E','adult'],['E','crown'],['D','fruited'],['D','true-fruited']]){
 ccId=id;ccForm=form;emFormForce=id==='E'?form:null;
 for(const [i,t] of [.06,.48,1.2,2.45,3.4,4.16].entries()){
  time=t;fxLow=i>=3;
  onCanvas(cv,()=>{
   ctx.translate(150,id==='D'?180:225);ctx.scale(i%2?-1:1,1);
   const before=ctx.getTransform().toString();
   if(id==='E')drawEmberAdult({atk:i%2});
   else drawVymorgath(1,{sh:true,lv3:true,rank:growthRank[form],fr:form==='true-fruited',atk:i%2});
   if(ctx.getTransform().toString()!==before)throw Error(form+' transform');
  });
  const w=cv.width,h=cv.height,p=cv.getContext('2d').getImageData(0,0,w,h).data;
  let solid=0;
  for(let j=0;j<w*h;j++)if(p[j*4+3]>200){
   if(j<w||j>=w*(h-1)||j%w===0||j%w===w-1)throw Error(form+' edge '+t);
   solid++;
  }
  if(solid<400)throw Error(form+' empty');
 }
}
return true
""",
    "mobile Kiro growth, transformation and fusion portraits": """
localStorage.setItem('kiroSeed','1');P.k=2000;F.father=F.shadow=F.seneschalReached=true;
document.body.appendChild(dpc);dpc.style.cssText='display:block;width:244px;height:225px';
const tail=kTail,sizes=[];
kTail=(...args)=>{const m=ctx.getTransform();sizes.push(args[0]*Math.hypot(m.a,m.b));tail(...args)};
for(const form of ['true-fruited','transformed','fusion-all']){
 O.hf=form==='transformed'?10:0;fused=form==='fusion-all';
 if(!fused&&ccLookForm('K')!==form)throw Error('expected '+form+' got '+ccLookForm('K')+' seed '+seedOn()+' unlocked '+JSON.stringify(HERO));
 dlg={lines:[['Kiro','']],i:0};lastSpk='Kiro';spkT=-1e5;drawPortrait();
 const w=dpc.width,h=dpc.height,p=dpc.getContext('2d').getImageData(0,0,w,h).data;
 for(let i=0;i<w*h;i++)if(i<w||i>=w*(h-1)||i%w===0||i%w===w-1){
  if(p[4*i+3]>200)throw Error(form+' portrait clipped');
 }
}
return sizes.length===3&&Math.abs(sizes[0]/sizes[1]-1)<.025&&sizes[2]>sizes[1]
""",
    "Ethereal Queen walks at 150 percent of buddy speed": """
quickTmu();allyAtk=false;
for(const gather of [0,4]){
 gathT=gather;
 const x=P.x+2*CM(),y=P.y;
 for(const b of [O,TB]){b.x=x;b.y=y;walkTo(b,x+20*CM(),y,.05,5)}
 if(!nearEq(TB.x-x,1.5*(O.x-x)))throw Error('walk ratio');
 TB.x=x;TB.y=y;e.x=x+7*CM();e.y=y;
 updTB(.05);
 if(!nearEq(Math.hypot(TB.x-x,TB.y-y),walkStep(.05)*1.5))throw Error('hunt or Gather');
}
return true
""",
    "Kiro form sizes, spirit arms and late growth prisms": """
const cv=$('ccPrev');document.body.appendChild(cv);
cv.style.cssText='display:block;width:320px;height:240px';
ccOpen=true;
const arm=bigArm,tail=kTail,stone=seedStone,events=[];
bigArm=(...a)=>{events.push('arm');arm(...a)};
const sizes=[];
kTail=(...a)=>{events.push('tail');sizes.push(Math.hypot(ctx.getTransform().a,ctx.getTransform().b)*a[0]);tail(...a)};
for(const [id,form] of [['K','true-fruited'],['K','transformed'],['F','summoned']]){
 ccId=id;ccForm=form;events.length=0;drawCC();
 if(events.join()!==(form==='true-fruited'?'tail':form==='transformed'?'tail,arm,arm,arm,arm':'tail,arm,arm,arm,arm,arm,arm'))throw Error(form+events);
}
if(!nearEq(sizes[0],sizes[1])||sizes[2]<=sizes[1])throw Error('body sizes '+sizes);
const gems=[];
seedStone=(...a)=>{if(a[3]!==a[4])gems.push(a);stone(...a)};
for(const id of ['K','O','G','D']){
 ccId=id;
 for(const [form] of CCFORMS.slice(0,5)){
  ccForm=form;gems.length=0;drawCC();
  const expected=form==='true-fruited'?{K:3,O:4,G:1,D:0}[id]:0;
  if(gems.length!==expected)throw Error(id+form+' gems '+gems.length);
 }
}
ccId='E';ccForm='baby';gems.length=0;drawCC();
if(gems.length)throw Error('baby prism');
ccForm='adult';
for(const t of [0,.8,1.6,2.4,3.2,4]){
 time=t;drawCC();onCanvas(cv,()=>drawEmberAdult({atk:1}));
}
return true
""",
    "all Kiro outfits through True Fruited and both Fusion previews": """
const cv=$('ccPrev');document.body.appendChild(cv);
cv.style.cssText='display:block;width:320px;height:240px';
ccOpen=true;ccId='K';
const original=seedHarness,seen=[];
seedHarness=(r,n,S)=>{seen.push([skin,n]);original(r,n,S)};
for(const outfit of Object.keys(SKINS)){
 skin=outfit;
 for(let n=0;n<5;n++){
  ccForm=CCFORMS[n][0];drawCC();
  if(skin!==outfit||seen.at(-1)?.join()!==[outfit,n].join())throw Error(outfit+' '+ccForm);
 }
}
ccId='F';for(ccForm of ['summoned','heart'])drawCC();
if(seen.length!==Object.keys(SKINS).length*5||fused)throw Error('preview state');
return true
""",
    "hit and healing effects leave combat values unchanged": """
fxLow=false;time=3;
damage(e,100,P);if(!hitLights.has(P))throw Error('missing strike');
P.hp=pMax()/2;healP(.1);if(castLights.get(P)!==time)throw Error('heal');
const hp=P.hp,enemy=e.hp;
for(let i=0;i<16;i++){seedLight(P,'#ffee88',6);time+=.06}
return P.hp===hp&&e.hp===enemy
""",
    "transformed dialogue stays inside mobile frame": """
document.body.appendChild(dpc);dpc.style.cssText='display:block;width:244px;height:225px';
for(const kind of ['sol','vym','azm']){
 onCanvas(dpc,(w,h)=>ascActor(kind,w/2,h*.63,Math.min(h,w)*.43));
 const w=dpc.width,h=dpc.height,a=dpc.getContext('2d').getImageData(0,0,w,h).data;
 let solid=0;
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  if(a[4*(y*w+x)+3]<200)continue;
  if(!x||!y||x===w-1||y===h-1)throw Error(kind+' clipped');
  solid++;
 }
 if(solid<300)throw Error(kind+' missing');
}
return true
""",
    "mobile story cast combat rendering": """
enemies=[];const before=ctx.getTransform();
for(const id of [...Object.keys(court).filter(k=>k!=='envy'),'father','shadow','host','elders']){
  const b=spawnBoss(id,P.x+10,P.y+10);
  const hp=b.hp,r=er(b);
  for(const face of [-1,1]){
    b.face=face;time+=.5;
    drawEnemy(b);
    if(ctx.getTransform().toString()!==before.toString())throw Error(id+' transform');
  }
  if(hp!==b.hp||er(b)!==r)throw Error(id+' combat state');
}
for(const mode of ['walk','spin','stomp'])drawSin({x:100,y:100,face:1,t:20,mt:.5,mode});
return court.solvane.scale<court.angel.scale&&court.solvane.scale<court.pride.scale;
""",
    "Ethereal Queen Judgment pulse and Nimbus sheen": """
hud(.01);
if(LKNAME.T!=='Ethereal Queen'||portraitKind('Ethereal Queen')!=='trinity'||
   !$('tmuT').textContent.includes('Trinity'))return false;
const cv=document.createElement('canvas');cv.width=240;cv.height=240;
const prior=ctx;ctx=cv.getContext('2d');ctx.translate(120,150);ctx.scale(2,2);
function render(fn){
  ctx.clearRect(-60,-75,120,120);fn();return cv.toDataURL();
}
const left=render(()=>nimbusRainbow(1.9)),right=render(()=>nimbusRainbow(5.1));
if(left===right)return false;
TB={};const normal=render(()=>queenHalo(TB));
trinityJ.push({t:0});const lit=render(()=>queenHalo(TB));
trinityJ[0].t=2;const after=render(()=>queenHalo(TB));
ctx=prior;
return normal!==lit&&normal===after;
""",
    "mobile Act 5 five hunts and 5000 combat defeats": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};Object.assign(F,{n2:{st:'done'},n3:{a:5,st:'site',i:0},hw:{st:'done'},ngOrbs:3,ngHello:1});
const s=F.n3,A=A3[5];
if(new Set(A.sites).size!==5)throw Error('duplicate land');
for(const [i,l] of A.sites.entries()){
  setupLand(l,true,false);dlg=trans=null;state='play';enemies=[];
  n3Tick(.03);drawLandAir();
  if(s.sp||!objective().includes('0/1,000'))throw Error(l+' early marker '+objective());
  for(let j=1;j<=1000;j++){
    spawnAt(P.x+40,P.y,'slime',j===1?P.k+50:1);
    const foe=enemies.pop(),src=[P,O,G,D][j%4];
    damage(foe,1e15,src);damage(foe,1e15,src);
    if(dlg){skipDlg();advDlg()}
    if(s.huntKills!==j)throw Error(l+' at '+j+' got '+s.huntKills);
    if(j===999){
      n3Tick(.03);drawN3World();save();
      if(s.sp||loadSave('P').F.n3.huntKills!==999)throw Error('premature reveal or lost save');
    }
  }
  n3Tick(.03);drawN3World();
  if(!s.sp||objTarget()?.[0]!==s.sp)throw Error(l+' missing spirit');
  P.x=s.sp.x;P.y=s.sp.y;n3Tick(.03);skipDlg();advDlg();
  if(s.i!==i+1||s.sp||s.huntKills!==0)throw Error(l+' collection');
}
return s.st==='go'&&A.boss==='pride';
""",
    "Act 5 legacy marker, wrong land and resumed hunt": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};setupLand('mortal',true,false);
Object.assign(F,{n2:{st:'done'},n3:{a:5,st:'site',i:3,sp:{l:'mortal',x:P.x,y:P.y}},ngOrbs:3,ngHello:1});
const s=F.n3;
if(visibleSite(s,A3[5])||objTarget()?.[0]===s.sp)return false;
countSpiritKill(e);if(s.huntKills)return false;
setupLand('abyss',true,false);s.huntKills=835;save();startCont('P',loadSave('P'));
return F.n3.i===3&&F.n3.huntKills===835&&!visibleSite(F.n3,A3[5])&&objective().includes('835');
""",
    "mobile maximum size previews and canvas state": """
const cv=$('ccPrev');document.body.appendChild(cv);
cv.style.cssText='display:block;width:305px;height:210px';ccOpen=true;
const original=ctx;
for(const id of ccChars()){
  ccId=id;
  for(const [form] of ccFormsFor(id)){
    ccForm=form;ccEditSlot().size=5;time+=.37;drawCC();
    const g=cv.getContext('2d');
    if(ctx!==original||g.globalAlpha!==1||g.filter!=='none'||!g.getTransform().isIdentity)
      throw Error(id+' '+form+' leaked canvas state');
  }
}
return true;
""",
    "mobile map switches preserve Trinity and combat": """
buildPartySeg();const buttons=[...document.querySelectorAll('.partyseg button')];
if(buttons.length!==5)return false;
for(const b of buttons)b.click();
if(Object.values(mapVisible).some(Boolean)||!party.every(b=>b.on))return false;
const shown=[];drawHeroBody=k=>shown.push(k);
for(const b of party)b.hf=10;
drawBuds();if(shown.length)return false;
buttons[1].click();drawBuds();if(shown.join()!=='G')return false;
buttons[1].click();quickTmu();if(!TB||!tmu)return false;
buttons[2].click();drawBuds();
if(shown.length!==1||!party.every(b=>b.on))return false;
endTmu(true);drawBuds();
return shown.join()==='G,D'&&JSON.parse(localStorage.kiroMapVisible).D&&!mapVisible.E&&!mapVisible.C;
""",
    "Mirage Trio stays baby while Ultimate is active": """
F.nimbus=true;EMBS.kFinal=true;kfMode='on';kfTick(.016);
mirageCd=0;mirageTick(.01);
const final=drawKiroFinal,hero=drawHero;let count=0,form='';
drawKiroFinal=o=>{count++;return final(o)};
drawHero=()=>{form=visualKFormOverride;return hero()};
for(const m of mirage.l)mirageSprite(m.kind);
return mirage.l.map(m=>m.kind).join()==='kiro,cloud,ember'&&form==='sprout'&&!count&&kFinalOn();
""",
    "NG+ pending Purge cannot interrupt Seneschal": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};setupLand('void');enemies=[];dlg=null;
Object.assign(F,{vb:VBN,hb:VBN,pO:true,pG:true,pD:true,emberAdult:true,nimbus:true,
 n2:{st:'void'},seneschalReached:true});
for(let i=0;i<4;i++){n2Tick(.1);progress()}
if(dlg||purgeInProgress()||!objective().includes('Seneschal')||bossList().length!==1||bossList()[0].boss!=='god')return false;
F.n2.st='purge';n2Tick(.1);
return !n2Fight()&&!enemies.some(e=>e.boss==='purged');
""",
    "mobile transformed cache margins": """
const edge=(c)=>{
 const {width:w,height:h}=c,p=c.getContext('2d').getImageData(0,0,w,h).data;
 let a=0;
 for(let i=0;i<w*h;i++)if(i<w||i>=w*(h-1)||i%w===0||i%w===w-1)a=Math.max(a,p[i*4+3]);
 return a;
};
for(let i=0;i<6;i++){
 time=i*.71;
 for(const [k,b] of Object.entries({O,G,D})){
  b.hf=10;b.face=i%2?1:-1;b.sing=i%2;b.ha=i%3?.2:0;
  drawHeroBody(k,b);
  const a=edge(HCC[k].c.cv);
  if(a>1)throw Error(k+' clipped '+a+' frame '+i);
 }
}
return true;
""",
    "Solar armor is exclusive to Fused Kiro": """
const armor=solarPanoply;let draws=0;
solarPanoply=function(r){draws++;return armor(r)};
const preview=$('ccPrev');document.body.appendChild(preview);
preview.style.cssText='display:block;width:350px;height:210px';
ccOpen=true;ccId='F';ccForm='summoned';drawCC();
if(!draws)return false;
draws=0;ccForm='heart';drawCC();ccId='K';ccForm='transformed';drawCC();
ccOpen=false;fused=false;drawHero();
if(draws)return false;
fused=true;drawHero();
if(draws!==1)return false;
draws=0;cineActor('kiro',0,0,1,{form:'fusion-all'});
return draws===1&&fused&&!visualKFormOverride;
""",
    "Ultimate stays in Fusion All during customisation": """
const prev=$('ccPrev');document.body.appendChild(prev);
prev.style.cssText='display:block;width:350px;height:210px';
EMBS.kFinal=true;kfMode='on';kfTick(.016);ccOpen=true;
const renderFinal=drawKiroFinal;let count=0;
drawKiroFinal=function(o){count++;return renderFinal(o)};
for(const id of ['K','F','E','O','G','D']){
  ccId=id;
  for(const [form] of ccFormsFor(id)){
    ccForm=form;count=0;drawCC();
    if(ccLookForm(id)!==form||count!==(id==='F'&&(form==='heart'||form==='unbound'||form==='finalub')?1:0))
      throw Error(id+' '+form+' ultimate draws '+count);
  }
}
ccOpen=false;count=0;drawHero();
return count===1&&kfNoHeroes()&&!visualKFormOverride;
""",
    "Ultimate buttons fit": r"""
hideAll();EMBS.kFinal=true;kfMode='on';kfTick(.016);
for(const [active,cooldown] of [[0,0],[5,6],[0,1]]){
 KF.cT=active;KF.ccd=cooldown;KRB.age=6-cooldown;hud(.016);
 for(const [id,label] of [['shock','Balance\nStrike'],['thunder','Omni\nSlash']]){
  const el=$(id+'Txt'),box=$(id).getBoundingClientRect();
  const expected=label+(id!=='thunder'?'':cooldown?'\n'+cooldown+'s':'');
  if(el.innerText!==expected)throw Error(id+' label '+el.innerText);
  const range=document.createRange();range.selectNodeContents(el);
  const lines=[...range.getClientRects()].filter(r=>r.width>0);
  if(lines.length!==expected.split('\n').length)throw Error(id+' wrapping');
  for(const r of lines)for(const x of [r.left,r.right])for(const y of [r.top,r.bottom])
    if(Math.hypot(x-box.x-box.width/2,y-box.y-box.height/2)>box.width/2-3)
      throw Error(id+' text crosses inner circle at '+innerWidth);
 }
}
kfMode='off';kfTick(.016);hud(.016);
return !$('shockTxt').innerText.includes('Balance')&&!$('thunderTxt').innerText.includes('Omni')
""",
    "mobile dialogue portraits fit the canvas": """
EMBS.kFinal=true;kfMode='on';F.egg=F.emberAdult=F.emberCrown=true;EMT.hf=30;
document.body.appendChild(dpc);
for(const [w,h] of [[300,250],[244,225]]){
 dpc.style.cssText='display:block;width:'+w+'px;height:'+h+'px';
 for(const name of ['Kiro, Heart of the Balance','Crowned Nyxara','Trinity',...Object.keys(PBOSS),'Ashgrim','Aurelith','Vaelzareth','Dravoryn']){
  dlg={lines:[[name,'']],i:0};lastSpk=name;spkT=-1e5;drawPortrait();
  const W=dpc.width,H=dpc.height,buf=dpc.getContext('2d').getImageData(0,0,W,H).data;
  let solid=0;
  for(let y=0;y<H;y++)for(let x=0;x<W;x++){
   if(buf[4*(y*W+x)+3]<200)continue;
   if(!x||!y||x===W-1||y===H-1)throw Error(name+' clipped');
   solid++;
  }
  if(solid<300)throw Error(name+' missing');
 }
}
return true
""",
    "mobile pause lineup and final combat effects": """
EMBS.kFinal=true;kfMode='on';F.egg=F.emberAdult=F.emberCrown=true;EMT.hf=30;
document.body.appendChild(psc);psc.style.cssText='display:block;width:350px;height:150px';
const figure=drawFinalFigure,seen=[];
drawFinalFigure=(kind,x,y,k)=>{
 if(x-82*k<0||x+106*k>350||y-155*k<0||y+9*k>=132)throw Error(kind+' outside slot');
 seen.push(kind);figure(kind,x,y,k)
};
drawShowcase();
if(seen.join()!=='kiroF,emberC')throw Error('missing final forms');
enemies=[];spawnEnemy(true);
emberTick(.016);
if(EMB)throw Error('Nyxara should not appear during Ultimate Kiro');
for(const dir of [-1,1])for(let i=0;i<8;i++){
 time+=.13;P.face=dir;P.mv=1;KF.atk=.35-i*.025;draw();
}
kfMode='off';emberTick(.016);EMT.hf=30;
if(!EMB)throw Error('Nyxara did not return after Ultimate Kiro');
for(const dir of [-1,1]){EMB.face=dir;EMB.puff=.2;time+=.4;draw()}
return true
""",
    "mobile Trinity combat and moving Gather": """
hideAll();enemies=[];F.egg=F.emberAdult=F.emberCrown=F.emberRide=true;
EMT.hf=45;quickTmu();const step=.04;
for(let i=0;i<220;i++){
 if(i===50){release();keys.ArrowRight=true}
 if(i===110)keys.ArrowRight=false;
 update(step);
 if(i%25===0){draw();hud(step)}
 if(dlg){skipDlg();advDlg()}
}
if(!TB||!EMB||!(gathT>0))throw Error('party lost');
const distances=[TB,EMB,...party].map(b=>Math.sqrt(d2(P,b))/CM());
if(distances.some(d=>!Number.isFinite(d)||d>3.15))throw Error(JSON.stringify(distances));
return true
""",
    "hatchling follows opposite side within original radius": """
F.egg=true;quickTmu();TB.x=P.x+300;TB.y=P.y;
for(let i=0;i<100;i++)emberTick(.04);
return EMB.x<P.x&&nearEq(Math.sqrt(d2(P,EMB)),Math.hypot(52,60))
""",
    "Trinity split hunting, boss convergence and Gather": """
F.egg=F.emberAdult=F.emberCrown=true;EMT.hf=40;allyAtk=false;
quickTmu();const cm=CM();TB.x=P.x+4*cm;TB.y=P.y;
e.x=P.x+9*cm;enemies.push({...e,id:124,x:P.x-10*cm});
function tick(n){
 for(let i=0;i<n;i++){updTB(.05);leash(TB,.05);emberTick(.05)}
}
tick(100);
if(!(TB.x>P.x+5*cm&&EMB.x<P.x-5*cm))throw Error('not split');
const boss=spawnBoss('god',P.x+7*cm,P.y);boss.x=P.x+7*cm;boss.y=P.y;
tick(200);
if(d2(TB,boss)>(4*cm)**2||d2(EMB,boss)>(4*cm)**2)throw Error('boss ignored');
release();activateTrinityJudgment(TB);tick(50);
if(!(gathT>0&&d2(TB,P)<(3*cm)**2&&d2(EMB,P)<(3*cm)**2))throw Error('recall failed');
release();tick(80);return !gathT&&d2(EMB,boss)<(4*cm)**2
""",
    "normal and transformed movement limits": """
const cm=CM();F.egg=F.emberAdult=true;emberTick(.01);
for(const b of [...party,EMB]){
 b.lim=3;b.lmT=2;
 const plain=leashLim(b,.01);b.hf=10;
 if(b===EMB){F.emberCrown=true;EMT.hf=10}
 const wide=leashLim(b,.01);
 if(!nearEq(plain[0],cm)||!nearEq(wide[0],2.5*cm)||!nearEq(wide[1],1.5*plain[1]))return false;
}
relT=10;return party.every(b=>nearEq(leashLim(b,.01)[1],60*cm))
""",
    "gradual walking without Trinity or Judgment snaps": """
const cm=CM();F.egg=F.emberAdult=F.emberCrown=true;EMT.hf=10;
allyAtk=false;emberTick(.01);quickTmu();TB.x=P.x+12*cm;
const start=[...party,EMB].map(b=>({x:b.x,y:b.y}));
activateTrinityJudgment(TB);updateTrinityJudgment(.016);
updTB(.016);emberTick(.016);
if([...party,EMB].some((b,i)=>d2(b,start[i])>(2.5*cm*.016)**2))return false;
for(const b of party){const from={x:b.x,y:b.y};roam(b,.05);if(d2(from,b)>(2.5*cm*.05)**2)return false}
return true
""",
    "Nimbus stays close while striking at range": """
localStorage.setItem('kiroSeed','1');petU=true;F.hostPet=F.nimbus=true;
O.hf=10;cloudNine=false;const cm=CM();e.x=P.x+7*cm;
updKCloud(.01);kcl.ci=0;kcl.sw=20;kcl.k=.05;
for(let i=0;i<45;i++)updKCloud(.04);
return d2(kcl,P)<=(1.81*cm)**2&&e.hp<e.max
""",
    "mobile offscreen Seneschal recovery": """
ng=1;setupLand('void');enemies=[];
Object.assign(F,{vb:8,hb:8,pO:true,pG:true,pD:true,seneschalReached:true});
const b=spawnBoss('god',P.x,P.y);b.x=P.x+850;b.hp*=.7;const hp=b.hp;
if(onScreen(b))return false;
progress();time+=3.1;progress();
return bossList().length===1&&onScreen(b)&&b.hp===hp
""",
    "NG+ mobile Seneschal fight through victory": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};setupLand('void');hideAll();enemies=[];
Object.assign(F,{vb:8,hb:8,pO:true,pG:true,pD:true,ngOrbs:3,ngHello:1,seneschalReached:true});
F.n2={st:'done'};F.n3={a:5,st:'site',i:1};P.k=2000;save();
startCont('P',loadSave('P'));allyAtk=false;
for(let i=0;i<5;i++){update(.03);draw();hud(.03)}
const boss=bossList().find(b=>b.boss==='god');
if(!boss||!onScreen(boss)||!Number.isFinite(boss.hp))throw Error('no visible Seneschal');
const hp=boss.hp;damage(boss,hp*.05,P);
if(!(boss.hp<hp))throw Error('no damage');
for(let i=0;i<40;i++)update(.03);
damage(boss,boss.max*4,P);
if(!boss.dead){if(!boss.fbReady)throw Error('no final blow prompt');fbFinish(boss)}
if(!boss.dead||!F.god||!loadSave('P').F.god)throw Error('victory not saved');
// A level-up or party exchange may already be open when the boss falls.
// Follow the dialogue queue to the victory callback and check the destination.
for(let n=0;n<8&&dlg;n++){skipDlg();advDlg()}
update(.03);
if(!gate&&!trans)throw Error('no victory exit: '+state+' queued '+dlgQ.length);
return ['origin','cradle'].includes((gate||trans).to)&&!bossList().some(q=>q.boss==='god')
""",
    "NG+ Void reload during lost spirits": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};setupLand('void');
Object.assign(F,{vb:8,hb:8,pO:true,pG:true,pD:true,ngOrbs:3,ngHello:1,
 n2:{st:'done'},n3:{a:5,st:'site',i:1},seneschalReached:true});
save();startCont('P',loadSave('P'));
if(!objective().includes('Defeat the Seneschal'))throw Error(objective());
for(let i=0;i<3;i++)update(1/60);
return bossList().filter(q=>q.boss==='god').length===1&&!trans&&F.n3.i===1
""",
    "NG+ Seneschal guide and stranded boss": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};setupLand('void');enemies=[];
Object.assign(F,{vb:8,hb:8,pO:true,pG:true,pD:true,seneschalReached:true,
 ngE:{void:{x:P.x+150,y:P.y,got:0}}});
const boss=spawnBoss('god',P.x+1500,P.y);boss.hp*=.6;
const hp=boss.hp;progress();
return objTarget()[0]===boss&&d2(boss,P)<320**2&&mzFree(boss.x,boss.y)&&
 boss.hp===hp&&bossList().length===1
""",
    "NG+ Void threshold and dialogue": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};setupLand('void');enemies=[];
Object.assign(F,{vb:8,hb:7,pO:true,pG:true,pD:true,ngOrbs:3,ngHello:1});
const lord=spawnBoss(VBD[0],P.x+200,P.y);lord.dead=true;bossDown(lord);
update(1/60);if(!dlg)throw Error('missing introduction');
skipDlg();advDlg();update(1/60);
const bosses=bossList().filter(q=>q.boss==='god');
return bosses.length===1&&F.seneschalReached&&d2(P,bosses[0])<320**2
""",
    "NG+ Purge stays separate from Seneschal": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};setupLand('void');enemies=[];
Object.assign(F,{vb:8,hb:8,pO:true,pG:true,pD:true,emberAdult:true,nimbus:true,
 n2:{st:'purge'},seneschalReached:true});
progress();if(dlg||bossList().length||objective().includes('Seneschal'))return false;
F.n2.st='done';progress();return bossList().some(q=>q.boss==='god')
""",
    "final form face scales and poses": """
KF.hkv=1;
F.emberAdult=F.emberCrown=true;EMT.hf=30;emWorldDraw=true;
const face=afFace, sizes=[];
afFace=o=>{
 const m=ctx.getTransform();
 sizes.push(Math.hypot(m.a,m.b));
 return face(o)
};
// Moving Kiro also draws afterimages. Check every pass and require
// each character to contribute at least one face.
const measure=draw=>{
 const before=sizes.length;
 draw();
 if(before===sizes.length)throw Error('missing face');
};
time=0;quickTmu();measure(drawTB);endTmu(true);
EMBS.kFinal=true;kfMode='on';
for(const side of [-1,1]){
 time+=.2;P.face=side;P.mv=side===1;KF.atk=P.mv?.2:0;
 ctx.save();measure(drawHero);ctx.restore();
 ctx.save();const k=emAdultSc()*lkSize('E');ctx.scale(side*k,k);
 measure(()=>drawEmberAdult({atk:KF.atk}));ctx.restore();
}
return sizes[0]>0 && sizes.slice(1).every(k=>nearEq(k,sizes[0]*.8))
""",
    "first summon attacks": """
quickTmu(); updHeroes(.1);
return tmu && TB && party.every(b=>b.hf>0 && Number.isFinite(b.hcd)) && Number.isFinite(O.hsT)
""",
    "attack and skill rates": """
quickTmu();
for(const b of party) Object.assign(b,{cd:2,c2:2,c3:2,c4:2,c5:2,hcd:2});
[updSoltherion,updAzmodrath,updVymorgath].forEach((fn,i)=>partyRateTick(party[i],fn,.1));
updHeroes(.1); updUlts(.1);
return party.every(b=>nearEq(b.cd,1.925)&&nearEq(b.hcd,1.925)&&
 ['c2','c3','c4','c5'].every(k=>nearEq(b[k],1.92)))
""",
    "damage ownership": """
const hit=src=>{const hp=e.hp;damage(e,100,src,true);return hp-e.hp};
const base=party.map(hit);quickTmu();
// Throne of Creation: the party deals +30% while the Ethereal Queen is summoned
// Dravoryn deals x2.5 in the normal party only, so his Trinity hits compare against the unboosted value
return base.every((v,i)=>{const u=party[i]===D?v/2.5:v;return v>0&&nearEq(hit(party[i]),u*.75*1.3)&&
 nearEq(partyEffectHit({trinity:true},()=>hit(party[i])),u*1.3)})
""",
    "Judgment cannot hit after fusion": """
quickTmu(); if(!activateTrinityJudgment(TB))return false;
toggleFuse();const hp=e.hp;updateTrinityJudgment(.6);
return fused&&!TB&&!tmu&&e.hp===hp&&!e.frz
""",
    "fusion removes orbs and lasers": """
updAzmodrath(.01);updVymorgath(.01);
if(!shots.length||!lasers.length)throw Error('no projectiles');
shots.push({own:P});toggleFuse();unfuse(true);
return shots.length===1&&shots[0].own===P&&!lasers.length
""",
    "pending fourth skills and manual fusion guard": """
Object.assign(F,{vb:2,hb:2,demon:true});
for(const k of ['O','G','D']){F['p'+k]=F['q'+k]=true;ult4(k)}
if(!sin||!waveQ||!roarM)throw Error('fourth skills did not start');
toggleFuse();
for(const k of ['O','G','D']){({O,G,D})[k].c4=0;ult4(k)}
return !sin&&!waveQ&&!roarM&&party.every(b=>b.c4===0)
""",
    "active hero timers survive summon": """
startHero('O'); O.hcd=.21;O.hsT=4;O.sing=1;
quickTmu();return O.hcd===.21&&O.hsT===4&&O.sing===1
""",
    "Nyxara and Kiro DOTs": """
F.egg=true;emberTick(.01);const pet=EMB;
toggleFuse();if(!fused)toggleFuse();emberTick(.1);
const n0=e.dots.length;ceDmg(()=>addDot(e,10,P));addDot(e,30,D);
const h0=e.hp;teamHit(e,100,O);const h1=e.hp;ceDmg(()=>teamHit(e,100,P));
return !!pet&&!EMB&&fused&&e.dots.length===n0+1&&e.dots[e.dots.length-1].nyxara&&h1===h0&&e.hp<h1
""",
    "Nimbus Mirage Trio duration and cooldown": """
F.nimbus=true;mirageCd=0;mirageTick(.01);
if(mirage.l.length!==3)return false;
mirageTick(20);return !mirage&&mirageCd===5
""",
    "first Seneschal encounter": """
setupLand('void');dlg=null;enemies=[];
Object.assign(F,{vb:VBN,hb:VBN-1,pO:true,pG:true,pD:true});
progress();if(dlg||enemies.some(q=>q.boss==='god'))return false;
F.hb++;progress();if(!dlg)return false;
skipDlg();advDlg();progress();
return loadSave('P').F.seneschalReached&&enemies.filter(q=>q.boss==='god').length===1
""",
    "summoned heroes acquire targets": """
quickTmu();
for(let i=0;i<36;i++)updHeroes(1/60);
return !!(O.ha>0 && G.hs && D.hs)
""",
    "version 4 save round trip": """
O.k=111;G.shiny=true;F.egg=F.nimbus=F.emberAdult=true;
F.trinityKnown=1;F.trinityHpPct=.43;save();const s=loadSave('P');
startCont('P',s);return s.v===4&&O.k===111&&G.shiny&&F.egg&&nimbusOn()&&
 emberAdult()&&trinityPct()===.43&&F.lineage===s.lineage
""",
    "Seneschal recovery and duplicate guard": """
setupLand('void');dlg=null;enemies=[];
Object.assign(F,{vb:VBN,hb:VBN,pO:true,pG:true,pD:true,seneschalReached:true});
progress();progress();const bosses=()=>enemies.filter(q=>q.boss==='god'&&!q.dead);
if(bosses().length!==1)return false;
bosses()[0].dead=true;F.god=true;progress();return !bosses().length
""",
    "NG+ rebirth and reload": """
P.k=1234;F.ngU=true;save();const id=F.lineage;startNGP();
if(ng!==1||F.ngOrbs!==0||P.k!==1234||F.lineage!==id)return false;
for(let i=0;i<3;i++){
 dlg=null;state='play';const o=F.ngOP[i];P.x=o.x;P.y=o.y;updHfx(.016);
 if(F.ngOrbs!==i+1)return false;
 if(!i){startCont('P',loadSave('P'));if(!O.on||G.on||D.on)return false}
}
return O.on&&G.on&&D.on&&loadSave('P').F.ngOrbs===3
""",
    "Fusion All hides all four companion cards and restores them": """
F.egg=true;partyBarMode='on';syncFusionPartyCards();
const cards=['O','G','D','E'].map(k=>$('bud'+k));
if(cards.some(el=>el.style.display==='none'))return false;
toggleFuse();if(!fused||cards.some(el=>el.style.display!=='none'))return false;
hud(.2);updatePartyBars();if(cards.some(el=>el.style.display!=='none'))return false;
unfuse(true);if(fused||cards.some(el=>el.style.display==='none'))return false;
F.egg=false;updatePartyBars();return cards[3].style.display==='none'&&cards.slice(0,3).every(el=>el.style.display!=='none')
""",
    "Rainbow strike sequence and direction": """
const front={...e,id:124,x:P.x+60,y:P.y+20},far={...e,id:125,x:WORLD-10,y:WORLD-20},back={...e,id:126,x:P.x-120};
enemies=[front,far,back];let hits=[];teamHit=(q,d)=>hits.push([q.id,d]);KRB.land=land;
for(let i=0;i<200;i++){kfRainbowTick(.01,true,true);kfRainbowBolts(.01)}
if(hits.filter(h=>h[0]===124).length!==10||hits.filter(h=>h[0]===125).length!==10||hits.some(h=>h[0]===126)||hits.some(h=>!nearEq(h[1],KD()*5)))return false;
if(!nearEq(front.max,1e5)||!nearEq(far.max,1e5)||kfWeakRatio(back)!==1)return false;
for(let i=0;i<95;i++){kfRainbowTick(.01,true,true);kfRainbowBolts(.01)}
if(hits.length!==20)return false;
kfWeakTick(9);if(!front.kfWeak)return false;kfWeakTick(1.1);
return nearEq(front.max,1e9)&&nearEq(front.hp,1e9)&&kfWeakRatio(front)===1
""",
    "Queen casts up to nine Void Chains": """
const T={x:P.x,y:P.y,face:1};
enemies=Array.from({length:12},(_,i)=>({...e,id:i+1,x:P.x+10+i*10}));
let n=0;teamHit=()=>n++;queenChains(T);
return n===9&&QFX.length===9&&QFX.every(f=>f.k==='chain')&&enemies.filter(q=>q.slow===3).length===9
""",
    "Ultimate manual facing and no legacy Thunder": """
EMBS.kFinal=true;kfMode='on';auto=false;P.face=-1;P.cd=0;P.tcd=0;shockHeld=false;thunderWant=true;
e.x=P.x+60;e.y=P.y;e.ch=[];e.cd=999;e.think=999;e.wt=999;e.wx=0;e.wy=0;KRB.land=land;
let playerHits=0;const old=teamHit;teamHit=function(q,a,src){if(src===P&&(q===e||!KRB.bolts.some(b=>b.hit.has(q)&&nearEq(b.dmg,a))))playerHits++;return old(q,a,src)};update(.02);
return kFinalOn()&&KF.cT>0&&KRB.bolts.length>0&&KRB.bolts[0].face===-1&&playerHits===0;
""",
    "Independent auto Balance Strike and Omni Slash": """
EMBS.kFinal=true;kfMode='on';auto=true;e.x=P.x+220;e.y=P.y;e.hp=e.max=1e99;KF.ccd=999;KF.cd=0;thunderWant=true;
let hits=[];teamHit=(q,d)=>hits.push([d,KD()]);let waves=0,omni=0;const _w=kfWave,_r=kfRainbowStrike;kfWave=function(...args){if(args[3])waves++;return _w(...args)};kfRainbowStrike=function(...args){omni++;return _r(...args)};
for(let i=0;i<200;i++){kfTick(.01);kfRainbowBolts(.01)}
if(waves!==2||omni!==10||!hits.some(([d,k])=>nearEq(d,k*100))||!hits.some(([d,k])=>nearEq(d,k*5))||!hits.some(([d,k])=>nearEq(d,k*20)))return [waves,omni,hits.map(([d,k])=>d/k)];
auto=false;for(let i=0;i<120;i++){kfTick(.01);kfRainbowBolts(.01)}
if(waves!==2||omni!==10)return false;
kfMode='off';kfTick(.01);return KF.waves.length===0&&KF.pul.length===0&&KF.minis.length===0;
""",
    "Normal wave respects automatic setting and transition": """
EMBS.kFinal=true;kfMode='on';auto=false;KF.ccd=99;KF.waveLand=land;KF.cd=0;let waves=0;const _w=kfWave;kfWave=function(...a){waves++;return _w(...a)};
kfTick(.1);if(waves)return false;auto=true;trans={};kfTick(.1);if(waves)return false;trans=null;kfTick(.1);return waves===1;
""",
    "Crowned active damage boost leaves passive and adult damage unchanged": """
F.egg=true;F.emberAdult=true;EMB={x:P.x,y:P.y,face:1,cd:99,puff:0};emFormForce='adult';
const base=emDmg(2)/pDmg(),oldAtk=emAtkK();emFormForce='crown';
if(!nearEq(base,2)||!nearEq(emDmg(2)/pDmg(),3)||!nearEq(emAtkK(),oldAtk*1.25))return false;
let hits=[];teamHit=(q,d)=>hits.push(d/pDmg());addDot=()=>{};emPT.g=0;emPT.s=99;emPT.n=99;e.x=P.x+10;e.y=P.y;emberPassTick(.01);
if(hits.length!==1||!nearEq(hits[0],1))return ['passive',hits];
hits=[];CE.shots=[{x:e.x,y:e.y-er(e)*.4,t:e,tr:[]}];ceShotTick(.01);
if(hits.length!==1||!nearEq(hits[0],3))return ['focus',hits];
hits=[];CE.whirls=[{x:e.x,y:e.y,R:100,t:5,T:5,tk:0,ck:99,spun:new Set(),dot:new Set()}];ceWhirlTick(.01);
if(!hits.some(d=>nearEq(d,7.5))||!hits.some(d=>nearEq(d,1.5)))return ['whirl',hits];
emFormForce='adult';return nearEq(emDmg(2)/pDmg(),2)&&nearEq(emAtkK(),oldAtk)
""",
    "Crowned fireball direct and burn damage bonus excludes Nimbus mirage": """
F.egg=true;F.emberAdult=true;EMB={x:P.x,y:P.y,face:1,cd:99,puff:0};emFormForce='crown';e.x=P.x+10;e.y=P.y;
let hits=[],dots=[];teamHit=(q,d)=>hits.push(d/pDmg());addDot=(q,d)=>dots.push(d/pDmg());
const f={x:e.x,y:e.y-er(e)*.4,t:e,b:9,n:0,hit:new Set(),tr:[],ad:1,big:1,vx:0,vy:0,life:0};
emberFB=[f];emberTick(.01);
if(hits.length!==1||!nearEq(hits[0],2.925)||dots.length!==1||!nearEq(dots[0],1.95))return ['fireball',hits,dots];
hits=[];dots=[];emberFB=[{...f,t:e,fade:null,done:false,ad:0,mir:1,x:e.x,y:e.y-er(e)*.4,n:0,hit:new Set(),tr:[]}];emberTick(.01);
return hits.length===1&&nearEq(hits[0]*emAtkK(),1.5)&&dots.length===1&&nearEq(dots[0]*emAtkK(),.75)
""",
    "Crowned Tempest first in rotation and shared ultimate cue": """
F.egg=F.emberAdult=true;emFormForce='crown';EMB={x:P.x,y:P.y,face:1,cd:99,puff:0};e.x=P.x+3*CM();e.y=P.y;e.hd1=0;
CE.tcd=0;auto=true;ucues=[];if(ceTempest(false)||CE.tem||ucues.length)return false;
if(!emberUlt(false)||!CE.tem||CE.tcd!==45||ucues.length!==1||ucues[0].txt!=='Crowned Nyxara: Abyssal Tempest')return false;CE.tem=null;CE.tcd=0;ucues=[];
const q={...e,id:124,x:e.x+2},r={...e,id:125,x:e.x+3};enemies=[e,q,r];
for(let i=0;i<100;i++)ceTemTick(.01);
if(CE.tem||CE.tcd)return false;
if(!emberUlt(true)||CE.tcd!==45||ucues.length!==1||ucues[0].hero||ucues[0].txt!=='Crowned Nyxara: Abyssal Tempest')return false;
emberUlt(true);if(CE.tcd!==45||ucues.filter(u=>/Tempest/.test(u.txt)).length!==1)return false;
CE.tcd=0;CE.tem=null;fused=true;emberUlt(true);fused=false;return ucues.length>=1;
""",
    "Abyssal Tempest 30s duration 45s cooldown and 0.75s 5N hits": """
F.egg=F.emberAdult=true;emFormForce='crown';EMB={x:P.x,y:P.y,face:1,cd:99,puff:0};e.x=P.x+3*CM();e.y=P.y;e.hd1=0;CE.tcd=0;
if(!ceTempest(true)||CE.tem.T!==30||CE.tem.t!==30||CE.tcd!==45)return false;
const w=CE.tem;w.tx=w.x;w.ty=w.y;w.rt=999;w.fk=999;
let hits=[];teamHit=(q,d)=>hits.push(d/pDmg());
for(let i=0;i<2999;i++)ceTemTick(.01);
if(!CE.tem||hits.length!==40||hits.some(d=>!nearEq(d,5)))return ['duration/hits',CE.tem?.t,hits.length,hits];
ceTemTick(.02);if(CE.tem||CE.tcd<14.97||CE.tcd>15.01||ceTempest(true))return ['cooldown',CE.tcd];
ceTemTick(15);return CE.tcd===0&&ceTempest(true)&&CE.tem.T===30&&CE.tcd===45
""",
    'Omni Slash requires manual cast and recharges in six seconds': """
EMBS.kFinal=true;kfMode='on';auto=true;KF.ccd=99;KF.cd=99;KRB.land=land;KRB.age=6;KRB.count=0;
let n=0;const old=kfRainbowStrike;kfRainbowStrike=function(...a){n++;return old(...a)};
for(let i=0;i<100;i++)kfTick(.01);
if(n!==0)return false;
thunderWant=true;for(let i=0;i<200;i++)kfTick(.01);if(n!==10)return false;
thunderWant=true;kfTick(.01);if(n!==10)return false;
for(let i=0;i<399;i++)kfTick(.01);if(n!==10)return false;
thunderWant=true;kfTick(.01);return n===11&&KRB.age<.1;
""",
    'Fivefold Dawn passive without Auto or enemies': """
EMBS.kFinal=true;kfMode='on';auto=false;enemies=[];KF.ccd=0;
kfTick(.01);if(KF.clones.length!==4||KF.cT<4.9)return false;
for(let i=0;i<500;i++)kfTick(.01);if(KF.cT>0||KF.clones.length!==0)return false;
for(let i=0;i<100;i++)kfTick(.01);return KF.clones.length===4&&KF.cT>4.9;
""",
    'Bow to Me freeze silence five drain ticks one dark strike': """
EMBS.kFinal=true;kfMode='on';auto=false;VW=600;VH=400;cam.s=1;cam.x=P.x;cam.y=P.y;
e.x=P.x+60;e.y=P.y;e.cd=0;e.rc=0;e.hp=e.max=1e9;e.ch=[];const far={...e,id:124,x:P.x+1000};enemies=[e,far];tele=[{src:e},{src:far}];eshots=[{src:e},{src:far}];KF.bowLand=land;KF.bowCD=.01;
let drain=[],dark=[];damage=(q,a,src)=>{if(kfBowDrainCtx)drain.push([q,a]);};teamHit=(q,a)=>dark.push([q,a]);
kfBowTick(.01);if(e.frz!==3||!kfBowLocked(e)||far.kfBowUntil||tele.length!==1||eshots.length!==1)return false;
for(let i=0;i<200;i++)kfBowTick(.01);
if(drain.length!==5||drain.some(([q,a])=>q!==e||!nearEq(a,e.max*.1))||dark.length!==1||dark[0][0]!==e||!nearEq(dark[0][1],KD()*10))return [drain.length,dark.length];
time+=7.99;if(!kfBowLocked(e))return false;time+=.02;return !kfBowLocked(e);
""",
    'mobile Crowned Tempest above Auto and Omni above Balance': """
EMBS.kFinal=true;kfMode='on';F.egg=F.emberAdult=true;emFormForce='crown';EMB={x:P.x,y:P.y,face:1,cd:99,puff:0};
hideAll();kfTick(.01);hud(.01);uiEmberUlt();const r=id=>$(id).getBoundingClientRect(),a=r('auto'),s=r('shock'),n=r('uE'),o=r('thunder');
return n.bottom<=a.top&&o.bottom<=s.top&&Math.abs((n.left+n.right)-(a.left+a.right))<4&&Math.abs((o.left+o.right)-(s.left+s.right))<4&&Math.abs(n.top-o.top)<4&&n.width>0&&o.width>0;
""",
    "Large lightning classification keeps small zaps crisp": """
VW=600;VH=400;cam.s=1;
return !largeZap({w:2,pts:[[0,0],[10,20]]})&&largeZap({w:2,pts:[[0,0],[0,300]]})&&largeZap({w:12,pts:[[0,0],[10,20]]});
""",
    "New game main story recruits and boss portals": """
ng=0;car=null;fresh();slot='P';state='play';dlg=null;dlgQ=[];setupLand('meadow',true,false);enemies=[];
const drain=()=>{for(let i=0;i<30&&dlg;i++){skipDlg();advDlg()}};
const enter=l=>{setupLand(l,true,false);state='play';dlg=trans=null;dlgQ=[];enemies=[];};
const expectGate=l=>{if((gate||trans)?.to!==l)throw Error('missing exit to '+l+' from '+land)};
const win=id=>{const b=enemies.find(q=>q.boss===id&&!q.dead);if(!b)throw Error('missing '+id);b.t0=time-2;damage(b,b.max*4,P);if(!b.dead&&b.fbReady)fbFinish(b);if(!b.dead)throw Error('not defeated '+id);drain()};
F.st=50;progress();expectGate('sky');enter('sky');F.st=50;progress();drain();if(!F.key)throw Error('key');P.x=LM.sky.x;P.y=LM.sky.y;progress();drain();if(!F.o||!O.on)throw Error('Aurelith');
F.st=50;progress();drain();win('angel');expectGate('dark');enter('dark');F.st=50;progress();drain();if(!F.book)throw Error('book');
P.x=LM.dark.x;P.y=LM.dark.y+70;progress();drain();if(!F.g||!G.on)throw Error('Vaelzareth');
F.st=50;progress();drain();win('slimeking');expectGate('blossom');enter('blossom');F.st=50;P.x=LM.spring.x;P.y=LM.spring.y;progress();drain();if(!F.water)throw Error('water');expectGate('hell');
enter('hell');P.x=LM.hell.x;P.y=LM.hell.y;progress();drain();if(!F.wd)throw Error('dragon well');
P.x=LM.throne.x;P.y=LM.throne.y;progress();drain();win('demon');if(!D.on||!F.it||!F.demon)throw Error('Dravoryn');
F.st=50;progress();expectGate('blossom');enter('blossom');progress();drain();P.x=LM.spring.x;P.y=LM.spring.y;progress();drain();if(!F.genie)throw Error('genie');expectGate('void');
return true;
""",
    "Main story memory bosses solo seed and Origin trials": """
ng=0;F.god=true;F.angel=F.slime=F.demon=true;F.mem={};F.memAsk=true;
const enter=l=>{setupLand(l,true,false);state='play';dlg=trans=null;dlgQ=[];enemies=[]};
const drain=()=>{for(let i=0;i<30&&dlg;i++){skipDlg();advDlg()}};
const win=id=>{const b=enemies.find(q=>q.boss===id&&!q.dead);if(!b)throw Error('missing '+id);b.t0=time-2;damage(b,b.max*4,P);if(!b.dead&&b.fbReady)fbFinish(b);if(!b.dead)throw Error('not defeated '+id);drain();enemies=[]};
for(const l of ['cradle','kings','abyss']){enter(l);F.st=0;progress();drain();F.st=600;
 for(let i=0;i<3;i++){progress();drain()}
 if(F.mem[l]!==4)throw Error(l+' phase '+F.mem[l]);win(MEML[l].boss);
 if(F.mem[l]!==5||(gate||trans)?.to!==MEML[l].nx)throw Error(l+' ending');
}
enter('hearth');F.st=0;progress();drain();F.st=200;progress();drain();
if(F.mem.hearth!==5)return false;
for(const l of ['lcave','hgate','dball','sgate']){enter(l);soloProgress();drain();
 if(l==='lcave'){SL.t=6;soloProgress();drain();P.x=SL.end.x;P.y=SL.end.y;}
 else if(l==='hgate'){SL.t=9;soloProgress();drain();SL.sit=2;}
 else if(l==='dball'){P.x=SL.door.x;P.y=SL.door.y;soloProgress();drain();P.x=SL.host.x;P.y=SL.host.y;}
 else SL.locks=[1,1,1];
 soloProgress();drain();if(F.solo[l]!==5)throw Error(l+' solo phase '+F.solo[l]);
}
enter('origin');F.tri=0;
for(const id of TRIAL){trialCD=0;progress();drain();win(id)}
trialCD=0;progress();drain();if(!enemies.some(e=>e.boss==='father'))throw Error('father did not spawn');
return F.tri===6&&F.mem.hearth===5&&seedDone();
""",
    "NG+ Hollow trials and Ashgrim phase recovery": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};F.god=true;F.egg=true;F.hw={st:'trial',b:31,tr:1};setupLand('hollow',true,false);state='play';dlg=trans=null;enemies=[];
const drain=()=>{for(let i=0;i<30&&dlg;i++){skipDlg();advDlg()}};
hollowTick(.016);drain();if(HW.tr?.k!=='flower')return false;
HW.tr.t=.001;hollowTick(.016);if(F.hw.tr!==2)return false;
hollowTick(.016);drain();if(HW.tr?.k!=='dark')return false;P.k+=40;hollowTick(.016);
hollowTick(.016);drain();if(HW.tr?.k!=='hold')return false;
P.x=HW.tr.x;P.y=HW.tr.y;HW.tr.t=.001;hollowTick(.016);drain();if(F.hw.st!=='wyrm')return false;
hollowTick(.016);let b=enemies.find(e=>e.boss==='wyrm');if(!b)return false;b.dead=true;bossDown(b);hollowTick(.016);drain();if(F.hw.st!=='echo')return false;
hollowTick(.016);b=enemies.find(e=>e.boss==='ashecho');if(!b)return false;b.hp=b.max*.49;hollowTick(.016);drain();if(F.hw.st!=='echo2'||!b.fin)return false;
b.dead=true;bossDown(b);hollowTick(.016);drain();return F.hw.st==='grow'&&F.hw.endSeen===1;
""",
    "NG+ last flame and final mask shard survive reload": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};F.egg=F.emberAdult=F.nimbus=true;F.god=true;F.hw={b:31,st:'flames'};setupLand('hollow');dlg=trans=null;state='play';
hollowTick(.016);if(F.hw.st!=='trial'||F.hw.tr!==1)return false;
dlg=null;dlgQ=[];state='play';F.hw.st='done';F.n2={st:'shards',b:7};n2Tick(.016);
return F.n2.st==='crown'&&!!dlg;
""",
    "Soak: 60 game seconds of heavy fighting in every land": """
const bad=[],slow=[];window.__soak=[];hurtP=function(){};
for(const k of Object.keys(LANDS)){try{setupLand(k);state='play';dlg=trans=null;P.k=Math.max(P.k||0,500);
  const t0=performance.now();let worst=0;
  for(let i=0;i<240;i++){if(i%40===0){for(let j=0;j<8;j++)spawnAt(P.x+rnd(-500,500),P.y+rnd(-600,600),'imp',P.k);if(i===0)try{spawnBoss('angel',P.x+250,P.y-150).t0=time-5}catch(e){}}
    if(i%60===0){for(const e of enemies.slice(0,8))if(!e.dead){try{holyBurn(e,5)}catch(x){}e.frz=Math.max(e.frz||0,1);try{sealE(e,1)}catch(x){}}}
    if(i===80)fused=true,dclouds=[0,1,2,3,4].map(n=>({x:P.x+n*40,y:P.y-90,k:2,th:8,ph:n,idx:n}));if(i===84)try{darkCloudP()}catch(x){}if(i===180){fused=false;dclouds=[]}
    dlg=null;if(typeof dlgQ!=='undefined')dlgQ.length=0;trans=null;state='play';const a=performance.now();update(.25);if(i%8===0)draw();worst=Math.max(worst,performance.now()-a)}
  const ms=(performance.now()-t0)/240;window.__soak.push([k,+ms.toFixed(2),+worst.toFixed(1),enemies.length]);if(ms>120)slow.push(k+' '+ms.toFixed(1)+'ms/frame')}catch(err){bad.push(k+':'+String(err).slice(0,100))}}
fused=false;dclouds=[];JF=null;console.log('SOAK '+JSON.stringify(window.__soak));
return bad.length||slow.length?bad.concat(slow):true;
""",
    "A leaked blend mode never washes the next frame white": """
state='play';dlg=trans=null;ctx.globalCompositeOperation='lighter';ctx.globalAlpha=.3;draw();
return ctx.globalCompositeOperation==='source-over'&&ctx.globalAlpha===1?true:['mode '+ctx.globalCompositeOperation+' alpha '+ctx.globalAlpha];
""",
    "Final-blow card hides after 4 seconds and Legion Blow finishes every ringed boss": """
const out=[];state='play';dlg=trans=null;fbSupUntil=0;fbCard(Object.keys(BOSS)[0],[['Kiro','Kyu! (test)','#7cf']],false);const c=document.getElementById('fbCard');if(getComputedStyle(c).display==='none')out.push('card did not show');c.hidden=true;if(getComputedStyle(c).display!=='none')out.push('hidden card still shows');c.hidden=false;fbCardHide();if(getComputedStyle(c).display!=='none')out.push('tap-hide failed');
enemies=enemies.filter(e=>!e.boss);const ids=Object.keys(BOSS).slice(0,5);for(const id of ids){try{const b=spawnBoss(id,P.x+rnd(-200,200),P.y-150);if(b){b.hp=b.max=1e6;b.t0=time-5}}catch(e){}}
const bs=enemies.filter(e=>e.boss&&!e.dead);for(const b of bs)damage(b,b.max*2,P);const L=fbReadyList();if(L.length>3){fbFinish(L[0]);for(let i=0;i<3;i++){dlg=null;state='play';update(.016)}const left=L.filter(b=>!b.dead&&b.hp>0).length;if(left)out.push(left+' ringed bosses left after Legion Blow');if(!(goldCdT>0))out.push('no golden no-cooldown')}else out.push('only '+L.length+' ringed');
goldCdT=0;return out.length?out:true;
""",
    "No enemy stays at 1 HP longer than 1 second in any land": """
const bad=[];
/* Story steps (for example the Origin's trial echoes) open a dialog on every update, which pauses the 1 HP timer; switch them off here. */
/* Attacks off too, so the 1 HP rule itself must finish them, the same way every run. */
const _pgT=progress,_aaT=allyAtk,_auT=auto;progress=()=>{};allyAtk=false;auto=false;
try{
for(const k of Object.keys(LANDS)){try{setupLand(k);state='play';dlg=trans=null;fused=false;enemies=enemies.filter(e=>e.boss);
  const made=[];for(let i=0;i<5;i++){spawnAt(P.x+300+i*40,P.y+200,'imp',1);made.push(enemies[enemies.length-1])}
  const [a,b,c,d,e]=made;a.hp=1;a.frz=5;b.hp=1;b.hd1=2;b.frz=3;gdoom.push(b);c.hp=1;c.hd1=1;c.frz=1.1;c.icy=1;icyD.push(c);d.hp=1;d.sinHoldT=1;d.frz=2;e.hp=1;e.frz=8;
  for(let i=0;i<30;i++){dlg=null;if(typeof dlgQ!=='undefined')dlgQ.length=0;trans=null;state='play';update(.05)}
  const alive=made.filter(x=>!x.dead);if(alive.length)bad.push(k+':'+alive.length+' still alive after 1.5 s')}catch(err){bad.push(k+':'+String(err).slice(0,80))}}
}finally{progress=_pgT;allyAtk=_aaT;auto=_auT}
return bad.length?bad:true;
""",
    "Fivefold Judgement works in every land": """
const bad=[];const lands=Object.keys(LANDS);
for(const k of lands){try{setupLand(k);state='play';dlg=trans=null;fused=true;dclouds=[];JF=null;JFcd=0;
  for(let i=0;i<5;i++)dclouds.push({x:P.x+i*40,y:P.y-90,k:9,th:9,ph:i,idx:i});
  enemies=enemies.filter(e=>!e.boss);for(let i=0;i<3;i++)spawnAt(P.x+80+i*30,P.y,'imp',1);
  darkCloudP();if(!JF){bad.push(k+':no cast');continue}
  for(let i=0;i<40&&JF;i++){dlg=null;if(typeof dlgQ!=='undefined')dlgQ.length=0;trans=null;state='play';update(.15);draw()}
  if(JF)bad.push(k+':stuck '+JF.t.toFixed(2))}catch(e){bad.push(k+':'+String(e).slice(0,80))}}
fused=false;dclouds=[];JF=null;
return bad.length?bad:true;
""",
    "Celebration Garden enemies still fall at infinite stats": """
ng=1;P.k=Infinity;Object.assign(F,{egg:true,emberAdult:true,nimbus:true,god:true,hw:{st:'done'},n2:{st:'done'},n3:{st:'done'},a4Go:1,n4:{a:11,st:'party',k:0,i:7}});
setupLand('balloonroom');state='play';dlg=trans=null;enemies=[];
for(let i=0;i<4;i++)spawnAt(P.x+120+i*30,P.y,'imp',P.k);
const list=enemies.filter(e=>!e.dead&&!e.boss);if(list.length<4)return ['spawn',list.length];
for(const e of list){for(let j=0;j<3&&!e.dead;j++){damage(e,Infinity,P);update(.016)}}
const bad=list.filter(e=>!e.dead);return bad.length===0&&F.n4.k>=4?true:['alive',bad.length,String(bad[0]&&bad[0].hp),F.n4.k];
""",
    "NG+ boss respawn and saved victory through Hollow Crown": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};Object.assign(F,{egg:true,emberAdult:true,nimbus:true,god:true,hw:{st:'done'},n2:{st:'crown',b:7}});
setupLand('hollow');state='play';dlg=trans=null;enemies=[];n2Tick(.016);
const a=enemies.find(b=>b.boss==='hcrown');if(!a)return false;
enemies=[];n2Tick(.016);const b=enemies.find(q=>q.boss==='hcrown');if(!b||a===b)return false;
const before=F.hb;b.t0=time-2;damage(b,b.max*4,P);if(!b.dead){if(!b.fbReady)return ['no final blow prompt'];fbFinish(b)}
if(!b.dead||F.hb!==before||F.n2.bossDefeated!=='hcrown')return ['death',b.dead,F.hb,before,F.n2];
const saved=loadSave('P');startCont('P',saved);dlg=trans=null;dlgQ=[];state='play';n2Tick(.016);
return F.n2.st==='taken'&&!enemies.some(q=>q.boss==='hcrown'&&!q.dead);
""",
    "NG+ Purge introduction transformation half-health and victory recovery": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};Object.assign(F,{egg:true,emberAdult:true,nimbus:true,emberCrown:true,god:true,hw:{st:'done'},n2:{st:'void'},ngOrbs:3,ngHello:1});
setupLand('void',true,false);state='play';dlg=trans=null;enemies=[];time=30;
const drain=()=>{for(let i=0;i<30&&dlg;i++){skipDlg();advDlg()}};
n2Act3(.016);drain();if(F.n2.st!=='purge')return ['intro',F.n2.st];
n2Act3(.016);if(!enemies.some(e=>e.boss==='purged'))return false;N2.pT=.001;n2Act3(.016);drain();if(F.n2.st!=='fall')return false;
n2Act3(.016);drain();if(F.n2.st!=='final'||!kFinalOn()||P.hp<=1)return ['transform',F.n2.st,P.hp,kFinalOn()];
let b=enemies.find(e=>e.boss==='purged');if(!b)return false;b.hp=b.max*.49;n2Act3(.016);drain();if(F.n2.st!=='final2'||!b.fin)return false;
enemies=[];n2Act3(.016);b=enemies.find(e=>e.boss==='purged');if(!b||b.hp!==b.max*.5)return false;
b.dead=true;bossDown(b);n2Act3(.016);if(F.n2.st!=='end')return false;time+=7;n2Act3(.016);drain();return F.n2.st==='done'&&titles.unmasked===1;
""",
    "NG+ late acts 4 to 8 checkpoint journey and final choice recovery": """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};Object.assign(F,{egg:true,emberAdult:true,nimbus:true,god:true,hw:{st:'done'},n2:{st:'done'},n3:{a:4,st:'intro'},ngOrbs:3,ngHello:1});
const drain=()=>{for(let i=0;i<30&&dlg;i++){skipDlg();advDlg()}};
const s=F.n3;
for(let act=4;act<=7;act++){
 if(s.a!==act||s.st!=='intro')return ['intro',act,s.a,s.st];
 n3Tick(.016);drain();
 const A=A3[act];
 for(let i=0;i<A.sites.length;i++){setupLand(A.sites[i],true,false);dlg=trans=null;state='play';enemies=[];
  if(A.kind==='spirit')s.huntKills=1000;
  n3Tick(.016);if(!s.sp)return ['site',act,i,s];
  P.x=s.sp.x;P.y=s.sp.y;if(A.kind==='shrine')s.t=.005;
  n3Tick(.016);drain();if(s.i!==i+1)return ['site complete',act,i,s.i,s.st];
 }
 setupLand(A.bossLand,true,false);dlg=trans=null;state='play';enemies=[];
 n3Tick(.016);drain();if(s.st!=='boss')return ['boss phase',act,s.st];
 n3Tick(.016);let b=enemies.find(q=>q.boss===A.boss);if(!b)return ['spawn',act];
 enemies=[];n3Tick(.016);b=enemies.find(q=>q.boss===A.boss);if(!b)return ['respawn',act];
 const prior=F.hb;b.dead=true;bossDown(b);if(F.hb!==prior||s.bossDefeated!==A.boss)return ['victory',act,s];
 n3Tick(.016);if(s.st!=='post')return ['post',act,s.st];
 n3Tick(.016);drain();if(s.st!=='gap')return ['gap',act,s.st];n3Tick(9);
}
setupLand('origin',true,false);state='play';dlg=trans=null;enemies=[];
if(s.a!==8||!F.nimFirst)return ['act8',s.a,F.nimFirst];
s.st='pre';n3Tick(.016);if(s.st!=='go')return ['reload pre',s.st];
s.st='choosing';s.choice='live';n3Tick(.016);if(!dlg)return ['reload choice',s.st];drain();
return s.st==='done'&&titles.unwritten===1&&loadSave('P').F.n3.choice==='live';
""",
    "All named story dialogue portraits draw and fit mobile": """
const names=new Set();function walk(v){if(Array.isArray(v)){if(v.length>=2&&typeof v[0]==='string'&&typeof v[1]==='string'&&v[0])names.add(v[0]);else for(const a of v)walk(a)}else if(v&&typeof v==='object')for(const a of Object.values(v))walk(a)}walk(L);
dpc.style.cssText='width:244px;height:225px';document.body.appendChild(dpc);
for(const name of names){const kind=portraitKind(name);if(!kind)throw Error('missing '+name);
 dlg={lines:[[name,'']],i:0};lastSpk=name;spkT=-1e5;drawPortrait();const w=dpc.width,h=dpc.height,buf=dpc.getContext('2d').getImageData(0,0,w,h).data;
 let solid=0;for(let y=0;y<h;y++)for(let x=0;x<w;x++){if(buf[4*(y*w+x)+3]<200)continue;solid++;if(!x||!y||x===w-1||y===h-1)throw Error(name+' clipped')}
 if(solid<300)throw Error(name+' empty')
}return true;
""",
    "Bond of Legends unlocks Trinity and Final Unbound wakes at 9,999": """
localStorage.removeItem('kiroTmuKeep');localStorage.removeItem('kiroBolDone');delete F.bol;
if(tmuOwned())throw Error('trinity should be locked');quickTmu();if(tmu)throw Error('summoned while locked');
ng=2;setupLand('unified');state='play';dlg=trans=null;F.egg=1;F.emberAdult=1;F.emberCrown=1;emFormForce='crown';
for(const k of ['O','G','D'])startHero(k);for(let i=0;i<8&&!(F.bol);i++){dlg=null;dlgQ.length=0;state='play';update(.05)}
if(!F.bol||F.bol.st!=='bond')throw Error('bond did not start '+JSON.stringify(F.bol));
const adv=()=>{let n=0;while(dlg&&n<20){n++;const cb=dlg.cb;dlg=null;state='play';if(cb)cb();if(!dlg&&dlgQ.length){const q=dlgQ.shift();dialog(q[0],q[1])}}};
adv();if(land!=='timeless')throw Error('no travel');F.bol.st='trial';F.bol.sp=0;update(.05);
const b=enemies.find(e=>e.boss==='hourtide');if(!b)throw Error('no Time Itself');
damage(b,1e300,P,true);if(!b.dead)fbFinish(b);if(!b.dead)damage(b,1e300,P,true);for(let i=0;i<20&&!dlg;i++)update(.05);adv();
if(!tmuOwned())throw Error('trinity not unlocked');
window.__k=kFinalOn;kFinalOn=()=>true;localStorage.setItem('kiroUbU','1');UB.cd=0;UB.on=false;ubStart();UB.k=9999;dlg=null;state='play';update(.05);if(UB.fin)throw Error('Final Unbound must wait for a tap');UB.k=10000;update(.05);document.getElementById('ubB').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));dlg=null;state='play';update(.05);
const ok=UB.fin&&fubOn()&&fubUnlocked();ubEnd();update(.05);const off=!UB.fin;kFinalOn=window.__k;return ok&&off;
""",
    "Heart of the Balance act unlocks the three forms in order": """
localStorage.setItem('kiroHotb','0');delete F.hb;EMBS.kFinal=1;kfMode='on';
if(kfUnlocked()||ubUnlocked()||fubUnlocked())throw Error('forms should be locked');
ng=0;F.p2=1;F.n2={st:'done'};delete F.n3;setupLand('meadow');state='play';dlg=trans=null;
const adv=()=>{let n=0;while(dlg&&n<20){n++;const cb=dlg.cb;dlg=null;state='play';if(cb)cb();if(!dlg&&dlgQ.length){const q=dlgQ.shift();dialog(q[0],q[1])}}};
for(let p=1;p<=3;p++){
  for(let i=0;i<6&&!(F.hb&&F.hb.p===p&&F.hb.st!=='gap');i++){if(F.hb&&F.hb.st==='gap')F.hb.g0=-1e9;dlg=null;dlgQ.length=0;state='play';update(.05)}
  if(!F.hb||F.hb.p!==p)throw Error('part '+p+' did not start '+JSON.stringify(F.hb));adv();
  if(hbForce()!==p||!kFinalOn())throw Error('form not lent '+p);
  F.hb.k=HB_GOAL[p];update(.05);adv();for(let i=0;i<3;i++){dlg=null;state='play';update(.05);adv()}
  if(F.hb.st!=='trial')throw Error('no trial '+p+' '+F.hb.st);hbSpawnTrial();const b=enemies.find(e=>e.boss==='hotb'+p);if(!b)throw Error('no boss '+p);
  damage(b,1e300,P,true);if(!b.dead)fbFinish(b);if(!b.dead)damage(b,1e300,P,true);for(let i=0;i<20&&!dlg;i++)update(.05);adv();
  if(hotb()<p)throw Error('not unlocked '+p);
}
return kfUnlocked()&&ubUnlocked()&&fubUnlocked()&&F.hb.done
""",
    "update and canvas rendering": """
enemies=[];quickTmu();
for(let i=0;i<90;i++){if(i===30)toggleFuse();if(i===60)quickTmu();update(1/60);if(i%15===0)draw()}
return Number.isFinite(P.hp)&&tmu&&!fused
"""
}

cases['NG+ mobile Seneschal victory with queued dialogue'] = cases[
    'NG+ mobile Seneschal fight through victory'
].replace('damage(boss,boss.max*4,P);', "dialog([['Kiro','Kyu!',SP]]);damage(boss,boss.max*4,P);")

cases['NG+ rebirth and reload'] = "P.k=1234;F.ngU=true;F.n4={done:true};save();const id=F.lineage;startNGP();if(ng!==1||P.k!==1234||F.lineage!==id||O.on||G.on||D.on)return false;startCont('P',loadSave('P'));return ng===1&&!O.on&&!G.on&&!D.on;"

cases['attack and skill rates'] = "\nquickTmu();\nfor(const b of party) Object.assign(b,{cd:2,c2:2,c3:2,c4:2,c5:2,hcd:2});\n[updSoltherion,updAzmodrath,updVymorgath].forEach((fn,i)=>partyRateTick(party[i],fn,.1));\nupdHeroes(.1); updUlts(.1);\nreturn party.every(b=>nearEq(b.cd,1.925)&&nearEq(b.hcd,1.925)&&\n ['c2','c3','c4'].every(k=>nearEq(b[k],1.92))&&nearEq(b.c5,1.9))\n"

cases['Crowned Tempest first in rotation and shared ultimate cue'] = "infU=false;F.shadow=false;armorSet=false;skin='base';\nF.egg=F.emberAdult=true;emFormForce='crown';EMB={x:P.x,y:P.y,face:1,cd:99,puff:0};e.x=P.x+3*CM();e.y=P.y;e.hd1=0;\nCE.tcd=0;auto=true;ucues=[];if(ceTempest(false)||CE.tem||ucues.length)return false;\nif(!emberUlt(false)||!CE.tem||CE.tcd!==45||ucues.length!==1||ucues[0].txt!=='Crowned Nyxara: Abyssal Tempest')return false;CE.tem=null;CE.tcd=0;ucues=[];\nconst q={...e,id:124,x:e.x+2},r={...e,id:125,x:e.x+3};enemies=[e,q,r];\nfor(let i=0;i<100;i++)ceTemTick(.01);\nif(CE.tem||CE.tcd)return false;\nif(!emberUlt(true)||CE.tcd!==45||ucues.length!==1||ucues[0].hero||ucues[0].txt!=='Crowned Nyxara: Abyssal Tempest')return false;\nemberUlt(true);if(CE.tcd!==45||ucues.filter(u=>/Tempest/.test(u.txt)).length!==1)return false;\nCE.tcd=0;CE.tem=null;fused=true;emberUlt(true);fused=false;return ucues.length>=1;\n"

cases['Abyssal Tempest 30s duration 45s cooldown and 0.75s 5N hits'] = "infU=false;F.shadow=false;armorSet=false;skin='base';\nF.egg=F.emberAdult=true;emFormForce='crown';EMB={x:P.x,y:P.y,face:1,cd:99,puff:0};e.x=P.x+3*CM();e.y=P.y;e.hd1=0;CE.tcd=0;\nif(!ceTempest(true)||CE.tem.T!==30||CE.tem.t!==30||CE.tcd!==45)return false;\nconst w=CE.tem;w.tx=w.x;w.ty=w.y;w.rt=999;w.fk=999;\nlet hits=[];teamHit=(q,d)=>hits.push(d/pDmg());\nfor(let i=0;i<2999;i++)ceTemTick(.01);\nif(!CE.tem||hits.length!==40||hits.some(d=>!nearEq(d,5)))return ['duration/hits',CE.tem?.t,hits.length,hits];\nceTemTick(.02);if(CE.tem||CE.tcd<14.97||CE.tcd>15.01||ceTempest(true))return ['cooldown',CE.tcd];\nceTemTick(15);return CE.tcd===0&&ceTempest(true)&&CE.tem.T===30&&CE.tcd===45\n"

cases['clean new saves without previous unlocks'] = "HERO={O:1};EMBS={egg:1,kFinal:1};titles={master:1};localStorage.setItem('kiroCleanNext','1');startNew('P');emberSync();return !F.egg&&!O.on&&!heroU('O')&&!titles.master&&!kfUnlocked()&&P.k===0"

cases['new game retains titles but resets forms'] = "HERO={O:1};EMBS={egg:1,kFinal:1};titles={master:1};F.shadow=true;save();startNew('P');emberSync();return !F.egg&&!O.on&&!heroU('O')&&!kfUnlocked()&&!!titles.master&&P.k===0&&!infU"

cases['NG+2 starts with the whole party (Nyxara too if unlocked) and preserves progression'] = 'ng=1;F.kgDone=1;F.shadow=F.father=true;P.k=1234;save();startNGP();dlg=null;keepNGPartyPresent();emberSync();return ng===2&&P.k===1234&&O.on&&G.on&&D.on&&(!!F.egg===!!EMBS.egg)'

cases['transformation Off never auto activates'] = "ascMode='off';ascSet=false;allyAtk=true;O.hf=0;O.c5=0;updHeroes(.1);return O.hf===0"

cases['manual Nyxara transformation exact durations'] = "F.emberAdult=F.emberCrown=F.egg=true;EMB={x:P.x,y:P.y};ascMode='off';ascSet=false;emCrownStart();emCrownTick(1);return EMT.hf===39&&EMT.c5===heroCdT()-1"

cases['final 3 acts persist and finish'] = "ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};F.n3={st:'done'};F.n2={st:'done'};a4Tick();trans=null;dlg=null;state='play';if(F.n4)return false;F.a4Go=1;a4Tick();dlg=null;state='play';F.n4.k=100;a4Tick();dlg=null;state='play';F.n4.k=250;a4Tick();dlg=null;state='play';for(let i=0;i<7;i++){a4Tick();const b=enemies.find(e=>e.boss===A4_TRIALS[i]&&!e.dead);if(!b)return false;b.dead=true;bossDown(b);save();startCont('P',loadSave('P'));state='play';dlg=null;if(F.n4.i!==i+1)return false}a4Tick();dlg=null;state='play';if(land!=='balloonroom'||!partyModeOn())return false;F.n4.k=10000;a4Tick();return !!titles.complete&&F.n4.done"

cases['mobile Crowned Tempest above Auto and Omni above Balance'] = "F.egg=F.emberAdult=true;emFormForce='crown';EMB={x:P.x,y:P.y,face:1,cd:99,puff:0};kfMode='off';hideAll();hud(.01);uiEmberUlt();const n=$('uE').getBoundingClientRect(),r=$('rel').getBoundingClientRect();return $('uErow').classList.contains('nyx-docked')&&!$('uE').hidden&&n.width>0&&(!r.width||Math.abs(n.top-r.top)<5)"

cases['fresh resets story and attack state'] = """
shAskS=true;HW.sent=true;N2.sent=4;N3.sent=7;KF.cd=5;KRB.count=3;partyTimer=3;
fresh();return !shAskS&&!HW.sent&&!N2.sent&&!N3.sent&&!KF.cd&&!KRB.count&&!partyTimer&&!dlg&&!cine
"""
cases['NG+ even replay restores full memory and original dialogue'] = """
ng=1;localStorage.setItem('kiroSeed','1');HERO={O:true,G:true,D:true};memSeen={};
return !memSkip()&&LL('cA1')===L.cA1
"""
cases['party toggle works after completion'] = """
ng=1;land='balloonroom';F.n4={st:'party',done:false};F.partyOn=false;titles.complete=true;
if(!partyModeOn())return false;F.n4.done=true;if(partyModeOn())return false;
F.partyOn=true;return partyModeOn()
"""
cases['Nyxara effects stop during Ultimate and cooldown continues'] = """
F.egg=F.emberAdult=F.emberCrown=true;EMB={x:P.x,y:P.y};EMT.hf=38;EMT.c5=58;
EMBS.kFinal=true;kfMode='on';CE.tem={t:20};CE.tcd=40;ceTemTick(1);emCrownTick(1);
return !CE.tem&&CE.tcd===39&&EMT.hf===0&&EMT.c5===57&&emPassOn()
"""
cases['Mastery phase thresholds and unique telegraphs'] = """
enemies=[];tele=[];const patterns={};
for(const id of ['god','memD','purged',...A4_TRIALS]){
 const b=spawnBoss(id,P.x+200,P.y);b.saT=0;let sig=[];
 for(const [fraction,phase]of [[1,1],[.6,2],[.25,3]]){
  b.hp=b.max*fraction;tele=[];if(!masteryBossCast(b)||b.masteryPhase!==phase||!tele.length)throw Error(id+' phase '+phase);
  if(tele.some(t=>!Number.isFinite(t.dmg)||t.t<=0||t.src!==b||!t.mastery))throw Error(id+' bad telegraph');
  sig.push(tele.map(t=>t.k).join(''));draw();
 }
 patterns[id]=sig.join('/');b.sil=8;if(masteryBossCast(b))throw Error('silence ignored');b.dead=true;
}
return new Set(Object.values(patterns)).size>=6
"""
cases['Mastery annular warnings safe center and cancellation'] = """
enemies=[];const b=spawnBoss('god',P.x,P.y+350);b.ab=100;b.cd=100;b.saT=0;
let impacts=0;hurtP=(n,src)=>{if(src===b)impacts++};
const make=(inner,r)=>({k:'a',x:P.x,y:P.y,inner,r,t:.01,T:1,dmg:1,src:b,c:'#fff6d8',mastery:true});
tele=[make(100,200)];auto=false;allyMode='off';update(.02);if(impacts)return false;
tele=[make(0,100)];update(.02);if(impacts!==1)return ['impact',impacts];
b.dead=true;tele=[make(0,100)];update(.02);return impacts===1&&!tele.some(t=>t.mastery)
"""
cases['Mastery Party formation movement and role-specific attack budget'] = """
titles.complete=true;F.partyOn=true;F.o=F.g=F.it=O.on=G.on=D.on=false;F.formation='guardian';auto=true;allyMode='auto';
enemies=Array.from({length:12},(_,i)=>({...e,id:500+i,x:P.x+30+i*9,y:P.y+20,hp:1e20,max:1e20,ch:[]}));
masteryFormationTick(.016);const b=partyPos(0),before={x:b.x,y:b.y};
F.formation='hunting';masteryFormationTick(.1);if(Math.hypot(b.x-before.x,b.y-before.y)>42.01)return false;
let hits=[];teamHit=(t,d,src)=>hits.push([t,d,src]);
for(const k of ['O','D','G','Q','C','F']){hits=[];if(!masteryPartyCast(k,b,enemies[0],500))return false;if(!nearEq(hits.reduce((a,h)=>a+h[1],0),500)||hits.some(h=>h[2]!==P))throw Error(k+' damage budget')}
hits=[];masteryPartyCast('E',b,enemies[0],500);for(let i=0;i<151;i++)masteryPartyFxTick(.01);
if(!nearEq(hits.reduce((a,h)=>a+h[1],0),500))return ['storm',hits.length,hits.reduce((a,h)=>a+h[1],0)];
draw();F.partyOn=false;masteryPartyFxTick(.01);return !masteryFx.length&&!masteryPulses.length
"""
cases['mobile Mastery Performance party render seven cached avatars'] = """
titles.complete=true;F.partyOn=true;F.o=F.g=F.it=O.on=G.on=D.on=false;F.egg=false;kcl=EMB=null;fxMode='low';fxLow=true;enemies=[];spawnEnemy(true);
masteryFormationTick(.016);
for(let i=0;i<partyExtra.length;i++){const b=partyPos(i);masteryPartySprite(partyExtra[i][0],b,75)}
if(masteryCache.size!==7)return ['cache size',masteryCache.size];
const keys=[...masteryCache.keys()];const first=masteryCache.get(keys[0]).cv;
masteryPartySprite('O',partyPos(0),75);
if(first!==masteryCache.get(keys[0]).cv)return false;
for(const v of masteryCache.values()){const d=v.cv.getContext('2d').getImageData(0,0,v.cv.width,v.cv.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;if(n<60)return 'empty avatar'}
draw();saveLooks();return masteryCache.size===0
"""
cases['Mastery story archive reads without replay callbacks and survives rebirth'] = """
const lines=[['Aurelith','A memory worth preserving.','#fff4b0'],['Kiro','Kyu!','#fff']];let callbacks=0;
dialog(lines,()=>callbacks++);nextDlg();nextDlg();if(callbacks!==1||!F.storyArchive?.length)return false;
dialog(lines);nextDlg();nextDlg();if(F.storyArchive.filter(a=>a.lines[0][1]===lines[0][1]).length!==1)return false;
pause(true);masteryArchiveOpen();if($('masteryArchive').hidden||!$('masteryArchiveText').textContent.includes('A memory worth preserving.'))return false;
$('masteryReplayStart').onclick();masteryArchivePortrait();$('masteryReplayNext').onclick();if(!$('masteryArchiveText').textContent.includes('Kyu!')||callbacks!==1)return false;
$('masteryArchiveClose').onclick();if(!$('masteryArchive').hidden||callbacks!==1)return false;
pause(false);F.father=F.shadow=true;save();startNGP();return ng===1&&F.storyArchive.some(a=>a.lines[0][1]===lines[0][1])&&callbacks===1
"""
cases['Mastery festival actual 10000 combat kills, checkpoint reload and NG+2'] = """
ng=0;F.p2=1;F.mem={cradle:5,kings:5,abyss:5,hearth:5};F.n4={a:11,st:'party',k:0,i:7};F.n3={st:'done'};F.n2={st:'done'};F.partyOn=false;setupLand('balloonroom',true,false);state='play';dlg=null;
const drain=()=>{while(dlg){skipDlg();nextDlg()}};
for(let batch=1;batch<=100;batch++){
 masteryBatching=true;
 for(let j=0;j<100;j++){enemies=[];const b=spawnAt(P.x+85,P.y,'slime',1);damage(b,b.max*1000,P,true);if(!b.dead)throw Error('kill '+batch+':'+j)}
 masteryBatching=false;if(masteryDirty){masteryDirty=false;save()}
 if(F.n4.k!==batch*100)throw Error('count '+F.n4.k);
 if(batch%10===0&&batch<100){masteryFestivalTick();if(F.n4.festival!==batch/10||!dlg)throw Error('festival '+batch);drain();save();startCont('P',loadSave('P'));dlg=null;state='play';if(F.n4.k!==batch*100||F.n4.festival!==batch/10)throw Error('checkpoint');masteryFestivalTick();if(dlg)throw Error('duplicate milestone')}
}
a4Tick();if(!F.n4.done||!titles.complete||!ngOK(loadSave('P')))return false;drain();save();const k=P.k;startNGP();return ng===1&&P.k===k&&!O.on&&!G.on&&!D.on&&!F.partyOn&&!!titles.complete;
"""
cases['Mastery particle pool and run transitions'] = """
enemies=[];parts=[];particlePool.length=0;burst(P.x,P.y,'#fff',20);const p=parts[0];for(const q of parts)q.t=.001;update(.02);if(!particlePool.includes(p))return false;
const n=particlePool.length;burst(P.x,P.y,'#fff',3);if(particlePool.length>=n)return false;
titles.complete=true;F.partyOn=true;masteryFormationTick(.01);masteryCache.set('x',{});masteryFx.push({});setupLand('sky',true,false);return !masteryActors.size&&!masteryCache.size&&!masteryFx.length&&!particlePool.length
"""
cases['mobile Mastery settings portrait and landscape bounds'] = """
titles.complete=true;F.partyOn=true;pause(true);const f=$('masteryFormationRow');const b=$('masteryFormationNext').getBoundingClientRect(),r=f.getBoundingClientRect();if(f.hidden||b.width<=0||b.right>r.right+2)return false;
$('masteryFormationNext').onclick();if(F.formation!=='hunting')return false;
return true
"""

cases['Party On has one leader and seven companions in both forms'] = """
titles.complete=true;F.partyOn=true;EMBS.kFinal=true;kfMode='off';
if(!partyModeOn()||ccLookForm('K')!=='transformed'||partyExtra.length!==7||partyExtra.some(p=>p[0]==='K'))return false;
kfMode='on';if(!kFinalOn()||!partyModeOn()||partyExtra.length!==7)return false;
kfMode='off';F.partyOn=false;return !partyModeOn()&&ccLookForm('K')!=='transformed'
"""
cases['Party On applies existing Nyxara Nimbus passive once without changing story flags'] = """
titles.complete=true;F.partyOn=true;F.egg=F.nimbus=F.emberAdult=false;EMH.rev=0;
if(!emPassOn()||!nimPassOn()||!nearEq(teamPB('atkB'),.25*(1+rawB('atkB')))||F.egg||F.nimbus)return false;
F.egg=F.emberAdult=F.nimbus=true;if(!nearEq(teamPB('atkB'),.25*(1+rawB('atkB'))))return false;
F.egg=F.emberAdult=F.nimbus=false;F.partyOn=false;return !emPassOn()&&!nimPassOn()&&teamPB('atkB')===0
"""
cases['Delete Continue after infinity starts at level 1 without a reload'] = """
P.k=INFC*2;F.shadow=true;EMBS.emberAdult=true;hudT=0;hud(.2);if(!infFlag||!infM())return false;
save();const stale=spawnAt(P.x+90,P.y,'slime',INFC*100);
showMenu();$('mLoad').onclick();$('mpErase').onclick();
if(loadSave('P')||!localStorage.getItem('kiroCleanNext'))return false;
$('mNew').onclick();
if(P.k!==0||infFlag||infM()||ng!==0||P.gear.some(Boolean)||O.on||G.on||D.on||EMBS.emberAdult||$('kills').textContent!=='Lv 1'||$('kcs').textContent!=='0 kills')return false;
if(loadSave('P').k!==0||localStorage.getItem('kiroCleanNext'))return false;
dlg=null;cine=null;state='play';damage(stale,stale.max*1000,P,true);hud(.2);
if(stale.dead||P.k!==0||infM()||$('kills').textContent!=='Lv 1')return false;
const first=spawnAt(P.x+90,P.y,'slime',1);damage(first,first.max*1000,P,true);
return first.dead&&P.k>=1&&P.k<10&&!infM()&&lvS(P.k)==='1'
"""
cases['Delete matching manual and Continue infinity save starts clean'] = """
P.k=INFC*2;F.shadow=true;save();localStorage.setItem(key('M'),JSON.stringify(saveObj()));hud(.2);if(!infFlag)return false;
showMenu();$('mLoad').onclick();$('mpDel').onclick();$('mpTxt').value='DELETE!';$('mpDel2').onclick();
if(loadSave('M')||loadSave('P'))return false;
$('mNew').onclick();return P.k===0&&!infM()&&$('kills').textContent==='Lv 1'&&loadSave('P').k===0
"""
cases['New Game with completed save retains titles only and infinity does not carry'] = """
P.k=INFC*2;F.shadow=true;HERO.O=true;titles.complete=true;save();hud(.2);if(!infFlag)return false;
showMenu();$('mNew').onclick();$('mpGo').onclick();
return P.k===0&&ng===0&&!infM()&&!O.on&&!G.on&&!D.on&&!HERO.O&&titles.complete&&$('kills').textContent==='Lv 1'
"""
cases['Infinity display stays in legitimate endgame and NG+ but not other saved slot'] = """
P.k=INFC*2;F.shadow=true;save();hud(.2);const s=loadSave('P');if(!infM()||slotInfo({land:'meadow',k:1000000}).includes('∞'))return false;
startNew('F');if(infM()||P.k!==0)return false;startCont('P',s);hud(.2);if(P.k!==s.k||!infM())return false;
startNGP();hud(.2);return ng===1&&P.k===s.k&&infM()
"""
cases['Invalid nonfinite save counters are repaired'] = """
const s=saveObj();s.k='Infinity';s.O.k='NaN';s.G.k=-9;s.D.k='17';
applySave(s);return P.k===0&&O.k===0&&G.k===0&&D.k===17&&!infM()&&lvS(P.k)==='1'
"""
cases['Party toggle colour state persists across pause and reload'] = """
titles.complete=true;F.partyOn=false;pause(true);const b=$('a4PartyToggle');
if(b.textContent!=='Off'||b.getAttribute('aria-pressed')!=='false')return false;
b.onclick();if(!F.partyOn||b.textContent!=='On'||b.getAttribute('aria-pressed')!=='true'||!loadSave('P').F.partyOn)return false;
pause(false);pause(true);if(b.getAttribute('aria-pressed')!=='true')return false;
startCont('P',loadSave('P'));pause(true);if(b.getAttribute('aria-pressed')!=='true')return false;
b.onclick();if(F.partyOn||b.getAttribute('aria-pressed')!=='false'||b.textContent!=='Off')return false;
$('msBtn').onclick();return loadSave('M').F.partyOn===false;
"""
cases['Kiro tail never spins when animation clock moves backwards'] = """
kwS=10000;kwN=10006;time=1;
for(let i=0;i<140;i++){time=1+i*.07;const a=kWig();if(!Number.isFinite(a)||Math.abs(a)>.075)return false}
time=.1;if(Math.abs(kWig())>.075)return false;
time=NaN;if(kWig()!==0)return false;
time=1;return Math.abs(kWig())<=.075
"""
cases['Pause showcase and cached party avatars preserve gameplay tail timing'] = """
time=.53;kwS=.2;kwN=5;azS=.1;azN=6;const before=[time,kwS,kwN,azS,azN].join(',');
drawShowcase();if([time,kwS,kwN,azS,azN].join(',')!==before)return false;
fxLow=true;fxMode='low';masteryCache.clear();masteryPartySprite('F',{x:P.x,y:P.y,face:1},75);
return [time,kwS,kwN,azS,azN].join(',')===before&&Math.abs(kWig())<=.075
"""
cases['Continue immediately resumes without showing deletion prompt'] = """
P.k=123;save();showMenu();$('mCont').onclick();
return state==='play'&&P.k===123&&$('startOv').hidden&&$('mPanel').hidden&&loadSave('P').k===123
"""
cases['New Game asks before replacing campaign and Back preserves saves'] = """
P.k=123;save();localStorage.setItem(key('M'),JSON.stringify(saveObj()));showMenu();$('mNew').onclick();
if(state!=='start'||$('mPanel').hidden||loadSave('P').k!==123)return false;
$('mpBack').onclick();if(state!=='start'||loadSave('P').k!==123)return false;
$('mNew').onclick();$('mpGo').onclick();
return P.k===0&&ng===0&&!infM()&&loadSave('P').k===0&&loadSave('M').k===123
"""
cases['New Game clean option deletes unlocks and preserves manual backup'] = """
P.k=INFC*2;F.shadow=true;HERO.O=true;titles.complete=true;save();localStorage.setItem(key('M'),JSON.stringify(saveObj()));
showMenu();$('mNew').onclick();$('mpClean').onclick();
return P.k===0&&!infM()&&!HERO.O&&!titles.complete&&loadSave('M').k===INFC*2&&loadSave('P').k===0
"""
cases['Load Saved Data displays Continue even without manual save'] = """
P.k=50;save();localStorage.removeItem(key('M'));showMenu();$('mLoad').onclick();
if(state!=='start'||$('mPanel').hidden||!$('mPanel').innerHTML.includes('Delete Continue Save'))return false;
$('mpErase').onclick();if(loadSave('P')||loadSave('M'))return false;
$('mpBack').onclick();$('mNew').onclick();return P.k===0&&loadSave('P').k===0&&!infM()
"""
cases['Keep unfinished game archives it without overwriting manual save'] = """
P.k=123;save();const s=loadSave('P');const manual={...s,k:999,F:{...s.F,rid:'manual',lineage:'manual'}};localStorage.setItem(key('M'),JSON.stringify(manual));
showMenu();$('mNew').onclick();$('mpGo').onclick();
if(P.k!==0||archivedSaves().length!==1||archivedSaves()[0].k!==123||loadSave('M').k!==999)return false;
showMenu();$('mLoad').onclick();if(!$('mPanel').innerHTML.includes('Archived Games'))return false;
$('mpArchiveLoad0').onclick();return P.k===123&&loadSave('P').k===123&&loadSave('M').k===999&&archivedSaves().length===2
"""
cases['Completed New Game archives all progress but retains only titles'] = """
P.k=2000;F.shadow=F.father=F.god=F.seneschalReached=true;F.o=F.g=F.it=true;F.pO=F.qO=F.pG=F.qG=F.pD=F.qD=true;F.vb=F.hb=8;F.demon=true;
HERO={O:1,G:1,D:1};EMBS={egg:1,emberAdult:1,emberCrown:1,nimbus:1,kFinal:1};titles={complete:1};petU=infU=true;localStorage.setItem('kiroSeed','1');save();showMenu();$('mNew').onclick();$('mpGo').onclick();
if(P.k!==0||ng!==0||O.on||G.on||D.on||F.egg||F.nimbus||infU||petU||F.pO||F.god||!titles.complete||heroU('O')||kfUnlocked()||seedU()||F.keptForms||archivedSaves()[0].k!==2000)return false;
if(ccLookForm('K')!=='sprout'||ccReach('K')!==0||!ccLock('K','transformed')||!ccLock('E','crown'))return false;
startCont('P',loadSave('P'));return ccReach('K')===0&&ccLookForm('K')==='sprout'&&!heroU('O')&&P.k===0&&!O.on&&!F.egg
"""
cases['Delete and start fresh does not archive or retain remembered forms'] = """
P.k=2000;F.shadow=F.god=true;HERO={O:1,G:1,D:1};EMBS={egg:1,kFinal:1};titles={complete:1};save();showMenu();$('mNew').onclick();$('mpClean').onclick();
return P.k===0&&!F.keptForms&&!titles.complete&&!heroU('O')&&!kfUnlocked()&&ccLookForm('K')==='sprout'&&archivedSaves().length===0
"""
cases['Archives are included in backups and can be deleted independently'] = """
P.k=77;save();if(!archiveSave(loadSave('P')))return false;const bk=backupObj();if(!bk.kiroArchivedSaves)return false;
localStorage.removeItem('kiroArchivedSaves');applyBackup(bk);if(archivedSaves()[0].k!==77)return false;
$('mLoad').onclick();$('mpArchiveDelete0').onclick();return archivedSaves().length===0&&loadSave('P').k===77
"""
cases['Archive storage failure leaves current game unchanged'] = """
P.k=51;save();showMenu();$('mNew').onclick();const old=writeArchives;writeArchives=()=>false;
try{$('mpGo').onclick();return state==='start'&&loadSave('P').k===51&&$('mpArchiveMsg').textContent.includes('Could not')}finally{writeArchives=old}
"""
cases['Legacy titles-only replay does not unlock forms in ordinary New Game'] = """
const s=saveObj();s.k=0;s.F={rid:'old-replay',lineage:'old-replay',seen:{},keptForms:{K:5,O:5,E:3,F:2}};s.profile={...s.profile,HERO:{O:1},EMBS:{egg:1,kFinal:1},titles:{complete:1},seed:true,armorU:false,infU:false,petU:false};startCont('P',s);
return P.k===0&&!infU&&!O.on&&!F.egg&&!heroU('O')&&!kfUnlocked()&&!seedU()&&!F.keptForms&&ccReach('K')===0&&ccLookForm('K')==='sprout'&&!!titles.complete
"""
cases['NG+1 keeps earned forms levels gear and titles; companions are found again'] = """
P.k=2000;O.k=301;G.k=302;D.k=303;O.shiny=G.shiny=D.shiny=true;F.shadow=F.father=F.god=true;F.vb=F.hb=8;F.demon=true;F.pO=F.qO=F.pG=F.qG=F.pD=F.qD=true;F.n4={done:true};HERO={O:1,G:1,D:1};EMBS={egg:1,emberAdult:1,nimbus:1,kFinal:1};titles={complete:1};localStorage.setItem('kiroSeed','1');save();
startNGP();dlg=null;keepNGPartyPresent();emberSync();
if(ng!==1||P.k!==2000||O.on||G.on||D.on||!titles.complete||!heroU('O')||!seedU()||!kfUnlocked()||!F.keptForms||!F.egg)return false;
startCont('P',loadSave('P'));return ng===1&&!O.on&&heroU('O')&&seedU()&&kfUnlocked()&&!!F.keptForms
"""
cases['NG+2 onward retains earned forms and starts with the whole party'] = """
ng=1;P.k=2000;F.shadow=F.father=F.god=F.seneschalReached=true;F.vb=F.hb=8;F.demon=true;F.pO=F.qO=F.pG=F.qG=F.pD=F.qD=true;HERO={O:1,G:1,D:1};EMBS={egg:1,emberAdult:1,emberCrown:1,nimbus:1,kFinal:1};localStorage.setItem('kiroSeed','1');save();
F.kgDone=1;save();startNGP();dlg=null;emberSync();if(ng!==2||P.k!==2000||!O.on||!G.on||!D.on||!F.egg||!heroU('O')||!kfUnlocked()||ccReach('K')!==5||ccLock('E','crown')||!F.keptForms)return false;
startCont('P',loadSave('P'));if(ng!==2||!O.on||!kfUnlocked())return false;
F.shadow=F.father=true;save();startNGP();return ng===3&&O.on&&G.on&&D.on&&ccReach('K')===5&&kfUnlocked()
"""
cases['Remembered Fusion and Trinity become usable on recruitment from NG+2'] = """
ng=2;F.keptForms={F:1,T:1};infU=armorU=false;O.on=G.on=D.on=false;if(fusionReady())return false;
O.on=G.on=D.on=true;F.o=F.g=F.it=true;if(!fusionReady()||infOn()||armorOn())return false;
toggleFuse();if(!fused)return false;unfuse(true);quickTmu();return tmu&&!infOn()
"""
cases['Mini quest HUD shows progress below main story and hides when finished'] = """
setupLand('hell',true,false);state='play';dlg=null;trans=null;P.x=P.y=C;F.fieldQ={cinder_approach:1};F.fieldKills={cinder_approach:4};
const main=objective();syncFieldJournal();const j=$('fieldJournal');
if(j.style.display!=='block'||!j.textContent.includes('Cinder Approach: clear creatures 4/12')||objective()!==main)return false;
F.fieldQ.cinder_approach=2;syncFieldJournal();if(!j.textContent.includes('find and defeat'))return false;
F.fieldQ.cinder_approach=3;syncFieldJournal();if(!j.textContent.includes('return to Rusk'))return false;
F.fieldQ.cinder_approach=4;syncFieldJournal();if(j.style.display!=='none')return false;
F.fieldQ.ashen_wastes=1;const z=ZONES.hell.find(z=>z.id==='ashen_wastes');P.x=C+z.x;P.y=C+z.y;F.fq2={ashen_wastes:{got:[1,0,0],t:20}};syncFieldJournal();if(!j.textContent.includes('waystones 1/3'))return false;
setupLand('meadow',true,false);return j.style.display==='none'
"""
cases['Field boss does not replace the main story quest'] = """
setupLand('dark',true,false);state='play';dlg=null;trans=null;F.book=F.g=true;enemies=[];const before=objective();
const z=ZONES.dark[0];spawnBoss(z.fieldBoss,P.x+120,P.y);return objective()===before&&before.includes('Slime King')
"""

cases['mobile Void dialogue portraits retain exact earned evolution even with heroes hidden'] = """
document.body.appendChild(dpc);dpc.style.cssText='display:block;width:244px;height:225px';
land='void';ascMode='off';ascSet=false;HERO={};ng=0;car=null;
F.o=F.g=F.it=true;const called=[];const sol0=drawSoltherion,az0=drawAzmodrath,vym0=drawVymorgath;
drawSoltherion=(f,o)=>{called.push(['sol',o.rank]);return sol0(f,o)};
drawAzmodrath=(...a)=>{called.push(['azm',a[6]]);return az0(...a)};
drawVymorgath=(f,o)=>{called.push(['vym',o.rank]);return vym0(f,o)};
for(let r=0;r<=4;r++){
 for(const [k,b] of Object.entries({O,G,D})){b.on=false;b.shiny=r>=1;F['p'+k]=r>=3;F['q'+k]=r>=4}
 F.vb=F.hb=r>=2?2:0;F.demon=r>=2;
 for(const [name,kind] of [['Aurelith','sol'],['Vaelzareth','azm'],['Dravoryn','vym']]){
  dlg={lines:[[name,'Test']],i:0};lastSpk=name;spkT=-1e5;called.length=0;drawPortrait();
  if(!called.some(a=>a[0]===kind&&a[1]===r))throw Error(name+' rank '+r+' '+JSON.stringify(called));
  const w=dpc.width,h=dpc.height,p=dpc.getContext('2d').getImageData(0,0,w,h).data;
  let solid=0;for(let j=0;j<w*h;j++)if(p[j*4+3]>200){solid++;if(j<w||j>=w*(h-1)||j%w===0||j%w===w-1)throw Error(name+' rank '+r+' clipped')}if(solid<300)throw Error(name+' empty');
 }
}
return true
"""
cases['NG+1 preserves only earned partial hero forms across reload'] = """
P.k=100;HERO={};EMBS={};infU=false;O.shiny=true;F.vb=2;F.demon=false;F.hb=0;F.pO=true;F.qO=false;F.pG=F.qG=F.pD=F.qD=false;
F.n4={done:true};save();startNGP();const join=()=>{O.on=G.on=D.on=true;restore(O,'O');restore(G,'G');restore(D,'D')};join();if(ng!==1||lvOf(O)!==4||lvOf(G)!==1||lvOf(D)!==1||heroU('O'))return false;
startCont('P',loadSave('P'));join();return lvOf(O)===4&&lvOf(G)===1&&lvOf(D)===1&&!heroU('O')
"""


cases['Aevyron narrates existing story but not named speech or game instructions'] = """
const narrative=[L.god[0],L.evil[0],L.ng3[0],ACTC.cA1[0].cap];
for(const line of narrative){const v=witnessLine(line);if(v[0]!==WITNESS||v[1]!==line[1]||line[0]!=='')return false}
for(const line of [['The Father','Come home.','#fff'],['A Voice','Listen.','#fff'],['','Defeat 50 creatures.','#fff'],['','Kiro reached Awakening IV: Fruited! New skill, Release.','#fff']])if(witnessLine(line)!==line)return false;
let called=0;dialog([L.god[0],['Kiro','Kyu!',SP],['','Defeat 50 creatures.',SP]],()=>called++);if($('dSpk').textContent!==WITNESS)return false;
nextDlg();if($('dSpk').textContent!=='Kiro')return false;
nextDlg();if($('dSpk').textContent!=='')return false;nextDlg();return called===1&&state==='play'
"""
cases['mobile Aevyron portrait renders and stays inside dialogue canvas'] = """
document.body.appendChild(dpc);dpc.style.cssText='display:block;width:244px;height:225px';
dialog([L.god[0]]);lastSpk=WITNESS;spkT=-1e5;
for(let i=0;i<4;i++){drawPortrait();const w=dpc.width,h=dpc.height,p=dpc.getContext('2d').getImageData(0,0,w,h).data;let solid=0;
for(let j=0;j<w*h;j++)if(p[4*j+3]>200){solid++;if(j<w||j>=w*(h-1)||j%w===0||j%w===w-1)throw Error('clipped')}
if(solid<300)throw Error('empty')}
return portraitKind(WITNESS)==='witness'
"""


cases['mobile Aevyron detailed portrait frames preserve canvas state and fit'] = """
document.body.appendChild(dpc);window.__port=true;
try{for(const [w,h] of [[244,225],[300,250],[180,160]]){
dpc.style.cssText='display:block;width:'+w+'px;height:'+h+'px;max-width:none;max-height:none';
for(let i=0;i<12;i++){time=i*.68;onCanvas(dpc,(W,H)=>{ctx.globalAlpha=.86;const a=ctx.globalAlpha,m=ctx.getTransform().toString();drawActor('witness',W/2,H*.66,H);if(Math.abs(ctx.globalAlpha-a)>.0001||ctx.getTransform().toString()!==m)throw Error('canvas state leaked')});
const W=dpc.width,H=dpc.height,p=dpc.getContext('2d').getImageData(0,0,W,H).data;let count=0;
for(let j=0;j<W*H;j++)if(p[j*4+3]>200){count++;if(j<W||j>=W*(H-1)||j%W===0||j%W===W-1)throw Error('clipped '+i)}
if(count<40)throw Error('empty')
}}}finally{window.__port=false}
return true
"""


cases['mobile Fusion All witness robe exclusive, animated, and canvas state safe'] = """
const cv=$('ccPrev');document.body.appendChild(cv);cv.style.cssText='display:block;width:320px;height:240px';
const old=fusionWitnessRobe,events=[];fusionWitnessRobe=(r,front)=>{events.push(front);const m=ctx.getTransform().toString(),a=ctx.globalAlpha;old(r,front);if(ctx.getTransform().toString()!==m||Math.abs(ctx.globalAlpha-a)>.001)throw Error('robe leaked canvas state')};
const hood=fusionWitnessHood;fusionWitnessHood=r=>{events.push('hood');const m=ctx.getTransform().toString(),a=ctx.globalAlpha;hood(r);if(ctx.getTransform().toString()!==m||Math.abs(ctx.globalAlpha-a)>.001)throw Error('hood leaked canvas state')};
const arm=bigArm,arms=[];bigArm=(...a)=>{arms.push(1);arm(...a)};
ccOpen=true;ccId='F';ccForm='summoned';drawCC();if(events.join()!=='false,true,hood'||arms.length!==6)return false;
events.length=0;ccId='K';ccForm='transformed';drawCC();if(events.length)return false;
ccId='F';ccForm='heart';drawCC();if(events.length)return false;
ccOpen=false;fused=false;const origSkin=skin;
for(const face of [-1,1])for(const moving of [0,1]){
 events.length=0;P.face=face;P.mv=moving;onCanvas(cv,(w,h)=>{ctx.translate(w/2,h*.56);drawHero()});if(events.length)return false;
 fused=true;for(let i=0;i<8;i++){events.length=0;time=i*.61;onCanvas(cv,(w,h)=>{ctx.translate(w/2,h*.56);ctx.scale(.8,.8);drawHero()});if(events.join()!=='false,true,hood'||skin!==origSkin||!fused)throw Error('fused robe missing')}
 fused=false;
}
events.length=0;cineActor('kiro',0,0,1,{form:'fusion-all'});return events.join()==='false,true,hood'&&skin===origSkin&&!fused&&!visualKFormOverride
"""


cases['Party On hooded Fusion companion retains all six arms and wings with either leader'] = """
titles.complete=true;F.partyOn=true;EMBS.kFinal=true;F.o=F.g=F.it=O.on=G.on=D.on=false;fused=false;
const originalArm=bigArm,oldWing=fuseWings,oldHood=fusionWitnessHood,oldRobe=fusionWitnessRobe;let arms=0,wings=0,hood=0,robes=0;
bigArm=(...a)=>{arms++;return originalArm(...a)};fuseWings=r=>{wings++;return oldWing(r)};fusionWitnessHood=r=>{hood++;return oldHood(r)};fusionWitnessRobe=(r,f)=>{robes++;return oldRobe(r,f)};
const origFace=P.face,origSkin=skin;
for(const mode of ['off','on']){
 kfMode=mode;if(!partyModeOn()||!!kFinalOn()!==(mode==='on'))return false;
 for(const face of [-1,1]){
  arms=wings=hood=robes=0;drawPartyAvatar('F',{x:0,y:0,face},75);
  if(arms!==6||wings!==1||hood!==1||robes!==2||fused||P.face!==origFace||skin!==origSkin||visualKFormOverride)throw Error(mode+' companion state '+[arms,wings,hood,robes]);
 }
 arms=wings=hood=robes=0;drawHero();if(hood||robes)throw Error(mode+' leader has Fusion robe');
 fxLow=true;fxMode='low';masteryCache.clear();masteryPartySprite('F',{x:P.x,y:P.y,face:1},75);
 const cv=[...masteryCache.values()][0].cv,buf=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;
 let solid=0;for(let j=0;j<cv.width*cv.height;j++)if(buf[j*4+3]>200){solid++;if(j<cv.width||j>=cv.width*(cv.height-1)||j%cv.width===0||j%cv.width===cv.width-1)throw Error('cached companion clipped')}
 if(solid<100||hood!==1||arms<6||fused) return false;
}
kfMode='off';F.partyOn=false;return !partyModeOn()&&!fused
"""

cases['Malformed gear and chest bonuses recover without invalid combat stats'] = """
const s=saveObj();s.ng='2';s.atkB='Infinity';s.defB=-10;s.spdB='0.5';s.hpB='NaN';s.penB=9;s.mvB=-.1;
s.gear=[{r:2,slot:0,def:12,hp:24,spd:.1},{r:999,hp:123},null,{r:1,def:'NaN',hp:-4,spd:'Infinity'},{}];
applySave(s);buildGear();return ng===2&&P.atkB===0&&P.defB===0&&nearEq(P.spdB,.6)&&P.hpB===0&&P.penB===.99&&P.mvB===0&&P.gear.length===4&&P.gear[0].def===12&&P.gear[1]===null&&Number.isFinite(pMax())&&Number.isFinite(pDmg())
"""
cases['Unusable save records are not offered as Continue'] = """
for(const v of ['[]','true','"bad"','{}','null']){localStorage.setItem(key('P'),v);if(loadSave('P')!==null)return false}
const s=saveObj();localStorage.setItem(key('P'),JSON.stringify(s));return loadSave('P').v===4
"""
cases['Host arms are campaign scoped and restored with archived progress'] = """
hostArmU=true;infU=true;localStorage.setItem('kiroHostArm','1');F.shadow=true;const old=saveObj();save();
startNew('P');if(hostArmU||localStorage.getItem('kiroHostArm')==='1')return false;
startCont('P',old);return hostArmU&&localStorage.getItem('kiroHostArm')==='1'
"""
cases['Manual save quota failure reports failure and leaves the old save'] = """
save();const before=localStorage.getItem(key('P')),owner=Object.hasOwn(localStorage,'setItem')?localStorage:Object.getPrototypeOf(localStorage),write=owner.setItem;let alerted='';
const orig=toast;toast=(m)=>{alerted=m};owner.setItem=function(k,v){if(k===key('M'))throw Error('quota');return write.call(this,k,v)};
try{$('msBtn').onclick();return !loadSave('M')&&/could not|failed/i.test(alerted)&&localStorage.getItem(key('P'))===before}finally{owner.setItem=write;toast=orig}
"""
cases['Delayed effects cannot cross a map reload or a campaign reset'] = """
const old=window.setTimeout,pending=[];window.setTimeout=fn=>{pending.push(fn);return pending.length};let hits=0;
try{
 worldLater(()=>hits++,1);setupLand('meadow',true,false);pending.splice(0).forEach(f=>f());if(hits)return false;
 worldLater(()=>hits++,1);pending.splice(0).forEach(f=>f());if(hits!==1)return false;
 worldLater(()=>hits++,1);fresh();pending.splice(0).forEach(f=>f());if(hits!==1)return false;
 worldLater(()=>hits++,1);state='start';pending.splice(0).forEach(f=>f());return hits===1;
}finally{window.setTimeout=old}
"""
cases['New campaign clears input, projectile and encounter state'] = """
keys.KeyJ=true;joy.id=3;joy.vx=1;allyWin=9;scythes=[{t:5}];zeusN=4;mirage={t:3};mirageCd=0;UH.busy=1;UH.tk={k:'O'};N3R.t=0;
fresh();return !keys.KeyJ&&joy.id===null&&joy.vx===0&&allyWin===0&&scythes.length===0&&zeusN===0&&!mirage&&mirageCd===8&&!UH.busy&&!UH.tk&&N3R.t===2
"""
cases['World changes clear old attack positions but retain cooldowns and party'] = """
scythes=[{t:5}];zeusN=4;zeusT=1;CE.tem={t:30};CE.tcd=32;CE.dfb=[{}];CE.whirls=[{}];KF.pul=[{}];KF.cd=5;emFx=[{}];
titles.complete=true;F.partyOn=true;setupLand('sky',true,false);
return !scythes.length&&!zeusN&&!zeusT&&!CE.tem&&!CE.dfb.length&&!CE.whirls.length&&!KF.pul.length&&CE.tcd===32&&KF.cd===5&&!emFx.length&&partyModeOn()
"""


cases['Old boss delayed projectiles and meteor damage cannot reach another world'] = """
const old=window.setTimeout,pending=[];window.setTimeout=fn=>{pending.push(fn);return pending.length};
try{
 const b=spawnBoss('father',P.x+100,P.y);fatherAbility(b,'hand',false);
 const sh=spawnBoss('shadow',P.x+100,P.y);doomHit(sh,true);
 setupLand('meadow',true,false);const hp=P.hp,enemyHP=b.hp;pending.splice(0).forEach(f=>f());hurtP(100,b);damage(b,100,P);
 return b.hp===enemyHP&&P.hp===hp&&!eshots.length&&!P.frz;
}finally{window.setTimeout=old}
"""
cases['Manual load protects current campaign and clears previous clean marker'] = """
P.k=31;save();const s=loadSave('P');localStorage.setItem(key('M'),JSON.stringify(s));fresh();P.k=73;state='play';save();localStorage.setItem('kiroCleanNext','1');
showMenu();$('mLoad').onclick();$('mpLoad').onclick();if(state!=='start')return false;
$('mpLoad').onclick();return P.k===31&&!localStorage.getItem('kiroCleanNext')&&archivedSaves().some(a=>a.k===73)
"""
cases['Invalid land, profile and pending reunion save recover'] = """
const s=saveObj();s.land='__proto__';s.F.seen='bad';s.F.uhQ=1;s.profile.skinsU='bad';s.profile.HERO=null;s.profile.EMBS=[];s.profile.memSeen=9;
startCont('P',s);return land==='meadow'&&skin==='base'&&skinsU.includes('base')&&saveRecord(HERO)&&saveRecord(EMBS)&&saveRecord(F.seen)&&F.uhQ===0
"""
cases['NG NG+ NG+2 and Party On active combat across major worlds'] = """
const maps=Object.keys(LANDS);
for(const mode of ['NG','NG+','NG+2','party','ultimate'])for(const l of maps){
 if(l.startsWith('heart')||l==='balloonroom'){if(mode!=='ultimate'&&mode!=='party')continue}
 fresh();ng=mode==='NG'?0:mode==='NG+2'?2:1;slot='P';state='play';dlg=null;cine=null;trans=null;
 P.k=ng?2400:25;F.o=F.g=F.it=O.on=G.on=D.on=ng===1;
 titles={};HERO={};EMBS={};infU=armorU=false;ascMode='off';ascSet=false;kfMode='off';auto=true;allyMode='mine';
 if(mode==='party'||mode==='ultimate'){titles.complete=true;F.partyOn=true;EMBS.kFinal=true;kfMode=mode==='ultimate'?'on':'off'}
 if(l==='hearttrial'||l==='heartmirror')F.n4={a:l==='hearttrial'?9:10,st:'hunt',k:0,i:0};
 if(l==='heartarena')F.n4={a:11,st:'trial',k:0,i:0};
 if(l==='balloonroom')F.n4={a:11,st:'party',k:0,i:0};
 try{setupLand(l,true,false)}catch(e){throw Error(mode+' '+l+' setup '+e.message)}for(let i=0;i<10;i++){
  if(state==='play')update(.05);if(i%5===0)draw();
  if(!Number.isFinite(P.x)||!Number.isFinite(P.y)||!Number.isFinite(P.hp)||!Number.isFinite(pMax()))throw Error(mode+' '+l+' invalid player');
  if(enemies.some(e=>!e.dead&&(!Number.isFinite(e.x)||!Number.isFinite(e.y)||!Number.isFinite(e.hp))))throw Error(mode+' '+l+' invalid enemy');
 }
}
return true
"""


cases['First run cannot skip to New Game+ before the Celebration Garden; NG+1 needs the narrator'] = """
localStorage.removeItem('kiroKagami');ng=0;F.father=F.shadow=F.ngU=true;save();if(ngOK(loadSave('P'))||setNgpChoices(false))return false;
F.n4={a:11,st:'party',done:true,k:10000};save();if(!ngOK(loadSave('P'))||!setNgpChoices(false))return false;
ng=1;delete F.n4;save();if(ngOK(loadSave('P')))return false;F.kgDone=1;save();if(!ngOK(loadSave('P')))return false;
ng=2;delete F.kgDone;save();return ngOK(loadSave('P'))
"""


cases['Nyxara burns keep ticking during Fusion All'] = """
toggleFuse();emDmgCtx=true;addDot(e,100,P,3,1);emDmgCtx=false;const d=e.dots[e.dots.length-1],hp=e.hp;
partyEffectHit(d,()=>damage(e,d.a,d.src,true));return fused&&d.nyxara&&e.hp<hp
"""

cases['Failed autosave retains old progress and warns once until storage recovers'] = """
P.k=15;if(!save())return false;const owner=Object.hasOwn(localStorage,'setItem')?localStorage:Object.getPrototypeOf(localStorage),old=owner.setItem,show=toast;
let warnings=0;toast=m=>{if(/could not be saved/i.test(m))warnings++};
owner.setItem=function(k,v){if(k===key('P'))throw Error('quota');return old.call(this,k,v)};
try{P.k=31;if(save()!==false||save()!==false||warnings!==1||loadSave('P').k!==15)return false}finally{owner.setItem=old;toast=show}
return save()===true&&loadSave('P').k===31&&saveErrorAt===0
"""

cases['First run goes straight on into Act II after the egg hatches'] = r"""
const drain=()=>{for(let i=0;i<60&&dlg;i++){skipDlg();nextDlg()}};
ng=0;Object.assign(F,{shadow:true,father:true,god:true,o:true,g:true,it:true,mem:{cradle:5,kings:5,abyss:5,hearth:5}});O.on=G.on=D.on=true;
setupLand('unified',true,false);state='play';dlg=trans=null;enemies=[];
F.egg=1;p2Begin();if(!F.p2||!dlg||!petHave()||!oddS())return ['bridge',F.p2,!!dlg,petHave()];drain();
for(let i=0;i<20&&!F.emberCloak;i++){state='play';trans=null;update(.05);drain()}
if(!F.emberCloak)return ['cloak'];
for(let i=0;i<400&&land!=='hell';i++){if(!trans)state='play';update(.05);drain()}
if(land!=='hell')return ['hell',land,F.p2HT,bigFight(),state,!!trans,typeof cine!=='undefined'&&!!cine,oddS(),F.emberAct];
for(let i=0;i<40&&!F.emberAct;i++){state='play';trans=null;update(.05);drain()}
const ok1=!!F.emberAct;
const s=saveObj();const r1=runDoneS(0,s.F);
return ok1&&land==='hell'&&!r1&&ng===0;

"""
cases['NG+1 tells the narrator story and unlocks Unbound Storm after The Last Room'] = r"""
const drain=()=>{for(let i=0;i<60&&dlg;i++){skipDlg();nextDlg()}};
localStorage.setItem('kiroHotb','1');localStorage.removeItem('kiroKagami');localStorage.removeItem('kiroUbU');ng=1;delete F.kgH1;delete F.kgL;delete F.kgIds;
const out={};out.ub0=ubUnlocked();out.intro=narratorIntro(1).some(l=>/I'm talking to you/.test(l[1]));
const ids=Object.keys(BOSS).filter(k=>!['host','father','shadow'].includes(k));let n=0;
const kill=id=>{let b;try{b=spawnBoss(id,P.x+200,P.y)}catch(e){return false}if(!b)return false;b.dead=true;bossDown(b);enemies=enemies.filter(q=>q!==b);drain();return true};
kfSet('off');
let i=0;while(!F.kgL&&i<ids.length){kill(ids[i]);i++}
out.h1=!!F.kgH1;out.kgL=!!F.kgL;out.at=i;out.kgOn=kgOn();
EMBS.kFinal=1;kfSet('on');state='play';
while(!F.kgDoor&&i<ids.length){kill(ids[i]);i++;const d=document.getElementById('kgDoor');if(d)d.remove();state='play';dlg=null}
out.door=!!F.kgDoor;out.letters=Object.keys(F.kgIds||{}).length;
const d=document.getElementById('kgDoor');if(d)d.remove();state='play';dlg=null;
localStorage.setItem('kiroKagami','1');kgEnding();drain();
for(let j=0;j<10;j++){state='play';update(.05);if(dlg){out.after=dlg.lines.some(l=>/The band holds/.test(l[1]));drain()}}
out.done=!!F.kgDone;out.ub1=ubUnlocked();out.ngok=ngOK(loadSave('P'));
return !out.ub0&&out.intro&&out.h1&&out.kgL&&out.kgOn&&out.door&&out.letters===9&&out.after&&out.done&&!out.ub1&&out.ngok;

"""

failed = []
cases['Chronicle Book I plays through Meadow and Sky'] = "\nwindow.__chrTest=true;state='start';startNew('P');cine=null;state='play';dlgQ.length=0;dlg=null;\nconst fin=()=>{let g=0;while((dlg||dlgQ.length)&&g++<60){if(!dlg){const [l,c]=dlgQ.shift();dialog(l,c);continue}dlg.i=dlg.lines.length-1;dlg.n=dlg.full.length;nextDlg()}state='play'};\nconst tk=(n,dt)=>{for(let i=0;i<(n||1);i++){P.sgInv=99;P.hp=pMax();updGate(dt||.016)}};\nconst auto=()=>{const i0=F.chr.i;for(let g=0;g<60&&F.chr.i===i0;g++){tk();fin();const q=chrQ();if(!q){tk();fin();continue}\n  if(q.t==='talk'){const np=chrNpcPos(q.who);P.x=np.x;P.y=np.y}\n  else if(q.t==='go'||q.t==='hold'){const p=chrPt(q.at);P.x=p.x;P.y=p.y;if(q.t==='hold'){tk();fin();for(let k=0;k<q.s+2;k++)tk(1,1)}}\n  else if(q.t==='kill'){P.k+=q.n}\n  else if(q.t==='get'){tk();for(const it of CHR.items.filter(i=>i.q==='m'&&!i.got)){P.x=it.x;P.y=it.y;tk()}}\n  else if(q.t==='boss'){const p=chrPt(q.at);P.x=p.x;P.y=p.y+250;tk();fin();tk();const b=enemies.find(e=>e.boss===q.id&&!e.dead);if(b){b.dead=true;b.hp=0;bossDown(b)}}\n  tk();fin()}return F.chr.i};\n\nif(!chrOn()||F.chr.i!==0)return false;auto();if(F.chr.i!==1||!trans||trans.to!=='sky')return false;\ntrans=null;setupLand('sky',false,true);state='play';F.st=0;tk();fin();if(chrCur().id!=='c2'||!chrActive())return false;\nauto();F.st=60;progress();fin();if(!F.key)return false;P.x=LM.sky.x;P.y=LM.sky.y;progress();fin();if(!F.o||chrCur().id!=='c3')return false;\nauto();F.st=60;progress();fin();const an=enemies.find(e=>e.boss==='angel');if(!an)return false;an.dead=true;an.hp=0;bossDown(an);fin();\nif(F.chr.pend!=='dark'||gate)return false;progress();tk();fin();auto();chrJournal();\nreturn F.chr.i===4&&trans&&trans.to==='dark'&&F.chr.log.join()==='c1,c2,c3,c4'&&!!document.getElementById('kbgOv')\n"
cases['Chronicle Book II plays through Dark Land and Blossom'] = "\nwindow.__chrTest=true;state='start';startNew('P');cine=null;state='play';dlgQ.length=0;dlg=null;\nconst fin=()=>{let g=0;while((dlg||dlgQ.length)&&g++<60){if(!dlg){const [l,c]=dlgQ.shift();dialog(l,c);continue}dlg.i=dlg.lines.length-1;dlg.n=dlg.full.length;nextDlg()}state='play'};\nconst tk=(n,dt)=>{for(let i=0;i<(n||1);i++){P.sgInv=99;P.hp=pMax();updGate(dt||.016)}};\nconst auto=()=>{const i0=F.chr.i;for(let g=0;g<60&&F.chr.i===i0;g++){tk();fin();const q=chrQ();if(!q){tk();fin();continue}\n  if(q.t==='talk'){const np=chrNpcPos(q.who);P.x=np.x;P.y=np.y}\n  else if(q.t==='go'||q.t==='hold'){const p=chrPt(q.at);P.x=p.x;P.y=p.y;if(q.t==='hold'){tk();fin();for(let k=0;k<q.s+2;k++)tk(1,1)}}\n  else if(q.t==='kill'){P.k+=q.n}\n  else if(q.t==='get'){tk();for(const it of CHR.items.filter(i=>i.q==='m'&&!i.got)){P.x=it.x;P.y=it.y;tk()}}\n  else if(q.t==='boss'){const p=chrPt(q.at);P.x=p.x;P.y=p.y+250;tk();fin();tk();const b=enemies.find(e=>e.boss===q.id&&!e.dead);if(b){b.dead=true;b.hp=0;bossDown(b)}}\n  tk();fin()}return F.chr.i};\n\nF.chr.i=4;F.o=true;O.on=true;F.key=true;F.angel=true;F.chr.log=['c1','c2','c3','c4'];setupLand('dark',false,true);state='play';F.st=0;tk();fin();\nif(chrCur().id!=='c5'||!chrActive())return false;auto();F.st=60;progress();fin();if(!F.book)return false;\nP.x=LM.dark.x;P.y=LM.dark.y+70;progress();fin();if(!F.g)return false;auto();F.st=60;progress();fin();\nconst sk=enemies.find(e=>e.boss==='slimeking');if(!sk)return false;sk.dead=true;sk.hp=0;bossDown(sk);fin();if(F.chr.pend!=='blossom')return false;\nprogress();tk();fin();auto();if(!trans||trans.to!=='blossom')return false;trans=null;setupLand('blossom',false,true);state='play';F.st=0;tk();fin();\nauto();F.st=60;P.x=LM.spring.x;P.y=LM.spring.y;progress();fin();if(!F.water||F.chr.pend!=='hell')return false;progress();tk();fin();auto();\nreturn F.chr.i===9&&trans&&trans.to==='hell'\n"
cases['Chronicle Book III plays through Hell Land'] = "\nwindow.__chrTest=true;state='start';startNew('P');cine=null;state='play';dlgQ.length=0;dlg=null;\nconst fin=()=>{let g=0;while((dlg||dlgQ.length)&&g++<60){if(!dlg){const [l,c]=dlgQ.shift();dialog(l,c);continue}dlg.i=dlg.lines.length-1;dlg.n=dlg.full.length;nextDlg()}state='play'};\nconst tk=(n,dt)=>{for(let i=0;i<(n||1);i++){P.sgInv=99;P.hp=pMax();updGate(dt||.016)}};\nconst auto=()=>{const i0=F.chr.i;for(let g=0;g<60&&F.chr.i===i0;g++){tk();fin();const q=chrQ();if(!q){tk();fin();continue}\n  if(q.t==='talk'){const np=chrNpcPos(q.who);P.x=np.x;P.y=np.y}\n  else if(q.t==='go'||q.t==='hold'){const p=chrPt(q.at);P.x=p.x;P.y=p.y;if(q.t==='hold'){tk();fin();for(let k=0;k<q.s+2;k++)tk(1,1)}}\n  else if(q.t==='kill'){P.k+=q.n}\n  else if(q.t==='get'){tk();for(const it of CHR.items.filter(i=>i.q==='m'&&!i.got)){P.x=it.x;P.y=it.y;tk()}}\n  else if(q.t==='boss'){const p=chrPt(q.at);P.x=p.x;P.y=p.y+250;tk();fin();tk();const b=enemies.find(e=>e.boss===q.id&&!e.dead);if(b){b.dead=true;b.hp=0;bossDown(b)}}\n  tk();fin()}return F.chr.i};\n\n\nF.chr.i=9;F.o=F.g=O.on=G.on=F.key=F.angel=F.book=F.slime=F.water=true;setupLand('hell',false,true);state='play';F.st=0;tk();fin();\nif(chrCur().id!=='c10'||!chrActive())return false;auto();progress();fin();if(!F.wd||chrCur().id!=='c11')return false;auto();\nP.x=LM.throne.x;P.y=LM.throne.y+300;progress();fin();const dm=enemies.find(e=>e.boss==='demon');if(!dm)return false;dm.dead=true;dm.hp=0;bossDown(dm);fin();\ntk();fin();auto();return F.chr.i===12&&trans&&trans.to==='blossom'\n"
cases['Chronicle Book IV plays through the Void and the memories'] = "\nwindow.__chrTest=true;state='start';startNew('P');cine=null;state='play';dlgQ.length=0;dlg=null;\nconst fin=()=>{let g=0;while((dlg||dlgQ.length)&&g++<60){if(!dlg){const [l,c]=dlgQ.shift();dialog(l,c);continue}dlg.i=dlg.lines.length-1;dlg.n=dlg.full.length;nextDlg()}state='play'};\nconst tk=(n,dt)=>{for(let i=0;i<(n||1);i++){P.sgInv=99;P.hp=pMax();updGate(dt||.016)}};\nconst auto=()=>{const i0=F.chr.i;for(let g=0;g<60&&F.chr.i===i0;g++){tk();fin();const q=chrQ();if(!q){tk();fin();continue}\n  if(q.t==='talk'){const np=chrNpcPos(q.who);P.x=np.x;P.y=np.y}\n  else if(q.t==='go'||q.t==='hold'){const p=chrPt(q.at);P.x=p.x;P.y=p.y;if(q.t==='hold'){tk();fin();for(let k=0;k<q.s+2;k++)tk(1,1)}}\n  else if(q.t==='kill'){P.k+=q.n}\n  else if(q.t==='get'){tk();for(const it of CHR.items.filter(i=>i.q==='m'&&!i.got)){P.x=it.x;P.y=it.y;tk()}}\n  else if(q.t==='boss'){const p=chrPt(q.at);P.x=p.x;P.y=p.y+250;tk();fin();tk();const b=enemies.find(e=>e.boss===q.id&&!e.dead);if(b){b.dead=true;b.hp=0;bossDown(b)}}\n  tk();fin()}return F.chr.i};\n\nconst go=(l)=>{trans=null;gate=null;setupLand(l,false,true);state='play';cine=null;F.st=0;tk();fin();progress();fin();tk();fin()};\n\nF.chr.i=12;Object.assign(F,{o:1,g:1,it:1,key:1,angel:1,book:1,slime:1,water:1,wd:1,demon:1});O.on=G.on=D.on=true;\ngo('blossom');if(chrCur().id!=='c13'||!chrActive())return false;auto();go('void');if(chrCur().id!=='c14'||!chrActive())return false;auto();\nF.god=true;F.mem={cradle:3};go('cradle');if(chrCur().id!=='c15')return false;auto();F.mem.cradle=5;goLand('kings');if(F.chr.pend!=='kings'||gate)return false;tk();fin();tk();fin();\nif(!trans||trans.to!=='sky')return false;go('sky');if(chrCur().id!=='c17'||!chrNpcPos('Cirra'))return false;auto();if(!trans||trans.to!=='kings')return false;\nF.mem.kings=3;go('kings');F.mem.kings=3;tk();fin();auto();F.mem.kings=5;F.mem.abyss=3;go('abyss');F.mem.abyss=3;tk();fin();auto();\nF.mem.abyss=5;F.mem.hearth=1;go('hearth');F.mem.hearth=1;tk();fin();auto();F.mem.hearth=5;F.father=true;F.shadow=true;go('origin');goLand('unified');tk();fin();auto();\nreturn F.chr.i===21&&trans&&trans.to==='unified'\n"
cases['Chronicle Book V hatches Nyxara and ends at the Measuring Willow'] = "\nwindow.__chrTest=true;state='start';startNew('P');cine=null;state='play';dlgQ.length=0;dlg=null;\nconst fin=()=>{let g=0;while((dlg||dlgQ.length)&&g++<60){if(!dlg){const [l,c]=dlgQ.shift();dialog(l,c);continue}dlg.i=dlg.lines.length-1;dlg.n=dlg.full.length;nextDlg()}state='play'};\nconst tk=(n,dt)=>{for(let i=0;i<(n||1);i++){P.sgInv=99;P.hp=pMax();updGate(dt||.016)}};\nconst auto=()=>{const i0=F.chr.i;for(let g=0;g<60&&F.chr.i===i0;g++){tk();fin();const q=chrQ();if(!q){tk();fin();continue}\n  if(q.t==='talk'){const np=chrNpcPos(q.who);P.x=np.x;P.y=np.y}\n  else if(q.t==='go'||q.t==='hold'){const p=chrPt(q.at);P.x=p.x;P.y=p.y;if(q.t==='hold'){tk();fin();for(let k=0;k<q.s+2;k++)tk(1,1)}}\n  else if(q.t==='kill'){P.k+=q.n}\n  else if(q.t==='get'){tk();for(const it of CHR.items.filter(i=>i.q==='m'&&!i.got)){P.x=it.x;P.y=it.y;tk()}}\n  else if(q.t==='boss'){const p=chrPt(q.at);P.x=p.x;P.y=p.y+250;tk();fin();tk();const b=enemies.find(e=>e.boss===q.id&&!e.dead);if(b){b.dead=true;b.hp=0;bossDown(b)}}\n  tk();fin()}return F.chr.i};\n\n\nconst go=(l)=>{trans=null;gate=null;setupLand(l,false,true);state='play';cine=null;F.st=0;tk();fin();progress();fin();tk();fin()};\nF.chr.i=21;Object.assign(F,{o:1,g:1,it:1,key:1,angel:1,book:1,slime:1,water:1,wd:1,demon:1,god:1,father:1,shadow:1,mem:{cradle:5,kings:5,abyss:5,hearth:5}});O.on=G.on=D.on=true;\ngo('unified');F.uK=1000;window.__eggPend=0;update(.016);fin();if(chrCur().id!=='c22'||!chrActive()||F.egg)return false;\nauto();if(F.egg!==1||window.__eggPend)return false;tk();fin();auto();if(F.chr.i!==23)return false;\nF.n4={done:true};tk();fin();if(chrCur().id!=='c24')return false;auto();tk();fin();if(!trans||trans.to!=='meadow')return false;go('meadow');if(chrCur().id!=='c25')return false;auto();\nF.st=99;progress();return F.chr.i===26&&!gate\n"
cases['Chronicle Book V plays the Hollow chapter at Ashgrim\'s grave'] = "\nwindow.__chrTest=true;state='start';startNew('P');cine=null;state='play';dlgQ.length=0;dlg=null;\nconst fin=()=>{let g=0;while((dlg||dlgQ.length)&&g++<60){if(!dlg){const [l,c]=dlgQ.shift();dialog(l,c);continue}dlg.i=dlg.lines.length-1;dlg.n=dlg.full.length;nextDlg()}state='play'};\nconst tk=(n,dt)=>{for(let i=0;i<(n||1);i++){P.sgInv=99;P.hp=pMax();updGate(dt||.016)}};\nconst go=(l)=>{trans=null;gate=null;setupLand(l,false,true);state='play';cine=null;F.st=0;tk();fin();progress();fin();tk();fin()};\nconst i=CHR_CH.findIndex(c=>c.id==='c23b');F.chr.i=i;\nif(chrCur().id!=='c23b')return false;\ngo('unified');if(chrActive())return false;\nconst seen=[];const od=dialog;dialog=function(l,c){try{seen.push(JSON.stringify(l))}catch(e){}return od.apply(this,arguments)};\ngo('hollow');for(let k=0;k<20;k++){tk();fin()}\ndialog=od;\nF.emberAdult=0;return F.chr.i===i+1&&chrCur().id==='c24'&&seen.some(s=>s.indexOf('old teacher')>=0)\n"
cases['Chronicle stays off for automated runs unless asked'] = "\nstate='start';startNew('P');return !chrOn()&&F.chr&&F.chr.i===0&&objective().indexOf('Ch ')!==0\n"

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for orientation in ['mobile portrait','mobile landscape']:
        cases['Fusion touch '+orientation] = 'hideAll();hud(.01);return true'
        cases['Ultimate buttons fit '+orientation] = cases['Ultimate buttons fit']
        cases['mobile Crowned control layout '+orientation] = cases['mobile Crowned Tempest above Auto and Omni above Balance']
    for name, code in cases.items():
        page = browser.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True) if "mobile" in name else browser.new_page()
        if "landscape" in name:
            page.set_viewport_size({"width": 844, "height": 390})
        errors = []
        page.on("dialog", lambda dialog: dialog.accept())
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        page.route("**/*", lambda r: r.fulfill(body=html, content_type="text/html")
                   if r.request.is_navigation_request() else r.fulfill(status=204))
        page.add_init_script("window.requestAnimationFrame=()=>0")
        page.goto("http://game.test/")
        try:
            result = page.evaluate("code=>window.scenario(code)", "(()=>{" + setup + code + "})()")
            if name.startswith("Fusion touch"):
                def center(selector):
                    box = page.evaluate("s=>document.querySelector(s).getBoundingClientRect().toJSON()", selector)
                    return box["x"] + box["width"]/2, box["y"] + box["height"]/2

                def check(expr):
                    if not page.evaluate("code=>window.scenario(code)", expr):
                        raise AssertionError(expr)

                split = center("#fuse")
                page.touchscreen.tap(*split)
                check("hud(.01);fused && $('fuseTxt').textContent==='Split'")
                if any(abs(a-b)>2 for a,b in zip(split,center("#fuse"))):  # pressed buttons move 2 CSS pixels
                    raise AssertionError((split,center("#fuse")))
                page.touchscreen.tap(*center("#omnipresenceButton"))
                check("fused && P.omniUses===4")
                pos = page.evaluate("window.scenario('[P.x,P.y]')")
                page.touchscreen.tap(*split)
                check("!fused && P.omniUses===4 && O.on && G.on && D.on")
                if pos != page.evaluate("window.scenario('[P.x,P.y]')"):
                    raise AssertionError("Split teleported Kiro")
            if result is not True:
                errors.append(str(result))
        except Exception as exc:
            errors.append(str(exc))
        print(name, errors[:2] or "PASS")
        if errors:
            failed.append(name)
        page.close()
    browser.close()
if failed:
    raise SystemExit(failed)
