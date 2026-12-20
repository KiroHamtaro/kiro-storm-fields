"""App copies must hold exactly one game <script>, with the service-worker script after it, and load with no page errors.
Catches the 20 Dec 2026 bug where the SW script was spliced mid-game ("BOSS is not defined").
Usage: python3 qa/appcheck.py [app-html ...]   (default: app/index.html, plus ../kiro-storm-fields-app/index.html if present)"""
import sys,os,re,subprocess,tempfile,threading,functools,http.server
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files=[a for a in sys.argv[1:] if not a.startswith('--')] or [p for p in (os.path.join(ROOT,'app/index.html'),os.path.join(ROOT,'../kiro-storm-fields-app/index.html')) if os.path.exists(p)]
FAILS=[]
def static(f):
  s=open(f,encoding='utf-8').read()
  inl=[(m.start(),m.group(1)) for m in re.finditer(r'<script>(.*?)</script>',s,re.S)]
  game=[x for x in inl if len(x[1])>50000]; sw=[x for x in inl if 'serviceWorker.register' in x[1]]
  if len(game)!=1: FAILS.append(f'{f}: {len(game)} game scripts (want 1)')
  if len(sw)!=1: FAILS.append(f'{f}: {len(sw)} service-worker scripts (want 1)')
  if len(inl)!=2: FAILS.append(f'{f}: {len(inl)} inline scripts (want game + service worker)')
  if game and sw and sw[0][0]<game[0][0]: FAILS.append(f'{f}: service-worker script comes before the game')
  if game and 'serviceWorker' in game[0][1]: FAILS.append(f'{f}: service-worker code inside the game script')
  if sw and s.find('<script',sw[0][0]+8)!=-1: FAILS.append(f'{f}: a script comes after the service-worker script')
  for i,(_,js) in enumerate(inl):
    with tempfile.NamedTemporaryFile('w',suffix='.js',delete=False,encoding='utf-8') as t: t.write(js)
    r=subprocess.run(['node','--check',t.name],capture_output=True,text=True);os.unlink(t.name)
    if r.returncode: FAILS.append(f'{f}: inline script {i+1} syntax: '+(r.stderr.strip().splitlines() or ['?'])[-1][:120])
def serve(d):
  class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
  h=functools.partial(H,directory=d)
  srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),h);threading.Thread(target=srv.serve_forever,daemon=True).start();return srv
def live(f,p):
  A='let dotHit=false,parT=0;const BOTHB';src=open(f,encoding='utf-8').read()
  if A not in src: FAILS.append(f'{f}: test hook anchor missing');return
  d=os.path.dirname(os.path.abspath(f));tp=os.path.join(d,'._appcheck_build.html')
  open(tp,'w',encoding='utf-8').write(src.replace(A,'window.__e=function(c){return eval(c)};'+A,1));srv=serve(d)
  J=lambda pg,c:pg.evaluate("(c)=>__e(c)",c)
  try:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
    pg=ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:150]))
    pg.on('console',lambda m:m.type=='error' and 'fonts.g' not in (m.location or {}).get('url','') and 'ERR_TUNNEL' not in m.text and errs.append('console: '+m.text[:150]))
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/._appcheck_build.html');pg.wait_for_timeout(2500)
    ok=pg.evaluate("typeof __e==='function'") and J(pg,"typeof BOSS!=='undefined'&&typeof startNew==='function'")
    if not ok: FAILS.append(f'{f}: game globals missing after load (BOSS/startNew)')
    else:
      J(pg,"state='start';startNew('P');1");pg.wait_for_timeout(2500)
      J(pg,"for(let k=0;k<40&&dlg;k++)nextDlg();1");pg.wait_for_timeout(1500)
    sw=pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>!!r)")
    if not sw: FAILS.append(f'{f}: service worker did not register')
    FAILS.extend(f'{f}: {e}' for e in errs);b.close()
  finally: srv.shutdown();os.path.exists(tp) and os.unlink(tp)
for f in files: static(f)
with sync_playwright() as p:
  for f in files: live(f,p)
for x in FAILS: print('FAIL',x)
print(f"appcheck: {len(files)} app copies, {len(FAILS)} failures");sys.exit(1 if FAILS else 0)
