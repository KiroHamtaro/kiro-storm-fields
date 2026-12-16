"""Run with python tests/gameplay.py after pip install playwright and playwright install chromium."""
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

html = (Path(__file__).resolve().parents[1] / "index.html").read_text()
# Expose block-scoped game state only in the intercepted test document.
head, tail = html.rsplit("}\n</script>", 1)
html = head + "window.scenario = code => eval(code);}\n</script>" + tail
setup = """
slot='P'; fresh(); setupLand('meadow'); state='play'; dlg=null; trans=null;
infU=armorSet=allyAtk=true; infOff=false;
F.o=F.g=F.it=O.on=G.on=D.on=HERO.O=HERO.G=HERO.D=true;
cam.x=P.x; cam.y=P.y;
const party=[O,G,D], nearEq=(a,b)=>Math.abs(a-b)<1e-6;
const e={x:P.x+60,y:P.y,id:123,hp:1e9,max:1e9,k:1,r:20,R:20,dots:[]};
enemies=[e];
"""
cases = {
    "NG+ Void reload during lost spirits": """
ng=1;setupLand('void');
Object.assign(F,{vb:8,hb:8,pO:true,pG:true,pD:true,ngOrbs:3,ngHello:1,
 n2:{st:'done'},n3:{a:5,st:'site',i:1},seneschalReached:true});
save();startCont('P',loadSave('P'));
if(!objective().includes('Defeat the Seneschal'))throw Error(objective());
for(let i=0;i<3;i++)update(1/60);
return bossList().filter(q=>q.boss==='god').length===1&&!trans&&F.n3.i===1
""",
    "NG+ Seneschal guide and stranded boss": """
ng=1;setupLand('void');enemies=[];
Object.assign(F,{vb:8,hb:8,pO:true,pG:true,pD:true,seneschalReached:true,
 ngE:{void:{x:P.x+150,y:P.y,got:0}}});
const boss=spawnBoss('god',P.x+1500,P.y);boss.hp*=.6;
const hp=boss.hp;progress();
return objTarget()[0]===boss&&d2(boss,P)<320**2&&mzFree(boss.x,boss.y)&&
 boss.hp===hp&&bossList().length===1
""",
    "NG+ Void threshold and dialogue": """
ng=1;setupLand('void');enemies=[];
Object.assign(F,{vb:8,hb:7,pO:true,pG:true,pD:true,ngOrbs:3,ngHello:1});
const lord=spawnBoss(VBD[0],P.x+200,P.y);lord.dead=true;bossDown(lord);
update(1/60);if(!dlg)throw Error('missing introduction');
skipDlg();advDlg();update(1/60);
const bosses=bossList().filter(q=>q.boss==='god');
return bosses.length===1&&F.seneschalReached&&d2(P,bosses[0])<320**2
""",
    "NG+ Purge stays separate from Seneschal": """
ng=1;setupLand('void');enemies=[];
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
return sizes[0]>0 && sizes.every(k=>nearEq(k,sizes[0]))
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
return base.every((v,i)=>v>0&&nearEq(hit(party[i]),v*.75)&&
 nearEq(partyEffectHit({trinity:true},()=>hit(party[i])),v))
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
ceDmg(()=>addDot(e,10,P));addDot(e,20,P);addDot(e,30,D);
toggleFuse();emberTick(.1);teamHit(e,100,O);ceDmg(()=>teamHit(e,100,P));
return pet&&EMB===pet&&e.hp===e.max&&e.dots.length===1&&e.dots[0].a===20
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
    "update and canvas rendering": """
enemies=[];quickTmu();
for(let i=0;i<90;i++){if(i===30)toggleFuse();if(i===60)quickTmu();update(1/60);if(i%15===0)draw()}
return Number.isFinite(P.hp)&&tmu&&!fused
"""
}

failed = []
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for name, code in cases.items():
        page = browser.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        page.route("**/*", lambda r: r.fulfill(body=html, content_type="text/html")
                   if r.request.is_navigation_request() else r.fulfill(status=204))
        page.add_init_script("window.requestAnimationFrame=()=>0")
        page.goto("http://game.test/")
        try:
            result = page.evaluate("code=>window.scenario(code)", "(()=>{" + setup + code + "})()")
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
