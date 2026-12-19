# Automatic QA and improvement playbook

A scheduled task follows this file every few hours. Humans can follow it too.

## Repos and copies (all must stay in sync)
| Repo | Game file(s) | Live |
|---|---|---|
| KiroHamtaro/kiro-storm-fields (public) | `index.html`, and its app copy `app/index.html` | kirohamtaro.github.io/kiro-storm-fields/ and /app/ |
| KiroHamtaro/kiro-storm-fields-app (private) | `index.html` (app shell around the same game) | built by the owner's Mac watcher |
| KiroHamtaro/kiro-2-divine-ascension (public) | `dist/index.html`, copied to `docs/` | kirohamtaro.github.io/kiro-2-divine-ascension/docs/ |
Storm Fields artifact: slug `e9f23ff2-7b88-4946-9f79-c2c6080895aa` (shared publicly; republish with `index.html` + `anime-score.js`).

The app copies differ from the main game only in the app shell (title, manifest, service-worker registration, update button). Apply every game fix as a small string-replacement patch to **all** copies, never by copying one file over another. When an app copy changes, bump the cache name in its `service-worker.js` (`kiro-storm-fields-…` / `kiro2-v…`).

## Step 1: is there anything new? (cheap exit)
For each public repo: `git fetch origin main`, compare `origin/main` with branch `origin/qa-pass` (`git fetch origin qa-pass`). Private app repo follows the public game. If all equal and no `qa/BACKLOG.md` item is open, stop and report "No changes".

## Step 2: tiered checks (stop at the first failing tier)
`sh qa/run_all.sh index.html` (Storm Fields) and `sh qa/run_all.sh dist/index.html` from the Kiro 2 repo. Tier 3 runs only for Storm Fields.
Risk-based focus: read `git diff qa-pass..origin/main --stat` and spend extra probes on what changed (dialogue → lint; combat → gameplay; UI/CSS → screenshots in portrait 390×844 and landscape 844×390).

What the tiers catch (industry practice → our check):
- Smoke/CI tests on every change → tier 1 (syntax, targeted reliability tests, Kiro 2 divine tests).
- Content lint (localisation-style QA) → `qa/lint.py`: Kiro only says "Kyu (meaning)", retired names, text hygiene, speaker colours, portraits, dialogue box fits phone portrait + landscape.
- Visual regression with frozen clock and seeded randomness → `qa/lint.py` screenshots vs `qa/baseline/`. A WARN "changed N%" means look at the image; if the change is intended, rerun with `--update-baseline` and commit the new baseline.
- Automated play bots and soak tests → tier 3 story playthroughs and long session (errors, stuck states, frame spikes).

## Step 3: fix
- Fix only real bugs and glitches: errors, stuck states, overflowing or mismatched boxes, wrong colours or names, dialogue that breaks canon, frame spikes.
- Keep canon (`STORY.md`), approved art, names, voices, skill numbers and saves. Kiro only says "Kyu (meaning)". Original designs only.
- Kiro 2 must stay separate from the Kiro 1 repos (see its `AGENTS.md`) and pass its own tests.
- Rerun the failing tier, then all tiers, before uploading. Never claim a pass without the output.

## Step 4: improve (only when all checks pass)
Take the top open item in `qa/BACKLOG.md` that fits in one run: smoothness, performance, readability, polish. No new story, characters or mechanics without the owner. Mark it done with the date.

## Step 5: upload and record
Commit as KiroHamtaro (`366124586+KiroHamtaro@users.noreply.github.com`), rebase on `origin/main`, push, then move the marker branch: `git push -f origin origin/main:refs/heads/qa-pass` (tags are blocked by the proxy). Republish the artifact if Storm Fields changed. Report in 5 lines or fewer: what changed, what was checked, what was fixed, what is next.

## Owner's choices (19 Dec 2026), which override anything above
- **Timing:** every 4 hours. **Notify only when something changed**: if nothing changed, end with exactly "KIRO QA: no changes" and nothing else.
- **Scope:** bugs + polish + **approved ideas**. Build only ideas the owner approved (listed under "Approved ideas" in `qa/BACKLOG.md`). Never invent new story, characters or mechanics on your own.
- **Big changes ask first:** a fix or idea over ~50 changed lines, or anything touching saves or the save format, goes on a branch `proposal/<short-name>`; push the branch, describe it in the report, and do not merge until the owner says yes.
- **Old saves must load:** `qa/saves.py` (in tier 2). Only re-record fixtures with `--make` after an approved save-format change.
- **Visual changes:** when `qa/lint.py` flags a screen, do not update the baseline yourself. Send the owner the before (baseline) and after images with SendUserFile and ask; record it under "Waiting for owner" in the backlog.
- **Video for visual changes only:** when art, effects or UI changed, record a 10–20 s clip of the changed moment (step the page clock, capture canvas frames as JPEG, encode H.264 with ffmpeg at -preset veryfast, 390×844 or 844×390) and send it with SendUserFile.
- **Sync games:** shared bugs and art fixes in Storm Fields are also applied to Kiro 2 when the same code exists there; story and combat changes stay separate unless the owner says so.
- **Changelog:** add a dated entry to `CHANGELOG.md` in each repo you change (plain words, newest first).
- **README:** keep play/install links current.
- **Difficulty:** bot playtests (see backlog item) measure time-to-win and damage taken per boss; flag bosses far off target in the report, and change numbers only as an approved idea.
- **Marketing drafts:** after a big update (new story, secret, mechanic or art), prepare a social caption and one screenshot and send them to the owner. Never post anything.
- **Story notes:** keep `STORY.md` updated with every story or dialogue change.
