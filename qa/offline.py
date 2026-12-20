"""Offline check: each installable app folder registers its service worker, caches every file it lists,
and opens the game with the network off. Run after every cache-name bump.
Usage: python3 qa/offline.py [app-folder ...]
Default: app/, ../kiro-storm-fields-app/ and ../kiro-2-divine-ascension/docs/ (those that exist)."""
import sys,os,re,threading,functools,http.server
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dirs=[a for a in sys.argv[1:] if not a.startswith('--')] or [p for p in (os.path.join(ROOT,'app'),os.path.join(ROOT,'../kiro-storm-fields-app'),os.path.join(ROOT,'../kiro-2-divine-ascension/docs')) if os.path.exists(os.path.join(p,'service-worker.js'))]
FAILS=[]
def serve(d):
  class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
  srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d));threading.Thread(target=srv.serve_forever,daemon=True).start();return srv
def check(d,p):
  n=os.path.basename(os.path.normpath(d)) if os.path.basename(os.path.normpath(d))!='docs' else 'kiro-2/docs'
  sw=open(os.path.join(d,'service-worker.js'),encoding='utf-8').read()
  m=re.search(r'APP_FILES\s*=\s*\[(.*?)\]',sw,re.S) or re.search(r'(?:ASSETS|FILES|URLS)\s*=\s*\[(.*?)\]',sw,re.S)
  listed=[x.split('?')[0] for x in re.findall(r'["\']([^"\']+)["\']',m.group(1))] if m else []
  if not listed: FAILS.append(f'{n}: no file list found in service-worker.js');return
  for f in listed:
    if f not in ('./','/') and not os.path.exists(os.path.join(d,f.lstrip('./').lstrip('/'))): FAILS.append(f'{n}: service worker lists missing file {f}')
  srv=serve(d);url=f'http://127.0.0.1:{srv.server_address[1]}/'
  try:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
    ctx.route(re.compile(r'^https?://(?!127\.0\.0\.1)'),lambda r:r.abort())  # sandbox: only the local server
    pg=ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:150]))
    pg.goto(url);pg.wait_for_timeout(1500)
    ok=pg.evaluate("navigator.serviceWorker.ready.then(()=>true)")
    pg.wait_for_function("navigator.serviceWorker.controller!==null||true",timeout=5000)
    pg.reload();pg.wait_for_timeout(1500)
    ctrl=pg.evaluate("!!navigator.serviceWorker.controller")
    if not (ok and ctrl): FAILS.append(f'{n}: service worker not ready/controlling (ready={ok}, controller={ctrl})')
    cached=pg.evaluate("""async()=>{const out=[];for(const k of await caches.keys()){const c=await caches.open(k);for(const r of await c.keys())out.push(k+'|'+new URL(r.url).pathname)}return out}""")
    names=sorted({c.split('|')[0] for c in cached});paths={c.split('|')[1] for c in cached}
    for f in listed:
      pth='/'+f.lstrip('./').lstrip('/')
      if pth not in paths and not (pth=='/' and '/index.html' in paths): FAILS.append(f'{n}: {f} not cached ({",".join(names)})')
    ctx.set_offline(True);errs.clear()
    for u in (url,url+'index.html'):
      try:
        pg.goto(u);pg.wait_for_timeout(2500)
        game=pg.evaluate("!!document.querySelector('canvas')&&typeof startNew==='function'")
        if not game: FAILS.append(f'{n}: offline {u[len(url)-1:]} opened but the game did not load')
      except Exception as e: FAILS.append(f'{n}: offline {u[len(url)-1:]} failed: {str(e).splitlines()[0][:120]}')
    FAILS.extend(f'{n}: offline page error: {e}' for e in errs)
    print(f'{n}: cache {",".join(names)}, {len(listed)} files listed')
    b.close()
  finally: srv.shutdown()
with sync_playwright() as p:
  for d in dirs: check(d,p)
for x in FAILS: print('FAIL',x)
print(f"offline: {len(dirs)} app folders, {len(FAILS)} failures");sys.exit(1 if FAILS else 0)
