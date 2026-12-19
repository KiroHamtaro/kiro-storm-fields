"""Dialogue and visual checks. Usage: python3 qa/lint.py path/to/index.html [--update-baseline]
Prints a short report and exits 1 if any FAIL is found. WARN lines are worth a look but do not fail.

Checks
  1. Kiro only says "Kyu (meaning)".
  2. Retired or internal names never reach the screen (Aevyron, Vymorgath, Ember as a speaker).
  3. Text hygiene: double spaces, repeated words, unbalanced brackets, space before punctuation.
  4. Speaker colour consistency (WARN when one speaker uses several colours).
  5. Named speakers have a portrait (WARN).
  6. The 20 longest lines fit the dialogue box on a phone, portrait and landscape.
  7. Visual regression: frozen-clock, seeded screenshots of key screens compared with qa/baseline/.
"""
import re, sys, os, json, collections
from playwright.sync_api import sync_playwright

path = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'index.html')
update = '--update-baseline' in sys.argv
game = 'kiro2' if 'kiro-2' in path else 'stormfields'
base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'baseline', game)
src = open(path, encoding='utf-8').read()
fails, warns = [], []

# ---- static extraction of dialogue lines ----
pat = re.compile(r"\[\s*'([^'\\]{0,40})'\s*,\s*(['`\"])((?:\\.|(?!\2).){2,700})\2\s*(?:,\s*'(#[0-9a-fA-F]{3,8})')?\s*\]")
lines = []
for spk, q, txt, col in pat.findall(src):
    if spk and not (spk[0].isupper() or spk.startswith('? ')) or '/' in spk or (spk.isupper() and len(spk) < 4):
        continue
    if ' ' not in txt or len(txt) < 8 or '${' in txt and len(txt) < 20:
        continue
    lines.append((spk, txt.replace("\\'", "'"), col))

retired_speakers = {'Aevyron', 'Ember', 'Vymorgath'}
retired_text = re.compile(r'\b(Aevyron|Vymorgath|EMBER)\b|^Ember[!,.]')  # Nyxara was once called Ember
colours = collections.defaultdict(collections.Counter)
for spk, txt, col in lines:
    where = f'{spk or "(narration)"}: "{txt[:60]}"'
    if spk == 'Kiro' and col and not re.match(r'^Kyu[!?.,~…\s]*.*\(.+\)', txt):
        fails.append('Kiro must only say "Kyu (meaning)" -> ' + where)
    if spk in retired_speakers:
        fails.append('Retired name as speaker -> ' + where)
    if retired_text.search(txt):
        fails.append('Retired name in text -> ' + where)
    if re.search(r'\S  +\S', txt):
        warns.append('Double space -> ' + where)
    m = re.search(r'\b(\w{2,})\s+\1\b', txt, re.I)
    if m and m.group(1).lower() not in ('kyu', 'no', 'not', 'ha', 'very', 'so', 'run', 'go', 'that', 'had'):
        warns.append(f'Repeated word "{m.group(1)}" -> ' + where)
    if spk in ('Vaelzareth', 'Young Vaelzareth') and re.search(r"\b(watched|looked at|glowing|glow)\b", txt, re.I):
        warns.append('Vaelzareth is blind: check sight wording -> ' + where)
    if txt.count('(') != txt.count(')'):
        fails.append('Unbalanced brackets -> ' + where)
    if re.search(r'\w \.(?!\.)|\w ,', txt):
        warns.append('Space before punctuation -> ' + where)
    if spk and col:
        colours[spk][col.lower()] += 1
for spk, c in colours.items():
    if len(c) > 1:
        main, n = c.most_common(1)[0]
        odd = [k for k in c if k != main and c[k] / sum(c.values()) < .25]
        if odd:
            warns.append(f'{spk} usually uses {main} but also {", ".join(odd)}')

# ---- runtime checks ----
speakers = sorted({s for s, _, _ in lines if s})
longest = sorted(lines, key=lambda l: -len(l[1]))[:20]
SEED = "(()=>{let a=1234567;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})()"

ANCHOR = 'let dotHit=false,parT=0;const BOTHB'
if ANCHOR not in src:
    print('FAIL eval hook anchor missing; update qa/lint.py'); sys.exit(1)
test_path = os.path.join(os.path.dirname(path), '._lint_build.html')
open(test_path, 'w', encoding='utf-8').write(src.replace(ANCHOR, 'window.__e=function(c){return eval(c)};' + ANCHOR, 1))
E_ = lambda pg, code: pg.evaluate('(c)=>__e(c)', code)

