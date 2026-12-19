# Storm Fields QA

Run `sh qa/setup.sh` from the repo root first. It copies `index.html` to `/home/claude/storm-fields.html`, builds `/tmp/sfd.html` (the test build with an eval hook) and copies these scripts to `/tmp`. Then run each script from `/tmp` with `python3` (Playwright + Chromium).

After editing the game, edit `/home/claude/storm-fields.html`, then rerun the build part of `setup.sh` (or copy it back to `index.html` and rerun `setup.sh`).

| Script | What it checks | Pass looks like |
|---|---|---|
| `tall.py` | 11 first-run story scenarios (`fresh` … `unified-tmu`) | each scenario ends with `[]` (no page errors) |
| `tsoak.py` | long play session | `errors: []` |
| `audit.py` | every dialogue line: Kiro must start with "Kyu", narration must not be Kiro speech, characters not called "it" | only the two known-OK lines: `L.solH2 3` ("KYU!") and `L.n2Gift 7` ("Kiro, Heart of the Balance") |
| `tn3.py` | New Game+ Acts 4–8 | last line `[]` |
| `tn6.py` | Hollow Crown (Nyxara's Act II) | ends without errors |
| `thw.py` | Nyxara's Act finale with fight beats | reaches `"st":"done"` |
| `tuh2.py` | The Undivided Heart act | every step `True`, `done True` |
| `tpet.py` | Storm Cloud only in New Game+ | cloud absent in first run, present in NG+ |
| `rgem.py`, `rport.py`, `rps.py`, `rps2.py`, `msz.py` | renders (customisation, portraits, pause screen, human-form sizes) to PNGs in `/tmp` for visual checks | look at the images |
| `balance.py [boss…]` (run from repo root) | bot fights each main boss; time-to-win, damage taken (× max HP); writes `qa/balance.json` when run for all bosses | each line has `win True`; flags NO WIN / SLOW / FAST against the target |
| `ks.py key1 key2` | prints dialogue scenes from `L` | — |

Also run the repo's own checks: `python3 tests/gameplay.py` (every line should say PASS) and `node tests/reliability.test.cjs`.
