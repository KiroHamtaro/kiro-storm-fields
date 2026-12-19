# Improvement backlog (top = next)

Small, safe improvements the automatic QA run may take one at a time when all checks pass.
Never change canon, names, approved art or numbers without the owner.

- [ ] Frame-time budget: measure the 95th-percentile frame time in the busiest boss fights (Hell, Void, Fusion All) on a 390×844 page; if over 20 ms, find and trim the heaviest draw step.
- [ ] Give "Nimbus" and "The Storm Cloud" dialogue a portrait (reuse the existing cloud art), flagged by `qa/lint.py`.
- [ ] Review speaker colour variants flagged by `qa/lint.py` (Aurelith, Nyxara, The Masked Host, The Shadow, A Voice); keep intentional ones, unify accidental ones.
- [ ] Check every menu and overlay fits phone landscape 844×390 (pause, settings, atlas, sanctuary), not just the dialogue box.
- [ ] Offline check: both app links install, cache, and open with the network off after each cache-name bump.
- [ ] Touch targets: every on-screen button at least 44×44 px on a 390-wide screen.
