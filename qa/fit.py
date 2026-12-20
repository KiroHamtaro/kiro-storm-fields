"""Menus and overlays fit the phone: python3 qa/fit.py <game-html>
Opens start menu, settings, pause, World Atlas, game over and New Game+ at 844x390 and 390x844
and fails if any button is off screen sideways, or below/above the screen with no scroll to reach it,
or a panel's top is cut off. Prints one line per failure and a RESULT line."""
import os, sys
from playwright.sync_api import sync_playwright
G = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'index.html')
s = open(G).read(); h, t = s.split("}\n</script>", 1)
TMP = os.path.join(os.path.dirname(G), '.fit_tmp.html')
open(TMP, 'w').write(h + "window.scenario = code => eval(code);}\n</script>" + t)
CHECK = r"""(sel)=>{const out=[];const ov=document.querySelector(sel);if(!ov||ov.hidden||getComputedStyle(ov).display==='none')return['not visible'];
const W=innerWidth,H=innerHeight;
function scroller(el){for(let p=el.parentElement;p;p=p.parentElement){const cs=getComputedStyle(p);if(/(auto|scroll)/.test(cs.overflowY)&&p.scrollHeight>p.clientHeight+1)return p}return null}
for(const b of ov.querySelectorAll('button,.go,input,select,[role=button]')){if(!b.offsetParent&&getComputedStyle(b).position!=='fixed')continue;const r=b.getBoundingClientRect();if(!r.width)continue;
 const lbl=(b.id||b.textContent||'').trim().slice(0,24);
 if(r.right>W+1||r.left<-1)out.push('button off screen sideways: '+lbl);
 if(!scroller(b)&&(r.bottom>H+1||r.top<-1))out.push('button unreachable (no scroll): '+lbl)}
for(const c of ov.children){const r=c.getBoundingClientRect();if(r.height&&r.top<-1)out.push('panel top cut off: '+(c.id||c.className))}
return out}"""
GAME = "slot='P';fresh();setupLand('meadow');state='play';dlg=null;trans=null;dlgQ=[];cine=null;document.getElementById('dlgOv').hidden=true;"
SCREENS = [('menu', '1', '#startOv'),
           ('settings', "document.getElementById('mSet').click();1", '#startOv'),
           ('pause', GAME + "pause(true);1", '#pauseOv'),
           ('atlas', GAME + "openAtlas();1", '#atlasOv'),
           ('game over', GAME + "document.getElementById('overOv').hidden=false;1", '#overOv'),
           ('new game+', GAME + "showNgp();1", '#ngpOv')]
fails = 0
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for vw, vh in ((844, 390), (390, 844)):
            for name, js, sel in SCREENS:
                pg = b.new_page(viewport={'width': vw, 'height': vh}); errs = []
                pg.on('pageerror', lambda e: errs.append('page error: ' + str(e)[:80]))
                pg.goto('file://' + TMP); pg.wait_for_timeout(800)
                try:
                    pg.evaluate('c=>window.scenario(c)', js); pg.wait_for_timeout(400); r = pg.evaluate(CHECK, sel)
                except Exception as e:
                    r = ['js: ' + str(e).splitlines()[0][:90]]
                for x in r + errs:
                    print(f'FAIL [{vw}x{vh}] {name}: {x}'); fails += 1
                pg.close()
finally:
    os.remove(TMP)
print(f'RESULT: menus fit, {len(SCREENS)} screens x 2 sizes, {fails} fail')
sys.exit(1 if fails else 0)
