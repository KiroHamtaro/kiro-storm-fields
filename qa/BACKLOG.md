# Improvement backlog (top = next)

Small, safe improvements the automatic QA run may take one at a time when all checks pass.
Never change canon, names, approved art or numbers without the owner.

- [x] Frame-time budget: measure the 95th-percentile frame time in the busiest boss fights (Hell, Void, Fusion All) on a 390×844 page; if over 20 ms, find and trim the heaviest draw step.
  Done 2026-12-19: heaviest step was shadows drawn into the 640×640 offscreen sprite canvas in `lit()`; now clipped to the sprite's own size (visually identical). Headless software-render draw p95: Hell 145→85 ms, Void 138→74 ms, Fusion 75→52 ms. Also applied to Kiro 2.
- [ ] Frame-time follow-up: headless draw p95 is still above 20 ms (software rendering, not a real phone). Measure on a real iPhone/Android in the same fights before trimming anything else; next heaviest steps are hero sprite redraws (Dravoryn, Kiro's orbiting orbs with shadowBlur).
- [x] QA tooling: tier 3 (tall.py / tsoak.py) counts the blocked fonts.googleapis.com request (`net::ERR_TUNNEL_CONNECTION_FAILED`) as a game error in network-restricted sandboxes, so it always reports FAIL there; ignore that one resource error. Also `run_all.sh` uses fixed /tmp files, so never run the two games' checks in parallel.
  Done 2026-12-19: tall.py and tsoak.py now skip only a tunnel-failed console error whose URL is Google Fonts; all other errors still count. Tier 3 passes in the sandbox (11 scenarios + long session). Parallel-run note still applies.
- [ ] Bot playtests for difficulty: build `qa/balance.py` that fights each main boss with a fixed build and records time-to-win and damage taken; save results to `qa/balance.json` and report outliers. (Measuring only; no number changes.)
- [ ] Give "Nimbus" and "The Storm Cloud" dialogue a portrait (reuse the existing cloud art), flagged by `qa/lint.py`.
- [ ] Review speaker colour variants flagged by `qa/lint.py` (Aurelith, Nyxara, The Masked Host, The Shadow, A Voice); keep intentional ones, unify accidental ones.
- [ ] Check every menu and overlay fits phone landscape 844×390 (pause, settings, atlas, sanctuary), not just the dialogue box.
- [ ] Offline check: both app links install, cache, and open with the network off after each cache-name bump.
- [ ] Touch targets: every on-screen button at least 44×44 px on a 390-wide screen.

## Approved ideas
(The owner moves ideas here from `qa/IDEAS.md`. Build top first.)

## Waiting for owner
(Visual changes and proposals that need a yes.)
