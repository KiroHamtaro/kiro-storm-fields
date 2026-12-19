"""Every on-screen icon must still respond after menus, the Atlas, pause, dialogue and cutscenes (phone 390x844, touch).
Usage: python3 qa/taps.py <game-html>"""
import sys,os
from playwright.sync_api import sync_playwright
path=os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith('--')),'index.html'));src=open(path,encoding='utf-8').read();A='let dotHit=false,parT=0;const BOTHB'
tp=os.path.join(os.path.dirname(path),'._taps_build.html');open(tp,'w',encoding='utf-8').write(src.replace(A,'window.__e=function(c){return eval(c)};'+A,1));FAILS=[]
J=lambda pg,c:pg.evaluate("(c)=>__e(c)",c)
def settle(pg): pg.wait_for_timeout(400);J(pg,"for(let k=0;k<40&&dlg;k++)nextDlg();if(cine)endCine();1");pg.wait_for_timeout(400);J(pg,"for(let k=0;k<40&&dlg;k++)nextDlg();1");pg.wait_for_timeout(300)
def tap(pg,sel):
  r=pg.evaluate(f"(()=>{{const e=document.querySelector('{sel}');if(!e)return null;const b=e.getBoundingClientRect();return b.width?[b.left+b.width/2,b.top+b.height/2]:null}})()")
  if r: pg.touchscreen.tap(r[0],r[1])
  return bool(r)
def taptest(pg,label):
  ids=pg.evaluate("[...document.querySelectorAll('.ctrl button,.ult,.spc button,#pauseBtn,#atlasBtn,.u5row button,.ctrl .sk,.ctrl>*')].filter(e=>{const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return r.width>8&&cs.visibility!=='hidden'&&cs.display!=='none'&&!e.closest('[hidden]')}).map(e=>e.id).filter(Boolean)")
  bad=[]
  for i in ids:
    if i in('pauseBtn','atlasBtn'):continue
    pg.evaluate("window.__hit=null;document.addEventListener('pointerdown',e=>{window.__hit=e.target.closest('[id]')&&e.target.closest('[id]').id},{once:true,capture:true})")
    tap(pg,'#'+i);pg.wait_for_timeout(120)
    h=pg.evaluate("window.__hit")
    if h!=i and not (h or '').startswith(i): bad.append(f'{i}->{h}')
  if bad or not ids: FAILS.append(f'{label}: icons not reachable {bad or "(none visible)"}')
with sync_playwright() as p:
  b=p.chromium.launch()
  ctx=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
  pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:150]))
  pg.goto('file://'+tp);pg.wait_for_timeout(2000)
  J(pg,"state='start';startNew('P');1");settle(pg);J(pg,"F.angel=F.demon=1;1")
  taptest(pg,'start')
  tap(pg,'#atlasBtn');pg.wait_for_timeout(600);print('atlas X/Return reachable:',pg.evaluate("(()=>{const b=document.getElementById('atlasX').getBoundingClientRect();return b.top>=0&&b.bottom<=innerHeight&&document.elementFromPoint(b.left+b.width/2,b.top+b.height/2).id==='atlasX'})()"),'| Return visible:',pg.evaluate("(()=>{const b=document.getElementById('atlasClose').getBoundingClientRect();return b.bottom<=innerHeight+1&&b.top>0})()"));tap(pg,'#atlasX');settle(pg);taptest(pg,'after Atlas open + X')
  J(pg,"openAtlas();setTimeout(()=>{state='play'},200);1");pg.wait_for_timeout(1200);taptest(pg,'Atlas left stuck -> self-heal')
  tap(pg,'#pauseBtn');pg.wait_for_timeout(600);tap(pg,'#resumeBtn');settle(pg);taptest(pg,'after pause+Resume');tap(pg,'#pauseBtn');pg.wait_for_timeout(600);tap(pg,'#pauseX');settle(pg);taptest(pg,'after pause+X')
  tap(pg,'#pauseBtn');pg.wait_for_timeout(600);tap(pg,'#menuBtn');pg.wait_for_timeout(900)
  J(pg,"pause(false);1");pg.wait_for_timeout(300)
  tap(pg,'#pauseBtn');pg.wait_for_timeout(600);tap(pg,'#masteryArchiveOpen');pg.wait_for_timeout(500);tap(pg,'#masteryArchiveClose');pg.wait_for_timeout(300);tap(pg,'#resumeBtn');settle(pg);taptest(pg,'after mastery archive')
  # hold joystick then dialog interrupts
  pg.touchscreen.tap(80,700);J(pg,"dialog([['Kiro','Kyu! (Hm.)','#5fe6ff']]);1");pg.wait_for_timeout(300);settle(pg);taptest(pg,'after dialog mid-move')
  J(pg,"startCine(ACTC.cA1,()=>{});1");pg.wait_for_timeout(500);tap(pg,'#cineSkip');settle(pg);taptest(pg,'after cutscene skipped')
  J(pg,"setupLand('sky');1");settle(pg);taptest(pg,'after travelling to Sky')
  FAILS+=['page error '+e for e in errs]
  b.close()
os.remove(tp)
for f in FAILS: print('FAIL',f)
print(f'RESULT: icon taps checked after 10 flows, {len(FAILS)} fail');sys.exit(1 if FAILS else 0)