with sync_playwright() as p:
    b = p.chromium.launch()
    # portraits + box fit
    for vw, vh, label in ((390, 844, 'portrait'), (844, 390, 'landscape')):
        pg = b.new_page(viewport={'width': vw, 'height': vh})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
        pg.goto('file://' + test_path)
        pg.wait_for_timeout(1500)
        if label == 'portrait':
            pg.evaluate('(sp)=>{window.__sp=sp}', speakers)
            missing = E_(pg, "window.__sp.filter(n=>{try{return !portraitKind(n)}catch(e){return false}})")
            for n in missing:
                warns.append(f'No portrait for speaker "{n}"')
        pg.evaluate('(ls)=>{window.__ls=ls}', [list(l) for l in longest])
        bad = E_(pg, """(()=>{const ls=window.__ls;const out=[];try{state='start';startNew('P');cine=null}catch(e){}for(const [s,t,c] of ls){try{dlg=null;dlgQ=[];state='play';dialog([[s,t,c||'#fff']]);dlg.n=dlg.full.length;document.getElementById('dTxt').textContent=dlg.full;
          const bx=document.getElementById('dBox').getBoundingClientRect(),sp=document.getElementById('dSpk');
          if(bx.top<0||bx.bottom>innerHeight+1||bx.right>innerWidth+1)out.push('box off-screen: '+(s||'(narration)')+': '+t.slice(0,50));
          if(sp.scrollWidth>sp.clientWidth+2)out.push('name too long for box: '+s);
          if(bx.height>innerHeight*(innerWidth>innerHeight?.86:.62))out.push('box covers most of the screen: '+(s||'(narration)')+': '+t.slice(0,50));}catch(e){out.push('dialog error: '+e.message)}}
          dlg=null;dlgQ=[];document.getElementById('dlgOv').hidden=true;return out})()""")
        for x in bad:
            fails.append(f'[{label}] {x}')
        for e in errs:
            fails.append(f'[{label}] page error: {e}')
        pg.close()

    # visual regression on key screens
    os.makedirs(base_dir, exist_ok=True)
    from PIL import Image, ImageChops
    shots = {
        'menu': "1",
        'dialog': "state='start';startNew('P');dlg=null;dlgQ=[];cine=null;state='play';dlg=null;dialog([['Aurelith','A steady test line for the dialogue box, long enough to wrap onto a second line.','#ffd27a']]);dlg.n=dlg.full.length;document.getElementById('dTxt').textContent=dlg.full;1",
        'pause': "state='start';startNew('P');dlg=null;dlgQ=[];cine=null;document.getElementById('dlgOv').hidden=true;state='play';try{togglePause()}catch(e){try{pause()}catch(e2){}};1",
    }
    for name, js in shots.items():
        for vw, vh, lab in ((390, 844, 'p'), (844, 390, 'l')):
            ctx = b.new_context(viewport={'width': vw, 'height': vh})
            ctx.add_init_script(SEED)
            pg = ctx.new_page()
            pg.clock.install(time=1700000000000)
            pg.goto('file://' + test_path)
            pg.clock.run_for(1500)
            try:
                E_(pg, js)
            except Exception as e:
                warns.append(f'snapshot {name}: {str(e)[:80]}')
            pg.clock.run_for(800)
            f = os.path.join(base_dir, f'{name}-{lab}.png')
            tmp = f'/tmp/lint-{game}-{name}-{lab}.png'
            pg.screenshot(path=tmp)
            ctx.close()
            if update or not os.path.exists(f):
                Image.open(tmp).convert('RGB').resize((vw // 3, vh // 3)).save(f)
                continue
            a = Image.open(f).convert('L')
            c = Image.open(tmp).convert('RGB').resize((vw // 3, vh // 3)).convert('L')
            d = ImageChops.difference(a, c).point(lambda v: 255 if v > 48 else 0)
            changed = d.histogram()[255] / (a.width * a.height)
            if changed > .06:
                warns.append(f'Screen "{name}" ({"portrait" if lab=="p" else "landscape"}) changed {changed*100:.0f}% from baseline: check it ({tmp})')
    b.close()
os.remove(test_path)

print(f'Dialogue lines checked: {len(lines)}, speakers: {len(speakers)}')
for x in fails[:30]:
    print('FAIL', x)
for x in warns[:30]:
    print('WARN', x)
print(f'RESULT: {len(fails)} fail, {len(warns)} warn')
sys.exit(1 if fails else 0)
