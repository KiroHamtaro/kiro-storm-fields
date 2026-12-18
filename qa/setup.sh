#!/bin/sh
# Prepares the QA scripts. Run from the repo root: sh qa/setup.sh
# Copies the game to /home/claude/storm-fields.html, builds the test build /tmp/sfd.html
# (with a window.__e eval hook), and copies the scripts into /tmp, where they expect to live.
set -e
mkdir -p /home/claude
cp index.html /home/claude/storm-fields.html
for f in anime-score.js icon.svg icon-180.png; do [ -f "$f" ] && cp "$f" /home/claude/ && cp "$f" /tmp/; done
cp qa/*.py /tmp/
python3 - <<'E'
s=open('/home/claude/storm-fields.html').read()
x='let dotHit=false,parT=0;const BOTHB'
assert x in s, 'eval hook anchor missing'
open('/tmp/sfd.html','w').write(s.replace(x,'window.__e=function(c){return eval(c)};'+x,1))
open('/tmp/chk.js','w').write(s[s.rfind('<script>')+8:s.rfind('</script>')])
E
node --check /tmp/chk.js && echo "syntax ok"
