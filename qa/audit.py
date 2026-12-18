src=open('/tmp/tall.py').read();exec(src.split("\nsc=[")[0])
from playwright.sync_api import sync_playwright
import json,re
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/sfd.html');pg.wait_for_timeout(500)
  d=pg.evaluate("""__e(`(()=>{const o=[];const walk=(v,path)=>{if(Array.isArray(v)){if(v.length&&Array.isArray(v[0])&&typeof v[0][1]==='string'){v.forEach((l,i)=>{if(Array.isArray(l))o.push([path,i,l[0]||'',String(l[1])])})}else v.forEach((x,i)=>walk(x,path+'['+i+']'))}else if(v&&typeof v==='object')for(const k in v)walk(v[k],path+'.'+k)};walk(L,'L');if(typeof KARR!=='undefined')walk(KARR,'KARR');return JSON.stringify(o)})()`)""")
  b.close()
rows=json.loads(d);open('/tmp/lines.json','w').write(d);print(len(rows),'lines')
iso=re.compile(r"\b(the|this|that|a|our|little|old|great|young|small|grinning)\s+(dragon|genie|phoenix|squirrel|demon lord|seneschal|host|king|queen|lord|cloud|nimbus|ember|kiro)\b[^.!?]{0,60}?\b(it|its|itself)\b",re.I)
for path,i,sp,t in rows:
  s=sp.strip()
  if s=='Kiro' and not t.startswith('Kyu'): print('KIRO-NOKYU',path,i,t[:150])
  if s in('','Narrator') and re.match(r'^Kyu',t): print('NR-KYU',path,i,t[:150])
  if s=='' and re.search(r'^\(?Kiro (says|squeaks|chirps|replies)',t): print('NR-SPEECH',path,i,t[:150])
  if s not in('Kiro',) and re.match(r'^Kyu',t) : print('OTHER-KYU',path,i,s,t[:120])
  m=iso.search(t)
  if m: print('IT?',path,i,s,'|',m.group(0)[:120])
  for name in ['Kiro','Aurelith','Vaelzareth','Dravoryn','Ember','Nimbus','Seneschal']:
    if re.search(name+r"\b[^.!?\"]{0,40}\b(it|its)\b(?! (is|was|will|seems|does|looks|has|feels|matters))",t) and name!=s: pass
