# Bot playtests for difficulty (measuring only; never changes game numbers).
# Usage (repo root): sh qa/setup.sh && python3 qa/balance.py [boss ...] [--try=JS]
# --try runs JS in the game before each fight (e.g. --try=BOSS.angel.hx=4) to test a number first.
# For each main boss: load a fixed save for its land, clear the field, spawn the boss next to Kiro,
# (using the game's own spawn helper where one exists, e.g. the Angel's baby angels), then step the game's own update() at a fixed 1/30 s with a simple kiting bot: auto-attack, thunder
# whenever ready (game timers run on the simulated clock), and release/ally ultimates tried once a second.
# Records simulated time-to-win and damage taken (in multiples of Kiro's max HP; Kiro is
# revived and the revive counted so the fight can finish). Writes qa/balance.json.
import json,os,sys
src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A="localStorage.setItem('kiroArmorU','1');"
AI=A+"localStorage.setItem('kiroInfU','1');"
# boss, land, kills, story flags, gear tier, extra storage, target seconds
FIGHTS=[
 ('angel','sky',300,dict(early,key=True,o=True),3,'',60),
 ('slimeking','dark',500,dict(early,key=True,o=True,angel=True,book=True),3,'',75),
 ('demon','hell',1200,dict(base,wd=False,demon=False,god=False,father=False,shadow=False,tri=0),3,'',90),
 ('god','void',3000,dict(base,god=False,father=False,shadow=False,tri=0,vb=0,hb=0),3,'',120),
 ('echoO','origin',20000,dict(base,father=False,shadow=False,tri=0),3,'',90),
 ('echoD3','origin',20000,dict(base,father=False,shadow=False,tri=5),3,'',90),
 ('father','origin',90000,dict(base,father=False,shadow=False),3,A,150),
 ('shadow','unified',700000,dict(base,shadow=False,shRef=True),5,AI,180),
]
SIM=r"""(()=>{const out={};try{
frame=function(){};%s;while(dlg)nextDlg();if(typeof cine!=='undefined'&&cine)cine=null;state='play';
enemies.length=0;eshots.length=0;const K='%s';F.shp=0;F.su=0;F.fhp=0;F.fu=0;const S0={angel:spawnAngel,slimeking:spawnSlime,shadow:spawnShadow}[K];let b=S0?(S0(),enemies.find(x=>x.boss===K)):spawnBoss(K,P.x+260,P.y);const trace=[];const mx0=pMax();P.hp=mx0;
let t=0,dmg=0,rev=0,last=P.hp,dt=1/30,ang=0;const realST=window.setTimeout;let Q=[];window.setTimeout=function(fn,ms){if(typeof fn==='function')Q.push({at:t+(+ms||0)/1000,fn});return 0};out.hp0=Math.round(b.max);out.zr=Math.round(zapR());
for(let i=0;i<%d*30;i++){
 const e=enemies.find(x=>x.boss===K&&!x.dead);if(!e){break}
 const dx=e.x-P.x,dy=e.y-P.y,d=Math.hypot(dx,dy)||1;ang+=dt*.6;
 const rr=Math.max(60,zapR()*.7),want=d>rr?1:d<rr*.45?-1:0;keys.ArrowRight=keys.ArrowLeft=keys.ArrowUp=keys.ArrowDown=false;
 const vx=dx/d*want-dy/d*.8,vy=dy/d*want+dx/d*.8;
 if(vx>.3)keys.ArrowRight=true;if(vx<-.3)keys.ArrowLeft=true;if(vy>.3)keys.ArrowDown=true;if(vy<-.3)keys.ArrowUp=true;
 keys.Space=true;thunderWant=true;if(i%%30===0){for(const f of[()=>release(),()=>ult4('O'),()=>ult4('G'),()=>ult4('D')])try{f()}catch(_){}}
 update(dt);t+=dt;while(dlg)nextDlg();if(Q.length){const due=Q.filter(q=>q.at<=t);Q=Q.filter(q=>q.at>t);for(const q of due)try{q.fn()}catch(_){};while(dlg)nextDlg()}
 if(P.hp<last)dmg+=last-P.hp;
 if(state!=='play'||P.hp<=0){rev++;state='play';P.hp=pMax();}
 last=P.hp;if(i%%900===0){const c=enemies.find(x=>x.boss===K&&!x.dead)||b;trace.push([Math.round(t),c.boss+(c===b?'':'#'+c.id)+(enemies.filter(x=>x.boss&&!x.dead&&x.boss!==K).length?'+others':''),Math.round(c.hp/c.max*1000)/10,c.regT>0?1:0,Math.round(Math.hypot(c.x-P.x,c.y-P.y)),enemies.filter(x=>!x.dead&&!x.boss).length,P.k])}
}
const e=enemies.find(x=>x.boss===K&&!x.dead);out.win=!e;out.t=Math.round(t*10)/10;out.dmgHP=Math.round(dmg/mx0*100)/100;out.deaths=rev;out.trace=trace;out.left=e?Math.round(e.hp/e.max*100):0;
keys.Space=false;window.setTimeout=realST;}catch(err){out.err=String(err).slice(0,200)}return JSON.stringify(out)})()"""
pre=';'.join(a[6:] for a in sys.argv[1:] if a.startswith('--try='))  # e.g. --try=BOSS.angel.hx=4 (what-if, nothing saved)
only=[a for a in sys.argv[1:] if not a.startswith('--')];res={}
with sync_playwright() as p:
    br=p.chromium.launch()
    for boss,land,k,F,gear,extra,target in FIGHTS:
        if only and boss not in only:continue
        pg=br.new_page(viewport={'width':390,'height':844});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:160]))
        sv=S(land,k,F,1,gear)
        pg.goto('file:///tmp/sfd.html');pg.evaluate("localStorage.clear();localStorage.setItem('sparkitSlotP',%s);"%json.dumps(json.dumps(sv))+extra);pg.reload();pg.wait_for_timeout(400)
        pg.click('#mCont');pg.wait_for_timeout(1500)
        cap=int(target*10)
        r=json.loads(pg.evaluate("__e(`%s`)"%SIM.replace('`','\\`')%(pre,boss,cap)))
        r['target']=target;r['errors']=errs[:3]
        r['flag']=('NO WIN' if not r.get('win') else 'SLOW' if r['t']>target*2 else 'FAST' if r['t']<target/3 else '')+(' DEATHS' if r.get('deaths') else '')
        res[boss]=r;print(f"{boss:10} {land:8} win {r.get('win')} t {r.get('t')}s (target {target}) dmg {r.get('dmgHP')}xHP deaths {r.get('deaths')} {r['flag']} left {r.get("left")}% {r.get("err","")}{errs[:1]}",flush=True)
        (not r.get("win") or "SLOW" in r["flag"]) and print("   trace [t, boss, hp%, barrier, dist, minions, kills]:",r.get("trace"))
        pg.close()
    br.close()
if not only and not pre:json.dump(res,open(os.path.join(ROOT,'qa','balance.json'),'w'),indent=1)
