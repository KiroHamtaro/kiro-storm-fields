src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/sfd.html');pg.wait_for_timeout(500)
  for k in sys.argv[1:]:
    print('=== '+k);print(pg.evaluate("__e(`(L['"+k+"']||[]).map((l,i)=>i+' '+(l[0]||'NR')+': '+l[1]).join('\\\\n')`)"))
  b.close()
