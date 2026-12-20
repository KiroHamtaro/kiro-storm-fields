#!/bin/sh
# Tiered QA runner. Usage: sh qa/run_all.sh <game-html> [quick|full]
# Prints only failures and one summary line per tier, to keep output (and data use) small.
# Tier 1 (~10 s): syntax + targeted reliability tests (+ Kiro 2 divine tests).
# Tier 2 (~4 min): dialogue/visual lint + old saves still load + menus fit phone (fit.py) + buttons >= 44px (touch.py) + app copies load cleanly + apps open offline + browser gameplay suite.
# Tier 3 (~8 min, full only): 11 story playthroughs + long play session (Storm Fields engine).
G=${1:-index.html}; MODE=${2:-full}; QA=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$QA"); FAIL=0
cd "$ROOT"
python3 - "$G" <<'E' || FAIL=1
import sys;s=open(sys.argv[1]).read();open('/tmp/_chk.js','w').write(s[s.rfind('<script>')+8:s.rfind('</script>')])
E
node --check /tmp/_chk.js >/dev/null 2>&1 && echo "T1 syntax ok" || { echo "T1 FAIL syntax"; node --check /tmp/_chk.js 2>&1 | head -5; FAIL=1; }
[ -f tests/reliability.test.cjs ] && { node tests/reliability.test.cjs "$G" >/tmp/_rel.txt 2>&1 && echo "T1 reliability: $(tail -1 /tmp/_rel.txt)" || { echo "T1 FAIL reliability"; grep -iv "^pass\|^ok" /tmp/_rel.txt | head -8; FAIL=1; }; }
[ -f tests/divine.test.cjs ] && { node tests/divine.test.cjs "$G" >/tmp/_div.txt 2>&1; n=$(grep -vc "^PASS" /tmp/_div.txt); [ "$n" = 0 ] && echo "T1 divine ok" || { echo "T1 FAIL divine"; grep -v "^PASS" /tmp/_div.txt | head -8; FAIL=1; }; }
[ $FAIL = 1 ] && { echo "STOP: fix tier 1 first"; exit 1; }
timeout 300 python3 "$QA/lint.py" "$G" >/tmp/_lint.txt 2>&1 && echo "T2 lint: $(tail -1 /tmp/_lint.txt)" || { echo "T2 FAIL lint"; grep "^FAIL" /tmp/_lint.txt | head -10; FAIL=1; }
grep "^WARN Screen" /tmp/_lint.txt | head -5
timeout 240 python3 "$QA/taps.py" "$G" >/tmp/_tp.txt 2>&1 && echo "T2 taps: $(tail -1 /tmp/_tp.txt)" || { echo "T2 FAIL icon taps"; grep "^FAIL" /tmp/_tp.txt | head -6; FAIL=1; }
timeout 240 python3 "$QA/saves.py" "$G" >/tmp/_sv.txt 2>&1 && echo "T2 saves: $(tail -1 /tmp/_sv.txt)" || { echo "T2 FAIL old saves"; grep "^FAIL" /tmp/_sv.txt | head -6; FAIL=1; }
[ -f "$QA/appcheck.py" ] && [ -f app/index.html ] && [ "$G" = index.html ] && { timeout 200 python3 "$QA/appcheck.py" >/tmp/_app.txt 2>&1 && echo "T2 $(tail -1 /tmp/_app.txt)" || { echo "T2 FAIL app copies"; grep "^FAIL" /tmp/_app.txt | head -6; FAIL=1; }; }
[ -f "$QA/offline.py" ] && [ -f app/service-worker.js ] && [ "$G" = index.html ] && { timeout 200 python3 "$QA/offline.py" >/tmp/_off.txt 2>&1 && echo "T2 $(tail -1 /tmp/_off.txt)" || { echo "T2 FAIL offline"; grep "^FAIL" /tmp/_off.txt | head -6; FAIL=1; }; }
[ -f "$QA/fit.py" ] && { timeout 200 python3 "$QA/fit.py" "$G" >/tmp/_fit.txt 2>&1 && echo "T2 $(tail -1 /tmp/_fit.txt | sed 's/RESULT: //')" || { echo "T2 FAIL menus fit"; grep "^FAIL" /tmp/_fit.txt | head -6; FAIL=1; }; }
[ -f "$QA/touch.py" ] && { timeout 200 python3 "$QA/touch.py" "$G" >/tmp/_tch.txt 2>&1 && echo "T2 $(tail -1 /tmp/_tch.txt | sed 's/RESULT: //')" || { echo "T2 FAIL touch targets"; grep "^FAIL" /tmp/_tch.txt | head -6; FAIL=1; }; }
[ -f tests/gameplay.py ] && { timeout 450 python3 tests/gameplay.py "$G" >/tmp/_gp.txt 2>&1; n=$(grep -vc PASS /tmp/_gp.txt); [ "$n" = 0 ] && echo "T2 gameplay ok" || { echo "T2 FAIL gameplay"; grep -v PASS /tmp/_gp.txt | head -10; FAIL=1; }; }
[ "$MODE" = quick ] && { [ $FAIL = 0 ] && echo "RESULT PASS (quick)" || echo "RESULT FAIL"; exit $FAIL; }
if [ -f "$QA/tall.py" ] && [ -f "$QA/setup.sh" ] && [ "$G" = index.html ]; then
  sh "$QA/setup.sh" >/dev/null 2>&1
  (cd /tmp && timeout 560 python3 tall.py 2>&1 | awk '{print $1, $NF}' > /tmp/_tall.txt)
  if grep -qv '\[\]$' /tmp/_tall.txt; then echo "T3 FAIL story playthroughs"; grep -v '\[\]$' /tmp/_tall.txt | head; FAIL=1; else echo "T3 story playthroughs ok ($(wc -l < /tmp/_tall.txt) scenarios)"; fi
  (cd /tmp && timeout 240 python3 tsoak.py 2>&1 | tail -1 > /tmp/_soak.txt); grep -q "errors: \[\]" /tmp/_soak.txt && echo "T3 long session ok" || { echo "T3 FAIL long session"; cat /tmp/_soak.txt; FAIL=1; }
fi
[ $FAIL = 0 ] && echo "RESULT PASS" || echo "RESULT FAIL"; exit $FAIL
