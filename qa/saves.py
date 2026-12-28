"""Old saves must still load. Usage: python3 qa/saves.py <game-html> [--make]
--make records fresh save fixtures from the current game into qa/saves/<game>/ (do this only when a save
format change is intended and approved). Without it, every fixture is loaded into a clean browser, the game
continues from it, plays for a few seconds, and must keep its progress with no errors."""
import sys, os, json, glob
from playwright.sync_api import sync_playwright
path = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith('--')), 'index.html'))
make = '--make' in sys.argv
game = 'kiro2' if 'kiro-2' in path else 'stormfields'
fx_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'saves', game)
src = open(path, encoding='utf-8').read()
ANCHOR = 'let dotHit=false,parT=0;const BOTHB'
if ANCHOR not in src:
    print('FAIL eval hook anchor missing; update qa/saves.py'); sys.exit(1)
tp = os.path.join(os.path.dirname(path), '._saves_build.html')
open(tp, 'w', encoding='utf-8').write(src.replace(ANCHOR, 'window.__e=function(c){return eval(c)};' + ANCHOR, 1))
E = lambda pg, c: pg.evaluate('(c)=>__e(c)', c)
STAGES = {
    'fresh': "",
    'midgame': "F.angel=F.demon=F.god=true;F.sk=F.sk||0;P.lv=Math.max(P.lv||1,25);",
    'ngplus1': "ng=1;F.angel=F.demon=F.god=F.shadow=F.father=true;F.egg=1;P.lv=Math.max(P.lv||1,60);",
    'ngplus5': "ng=5;F.angel=F.demon=F.god=F.shadow=F.father=true;F.egg=1;F.kgIds={qa1:1,qa2:1};P.lv=Math.max(P.lv||1,90);",
}
fails = []
with sync_playwright() as p:
    b = p.chromium.launch()
    if make:
        os.makedirs(fx_dir, exist_ok=True)
        for name, js in STAGES.items():
            ctx = b.new_context(); pg = ctx.new_page(); pg.goto('file://' + tp); pg.wait_for_timeout(1500)
            E(pg, "state='start';startNew('P');dlg=null;dlgQ=[];cine=null;state='play';" + js + "save();1")
            ls = pg.evaluate("JSON.stringify(Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k)])))")
            open(os.path.join(fx_dir, name + '.json'), 'w').write(ls); ctx.close()
        print('made', len(STAGES), 'fixtures in', fx_dir)
    for f in sorted(glob.glob(os.path.join(fx_dir, '*.json'))):
        name = os.path.basename(f)[:-5]; data = json.load(open(f))
        ctx = b.new_context(); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
        pg.goto('file://' + tp); pg.evaluate("(d)=>{localStorage.clear();for(const k in d)localStorage.setItem(k,d[k])}", data)
        pg.reload(); pg.wait_for_timeout(1500)
        try:
            before = E(pg, "(()=>{const s=loadSave('P');return s?{ng:s.ng||0,k:s.k||0,sv2:!!(s.F&&s.F.sv2)}:null})()")
            if not before: fails.append(f'{name}: save not found by the game'); raise RuntimeError('no save')
            E(pg, "startCont('P',loadSave('P'));1"); pg.wait_for_timeout(600)
            E(pg, "for(let k=0;k<30&&dlg;k++)nextDlg();cine=null;state='play';1"); pg.wait_for_timeout(3000)
            st = E(pg, "JSON.stringify({state,ng,k:P&&P.k,lv:P&&P.lv,hp:P&&P.hp,angel:!!(F&&F.angel),egg:!!(F&&F.egg)})")
            s = json.loads(st)
            if s['state'] not in ('play', 'dlg', 'cine', 'pause'): fails.append(f'{name}: stuck in state {s["state"]}')
            if not s['hp'] or s['hp'] <= 0: fails.append(f'{name}: Kiro has no health after loading')
            want_ng = before.get('ng', 0) if isinstance(before, dict) else 0
            restart = bool(want_ng) and not before.get('sv2')  # saved before the one-story pass: the story restarts, levels stay
            if restart:
                if s['ng'] != 0: fails.append(f'{name}: old NG+ save should restart its story at NG+0, got {s["ng"]}')
                if (s['k'] or 0) < (before.get('k') or 0): fails.append(f'{name}: kills lost when the story restarted')
            else:
                if want_ng and s['ng'] != want_ng: fails.append(f'{name}: New Game+ level changed {want_ng} -> {s["ng"]}')
                if name != 'fresh' and not s['angel']: fails.append(f'{name}: story progress lost')
        except Exception as e:
            if str(e)!='no save': fails.append(f'{name}: {str(e)[:140]}')
        fails += [f'{name}: page error {e}' for e in errs]
        ctx.close()
    b.close()
os.remove(tp)
n = len(glob.glob(os.path.join(fx_dir, '*.json')))
for x in fails: print('FAIL', x)
print(f'RESULT: {n} saves checked, {len(fails)} fail')
sys.exit(1 if fails or n == 0 else 0)
