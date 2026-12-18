const assert=require('node:assert/strict'), fs=require('node:fs'),vm=require('node:vm');
const path=require('node:path');
const files=process.argv.slice(2);if(!files.length)files.push(path.resolve(__dirname,'../index.html'));
let passed=0;
const line=(s,needle)=>{const start=s.indexOf(needle);assert(start>=0,needle);return s.slice(start,s.indexOf('\n',start))};
const section=(s,a,b)=>{const start=s.indexOf(a),end=s.indexOf(b,start+1);assert(start>=0&&end>start,[a,b].join(' '));return s.slice(start,end)};
function scenario(name,fn){fn();passed++;console.log('PASS',name)}
function storage(initial={},fail){const data=new Map(Object.entries(initial));return {data,getItem:k=>data.get(k)??null,setItem(k,v){if(fail?.(k,v))throw Error('QuotaExceededError');data.set(k,String(v))},removeItem:k=>data.delete(k)}}
for(const rep of files){
 const s=fs.readFileSync(rep,'utf8');
 const ctx=(extra={})=>{const c=vm.createContext(extra);return [c,(code)=>vm.runInContext(code,c)]};
 console.log('\n'+rep);
 scenario('all embedded JavaScript parses',()=>{let n=0;for(const m of s.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)){if(m[1].trim()){new vm.Script(m[1]);n++}}assert(n>=1)});
 const status={style:{}},menu={},pauseEl={hidden:true},ui={pauseSaveStatus:status,menuBtn:menu,pauseOv:pauseEl};
 let bad=false,cloud=0,exits=0,resets=0;
 const st=storage({sparkitSlotP:'old'},(k,v)=>bad&&k==='sparkitSlotP');
 const [saveC,runSave]=ctx({$:id=>ui[id],state:'pause',P:{},slot:'P',key:s=>'sparkitSlot'+s,saveObj:()=>({k:42}),localStorage:st,cloudPush:()=>cloud++,toast:()=>{},resetCombatInput:()=>resets++,showMenu:()=>exits++,msRefresh:()=>{},buildOpts:()=>{},performance:{now:()=>1},prev:0});
 runSave('let saveErrorAt=0;'+line(s,'function indicateSave(')+'\n'+line(s,'function save(){'));
 // The menu click is extracted as one complete arrow assignment, not earlier handlers on the line.
 runSave("$('menuBtn').onclick="+section(s,"$('menuBtn').onclick=","\n$('dlgOv')").slice("$('menuBtn').onclick=".length));
 scenario('failed autosave retains previous snapshot and visibly warns',()=>{bad=true;assert.equal(runSave('save()'),false);assert.equal(st.data.get('sparkitSlotP'),'old');assert.match(status.textContent,/NOT saved/);assert.equal(cloud,0)});
 scenario('main menu exit blocked until save succeeds',()=>{menu.onclick();assert.equal(exits,0);bad=false;menu.onclick();assert.equal(exits,1);assert.equal(JSON.parse(st.data.get('sparkitSlotP')).k,42);assert.match(status.textContent,/Progress saved/)});
 runSave(line(s,'function pause(on){'));
 scenario('normal pause/resume works; story overlays cannot be dismissed by pause handler',()=>{saveC.state='play';runSave('pause(true)');assert.equal(saveC.state,'pause');assert.equal(pauseEl.hidden,false);runSave('pause(false)');assert.equal(saveC.state,'play');saveC.state='pause';assert(pauseEl.hidden);runSave('pause(false)');assert.equal(saveC.state,'pause')});
 let writeFail=true;
 const old=storage({a:'original a',b:'original b',kiroLocalTs:'1'},(k,v)=>writeFail&&k==='b'&&v==='new b');
 const [,runBackup]=ctx({localStorage:old,BK_KEYS:['a','b']});
 runBackup(section(s,'function applyBackup(o){','\n  try{skinsU=')+'}');
 scenario('failed backup restore rolls back already written keys',()=>{assert.throws(()=>runBackup("applyBackup({kiroBackup:1,a:'new a',b:'new b',ts:2})"),e=>e.kiroStorage===true);assert.equal(old.data.get('a'),'original a');assert.equal(old.data.get('b'),'original b');assert.equal(old.data.get('kiroLocalTs'),'1')});
 scenario('valid backup restore commits all selected keys',()=>{writeFail=false;runBackup("applyBackup({kiroBackup:1,a:'new a',b:'new b',ts:2})");assert.equal(old.data.get('a'),'new a');assert.equal(old.data.get('b'),'new b');assert.equal(old.data.get('kiroLocalTs'),'2')});
 let transform=0,adv=0,atlas=0,paused=0;
 const [ic,runInput]=ctx({keys:{},shockHeld:true,shockPointer:7,thunderWant:true,joyReset:()=>{},state:'play',kFinalOn:()=>false,release:()=>{},toggleFuse:()=>transform++,toggleCloudNine:()=>{},ult4:()=>{},advDlg:()=>adv++,closeAtlas:()=>atlas++,pause:()=>paused++});
 runInput(section(s,'function resetCombatInput(){',"addEventListener('keydown',gameKeyDown);"));
 const press=(code,extra={})=>{let prevented=false;ic.e={code,target:{tagName:'BODY'},preventDefault:()=>{prevented=true},...extra};runInput('gameKeyDown(e)');return prevented};
 scenario('focus reset clears all held combat inputs',()=>{ic.keys.KeyW=true;runInput('resetCombatInput()');assert.deepEqual(ic.keys,{});assert.equal(ic.shockHeld,false);assert.equal(ic.shockPointer,null);assert.equal(ic.thunderWant,false)});
 scenario('typing, shortcuts and held transform key cannot cast skills',()=>{assert.equal(press('KeyF',{target:{tagName:'TEXTAREA'}}),false);press('KeyF',{ctrlKey:true});press('KeyF');press('KeyF',{repeat:true});assert.equal(transform,1)});
 scenario('keyboard movement and dialogue maintain expected interaction',()=>{assert(press('ArrowRight'));assert(ic.keys.ArrowRight);ic.state='dlg';assert(press('Space'));press('Space',{repeat:true});assert.equal(adv,1);ic.state='atlas';press('Escape');assert.equal(atlas,1);ic.state='pause';press('KeyP',{repeat:true});assert.equal(paused,0);press('KeyP');assert.equal(paused,1)});
 const pointerHandlers={},globalHandlers={},shock={addEventListener:(n,f)=>pointerHandlers[n]=f,setPointerCapture:()=>{}};
 const [pc,rp]=ctx({$:()=>shock,window:{addEventListener:(n,f)=>globalHandlers[n]=f},state:'play',shockHeld:false});
 rp(section(s,"const sb=$('shock');","$('thunder').addEventListener("));
 scenario('second touch or unrelated finger release does not interrupt attack',()=>{let e=n=>({pointerId:n,preventDefault:()=>{}});pointerHandlers.pointerdown(e(1));pointerHandlers.pointerdown(e(2));globalHandlers.pointerup(e(2));assert(pc.shockHeld);globalHandlers.pointercancel(e(1));assert.equal(pc.shockHeld,false);pc.state='pause';pointerHandlers.pointerdown(e(3));assert.equal(pc.shockHeld,false)});
 const [jc,rj]=ctx({joy:{id:1,vx:.5,vy:1},joyEndT:0,performance:{now:()=>123},document:{getElementById:()=>({style:{}})}});
 rj(line(s,'function joyReset(){'));
 scenario('joystick reset clears movement and tracks last released pointer',()=>{rj('joyReset()');assert.equal(jc.joy.id,null);assert.equal(jc.joy.vx,0);assert.equal(jc.joy.vy,0);assert.equal(jc.joyEndT,123);jc.joyEndT=4;rj('joyReset()');assert.equal(jc.joyEndT,4)});
 let primeCount=0,resumeCount=0,playCount=0,disconnects=0;
 function Audio(){this.paused=true;this.setAttribute=()=>{};this.play=()=>{this.paused=false;playCount++;return Promise.resolve()}}
 const ac={state:'running',currentTime:1,destination:{},createBuffer:()=>({}),createBufferSource:()=>({connect(){},disconnect(){disconnects++},start(){primeCount++;this.onended?.()}}),resume(){resumeCount++;this.state='running';return Promise.resolve()}};
 const [actx,ra]=ctx({AC:ac,navigator:{},Audio,initAudio(){},Promise});
 ra(section(s,'let silA=null,audioPrimed=false;',"addEventListener('pointerdown',audioGo"));
 scenario('repeated touch events no longer create silent audio buffers',()=>{ra('audioGo()');for(let i=0;i<100;i++)ra('audioGo()');assert.equal(primeCount,1);assert.equal(playCount,1);assert.equal(disconnects,1)});
 scenario('interrupted audio recovers on the next gesture',()=>{ac.state='suspended';ra('audioGo()');assert.equal(resumeCount,1);assert.equal(primeCount,2)});
 let scheduled=0,cancelled=0;
 const [mc,rm]=ctx({AC:{state:'running',currentTime:1},mOut:{gain:{setTargetAtTime:()=>scheduled++,cancelScheduledValues:()=>cancelled++}},musVol:.5,musWant:()=> 'meadow',scoreTick:()=>true});
 rm(section(s,'let lastMusGain=null;','function frq('));
 scenario('volume automation scheduled only when the volume changes',()=>{for(let i=0;i<100;i++)rm('musTick()');assert.equal(scheduled,1);mc.musVol=.25;rm('musTick()');assert.equal(scheduled,2);assert.equal(cancelled,2);mc.AC.state='suspended';mc.musVol=.85;rm('musTick()');assert.equal(scheduled,2);mc.AC.state='running';rm('musTick()');assert.equal(scheduled,3)});
 scenario('frame time cannot go backwards and fresh reset does not retain inputs',()=>{assert(s.includes('const raw=Math.max(0,(now-prev)/1000),dt=Math.min(.05,raw);'));assert(s.includes('resetCombatInput();allyWin=0;'));assert(s.includes("dialog=function(){resetCombatInput();"))});
}
console.log('\n'+passed+' targeted checks passed');
