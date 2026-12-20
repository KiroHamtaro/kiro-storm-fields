"""Touch targets: python3 qa/touch.py <game-html>
On a 390x844 page, opens the play HUD, start menu, settings, pause, World Atlas, a cinematic (Skip), game over and New Game+
and fails if any visible on-screen button is smaller than 44x44 CSS px (Apple/Android minimum tap size).
Prints one line per small button and a RESULT line."""
import os, sys
from playwright.sync_api import sync_playwright
G = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'index.html')
s = open(G).read(); h, t = s.split("}\n</script>", 1)
TMP = os.path.join(os.path.dirname(G), '.touch_tmp.html')
open(TMP, 'w').write(h + "window.scenario = code => eval(code);}\n</script>" + t)
MIN = 44
CHECK = r"""(MIN)=>{const out=[];const W=innerWidth,H=innerHeight;
function shown(el){for(let p=el;p&&p!==document.body;p=p.parentElement){if(p.hidden)return false;const cs=getComputedStyle(p);if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0)return false}return true}
for(const b of document.querySelectorAll('button,.go,select,[role=button],input[type=checkbox],input[type=range]')){if(!shown(b))continue;
 const r=b.getBoundingClientRect();if(!r.width||!r.height)continue;if(r.bottom<0||r.top>H||r.right<0||r.left>W)continue;
 if(r.width<MIN-0.5||r.height<MIN-0.5)out.push(((b.id?'#'+b.id:'')+' '+(b.textContent||b.type||'').trim().slice(0,18)).trim()+' '+Math.round(r.width)+'x'+Math.round(r.height))}
return out}"""
GAME = "slot='P';fresh();setupLand('meadow');state='play';dlg=null;trans=null;dlgQ=[];cine=null;document.getElementById('dlgOv').hidden=true;"
SCREENS = [('menu', '1'),
           ('settings', "document.getElementById('mSet').click();1"),
           ('play HUD', GAME + "1"),
           ('pause', GAME + "pause(true);1"),
           ('atlas', GAME + "openAtlas();1"),
           ('cinematic', GAME + "startCine(CINE);1"),
           ('game over', GAME + "document.getElementById('overOv').hidden=false;1"),
           ('new game+', GAME + "showNgp();1")]
small = set(); errs_all = 0
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, js in SCREENS:
            pg = b.new_page(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True); errs = []
            pg.on('pageerror', lambda e: errs.append('page error: ' + str(e)[:80]))
            pg.goto('file://' + TMP); pg.wait_for_timeout(800)
            try:
                pg.evaluate('c=>window.scenario(c)', js); pg.wait_for_timeout(400); r = pg.evaluate(CHECK, MIN)
            except Exception as e:
                r = []; errs.append('js: ' + str(e).splitlines()[0][:90])
            for x in r:
                if (name, x) not in small: small.add((name, x)); print(f'FAIL [390x844] {name}: small button {x}')
            for x in errs: print(f'FAIL [390x844] {name}: {x}'); errs_all += 1
            pg.close()
finally:
    os.remove(TMP)
n = len(small) + errs_all
print(f'RESULT: touch targets >= {MIN}px, {len(SCREENS)} screens, {n} fail')
sys.exit(1 if n else 0)
