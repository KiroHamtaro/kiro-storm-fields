# Changelog

## v59-qa36 (2027-01-02)
- **No boss fight drags:** in the Chronicle, every boss watches how fast the party is really hurting it (gear, forms and friends included). If the fight is on course to run past about 3 minutes, its remaining health shrinks so the rest of the fight takes a fair time. It never makes a boss tougher. Scripted fights (the Masked Host, the Father, the Shadow) keep their own rules.
- A story-text check across all 591 Chronicle lines: Kiro only ever says "Kyu (meaning)", no line is too long, and every speaker has a colour.

## v59-qa35a (2027-01-02)
- QA: the first-time "Red on the ground" tip in the Bramblejaw fight showed twice (as "×2"); it now shows once. App cache v59-qa35a. All tiers pass.

## v59-qa35 (2027-01-02)
First five minutes, tested by playing as a brand-new buyer on a phone and on PC:
- **Playing within about 10 seconds** on every device. The opening is now 5 lines (narrator, the two hands, the Voice and the three seeds, Kiro waking) instead of a long cinematic and about 20 lines on PC. Chapter 1 opens in 3 lines; the Measuring Willow scene became the first walk-to quest.
- **Zapping in the first minute:** Chapter 1 starts with 5 thorn-slimes right next to Kiro and a one-line hint that walking near them is enough.
- **Bosses tell you to finish them:** "TAP THE BOSS for the FINAL BLOW!" appears when a boss is waiting for its final blow. In Book I (the demo) the blow lands on its own after a few seconds if you don't tap.
- **Book I bosses sized to a new player:** Bramblejaw, the Storm Roc and the Guardian Angel have their health set from Kiro's damage, so each fight takes about a minute instead of many. Bramblejaw no longer summons, hits softer, tires over time and only uses red marks (with a first-time hint); lanes arrive in Chapter 2 and rings in Book II.
- **Fainting in Chapter 1 costs nothing:** you keep your kills and defend-quest progress, and a boss you hurt stays hurt.
- **Calmer Chapter 1 defence** (fewer, weaker creatures) and silk-leaves closer to town.
- **Cleaner early screen:** the long stat line and the companion "where to find" buttons are hidden until they matter.
- The start menu now pitches the game instead of spoiling it.

## v59-qa34 (2027-01-02)
- The Chronicle, Book V: a new chapter, **The Hollow He Never Looked For**. When Nyxara's Act reaches Ashgrim's Hollow, Dravoryn finds the grave of the teacher he sent away: "The one who used to sit with the eggs, little ember. If he had not, I would never have known how to sit with you." Book V now has 5 chapters (26 in all).
- Chapters that a save has already passed are skipped cleanly.
- Marketing: marketing/POSTING_PLAN.md, a dated daily posting plan for the seven TikTok clips.
- QA (2 Jan): all three tiers pass on this build. New gameplay test plays the Hollow chapter in Ashgrim's Hollow (it must not start in the Unified World, must show Dravoryn's line at the grave, then move on to The Way Home). The private app's sync proposal is refreshed to this build.

## v59-qa33 (2027-01-02)
- **The Chronicle, Book V: The Ember and the Crown.** The whole first journey is now told as a novel in five Books and 25 chapters.
  - **An Egg Wants Warmth** (the emotional peak): the egg found in the Unified World is too cold to hatch. Kiro builds a nest, Aurelith warms it with the candle flame from Lantern Night, Vaelzareth sings it Nell's lullaby, and Dravoryn curls round it the way his teacher Ashgrim once did. It still does not hatch, until Kiro, the smallest, curls up beside it. Dravoryn names her softly: Nyxara, night that is not lonely.
  - **Unfinished:** Aurelith passes Queen Auralis's words on to Nyxara ("You are not useless. You are unfinished"), Vaelzareth teaches her to listen, and Kiro takes her hunting for the smallest treasures. "You are small. And everything started with you."
  - **The Way Home** and **The Measuring Willow:** after the Celebration Garden, Kiro goes home to Acornhollow, and everyone from every town comes too. His notch has not moved. One by one, every friend carves a notch beside it.
- The Chronicle journal now covers every chapter, and there is an End of Book card for each Book.

## v59-qa32 (2027-01-02)
- **The Chronicle, Book IV: The Seneschal's Archive** (9 chapters, from the dry spring through the Void, the three memories, Cloudrest, the Campfire and the Origin).
  - **The Year the Sky Burned**, at last: in Aurelith's memory, after Queen Auralis falls, she sets every cloud alight for a year to flush out the traitors and never looks down. The shepherd camp of Highfold burns with its flock. A girl named Wren survives, swears she will never forgive, and says someone else will have to. Wren founded Cloudrest.
  - **What Cloudrest Remembers:** Kiro takes Aurelith back to Cloudrest on Lantern Night. She tells Cirra the truth, lights every lantern with a flame no bigger than a candle, and Cirra forgives her at Wren's mark on the Highest Peak.
  - Dravoryn's memory: Kiro asks the Last King the questions nobody ever asked. "Are you happy, little king?" Ashgrim, the teacher he sent away, is named.
  - Vaelzareth's memory: Kiro tells him the colour of the sunset for the first time in sixty years.
  - The Campfire: Dravoryn asks Kiro if he is happy, and Kiro realises he has not thought about being small for days.
  - Two Hands: after the Shadow, Kiro knows whose hands held him before the meadow.
- Chapters can now take place outside towns (the Void and the memories).
- Book V (the Unified World to the Celebration Garden) still plays at the classic pace for now.

## v59-qa31 (2027-01-02)
- **The Chronicle, Books I to III.** New first-run games on Slot 1 now tell the story as a novel in Books and chapters (see CHRONICLE.md).
  - Book I, The Smallest Squirrel (4 chapters, Forgotten Meadow and Sky Land): the towns of Acornhollow and Cloudrest.
  - Book II, What the Blind Hear (5 chapters, Dark Land and Blossom Field): Mosshollow, where blind Nell lives, and the Lotus Temple, where a fox offers to make Kiro tall.
  - Book III, The Dragon Made of Stone (3 chapters, Hell Land): Ashforge, the town that forges Hell's chains, where Kiro spends his precious water on a child turning to stone.
  - Each chapter has a chapter card with an epigraph, an opening scene, villagers, main quests (talk, gather, defend, reach, boss), side quests and a closing scene. The classic beats (the Sky Key, Aurelith, the Guardian Angel, Vaelzareth, the Slime King, the sacred spring, Dravoryn, the Demon Lord) now wait until each chapter's quests are done.
- New boss: Bramblejaw, the Thorn Badger. The Storm Roc now guards the Sky Key.
- Hard but fair: in the Chronicle, bosses telegraph three attacks (red marks, lanes and rings with a safe gap) that each cost a quarter of Kiro's health. Towns are safe and heal. Fainting halves the current quest's progress.
- The Story So Far: a journal in the pause menu with each finished chapter's summary and the current goals.
- Books IV and V (from the dry spring to the Celebration Garden) still play at the classic pace for now.
- Older saves and New Game+ keep the classic pacing.

## v59-qa30 (2027-01-01)
- Pause screen: the hero names under the figures now use the dialogue colours. Vaelzareth is dark red, Dravoryn purple, Nyxara pink.
- Boss fights: the status chips (Burn, Sealed, TAP to finish) now sit above the boss name, instead of sliding under the bottom-left buttons and the "boss ready" badge.
- White screen flashes are capped while Ultimate Kiro, Unbound or the Final Unbound is out, so stacked skills no longer turn the whole screen white.

## v59-qa29 (2027-01-01)
- Twice as many enemies come at Kiro while he is Ultimate Kiro, the Unbound Storm or the Final Unbound, so his strongest forms have more to cut through.
- The Final Unbound's sword aura comes every 7 s (was 8) and drags enemies in its way toward its path.
- Black Field EX explosions catch enemies nearby, who explode in turn, so they chain.

## v59-qa28 (2027-01-01): Kiro: Before the Gods
- Storm Fields is now **Kiro: Before the Gods**, the commercial edition, at the same link with the same saves.
- Game Options on the pause panel: Difficulty (Normal, Hard, Storm), 34 achievements, Controls (rebindable keys and controller support for Xbox, PlayStation and Steam Deck), Save backup to a file and restore, Report a problem (a copyable log), and About.
- The app is renamed Kiro: Before the Gods.

## v59-qa27 (2027-01-01)
- The Final Unbound's sword aura is now a thick blade slash: a solid crescent blade, thick in the middle with razor tips, filled with glowing amethyst light so it reads on dark ground. It has rippling flame strands, flame tongues off the back, a white-hot edge, a violet bloom and three fading afterimages.

## v59-qa26 (2027-01-01)
- Split Attack sounds: the slash is a held breath of silence and then one deep tearing crack. The chains are ghostly echoing clinks that end in one heavy lock. The fear is a low eerie whisper as the eye opens, fading as they run. All are about as loud as his other skills.

## v59-qa25 (2027-01-01)
- The Final Unbound's two splits are now called the Split Attacks. One side takes instant death (100% of its health). The other takes 300x or 50% of its health, whichever is more.
- Survivors are bound in violet chains for 3 s, held still with no ice. Then they run from Kiro in fear for 4 s, marked by an all-seeing eye like Vaelzareth's.

## v59-qa24 (2026-12-31)
- Zillion Cuts now lasts exactly as long as Thousand Cuts (3 s): the eclipse shows for 1.5 s, then the dead sun for 1.5 s, and their poison and burn are extra damage on top. It no longer freezes enemies for 10 s.
- The Final Unbound's splits (horizontal and vertical) strike every enemy. Only those that survive the hit are bound for 3 s, held still under violet bands, with no ice.
- Black Field EX: an enemy explodes the moment the field first hurts it, then every 0.2 s.

## v59-qa23 (2026-12-31)
- Sword aura redrawn as living flame: dozens of rippling strands form a tapered crescent (deep violet smoke at the back, glowing amethyst through the middle, a white-hot edge), with a soft bloom, flame tongues, smoke and embers trailing behind.
- The sword aura's full heal, regeneration and shield now trigger when it touches Kiro or a teammate (not an enemy).
- Black Field shows its cooldown like the other skills: name on top, big seconds. The kill count is gone from the button.
- The stolen power line is smaller and quieter.

## v59-qa22 (2026-12-31)
- Black Field EX: after 100,000 defeated as the Final Unbound (counted across every time), Black Field becomes Black Field EX. Enemies it touches explode for 20% of their health every 0.2 s.
- With EX, the Ultimate Kiro button cycles: Ultimate Kiro, Unbound Ultimate, Final Unbound, End Ultimate.
- Stolen power: enemies that die in Black Field EX, and everything the sword aura touches, give the Final Unbound more damage and toughness (+0.05% each, +5% per boss). It only works as the Final Unbound and is kept for next time. Shown under the objective.
- Zillion Cuts calls 4 more eclipses and 4 more dead suns across the map that curse and sap like his orbiting ones.
- The screen-splitting slash is followed by a vertical split (left from right).
- Sword aura, every 8 s: a dark purple flame blade (5 cm long, 2 cm thick) drifts for 3 s, then tears to the edge of the map. 10,000x every 0.1 s on touch, plus 500x every 0.1 s for 10 s. Its first hit heals the whole party to full, regenerates 50% every 0.5 s for 5 s, and gives Kiro a shield worth 100% of his health for 5 s. It is drawn over everything; Kiro shows faintly on top.

## v59-qa21 (2026-12-31)
- Unbound Storm and the Final Unbound are now the same size as Ultimate Kiro everywhere: in Character Customisation (the preview sits lower so the wings fit), in the pause screen, in dialogue portraits and in scenes and gameplay.

## v59-qa20 (2026-12-31)
- Unbound Storm stands upright again. The two long arms are gone, and he has long dark red claws for nails instead.
- Scenes: the bottom-left buttons (Dismount, Forms, Trinity Summon, Fusion All, Ultimate Kiro) and the attack buttons hide during cutscenes and dialogue.
- Zillion Cuts: the Final Unbound stays visible in the middle with strong outlines, and enemies show faintly over the eclipse and dead sun.
- The Final Unbound's orbiting eclipses: on touch, 50% of the enemy's health once a second for 2 s, and a 10 s curse (cursed enemies cannot heal, violet ring).
- The Final Unbound's orbiting dead suns: on touch, 50% of the enemy's health once a second for 2 s, and Kiro heals exactly the health they take.
- Unbound Storm recharge: the button now counts to 1,000 (it still showed /9999), and every enemy defeated while it recharges counts, including instant kills.
- Heart of the Balance part 3 text now says 10,000 and how to tap into the Final Unbound.

## v59-qa19 (2026-12-30)
- Customisation: the Final Unbound's wings are no longer cut off at the top of the preview.
- The Final Unbound now has Unbound Storm's floating eclipses and dead suns around him, the same designs as Zillion Cuts and Black Field.
- The Final Unbound's awakening scene is rewritten: Ren begs Kiro not to open the sealed page, then admits every ending was a cage and lets him go.

## v59-qa18 (2026-12-30)
- The hero cards in the top-right corner no longer blink or shift: one place updates them, a change must last half a second, and each card keeps room for its bar.
- Bottom-left column, top to bottom: Dismount, Forms, Trinity Summon, Fusion All, Ultimate Kiro.
- Bosses only appear on open paths Kiro can walk to, with room around them; a boss pushed somewhere unreachable comes back to the nearest path.
- The Final Unbound no longer starts by itself. After 10,000 defeated in one Unbound Storm, the button above Thousand Cuts glows "Final Unbound · Tap!" and tapping it awakens him.
- Unbound Storm recharges after 120 s or 1,000 defeated, whichever comes first (was 9,999).
- Heart of the Balance part 3 goal is now 10,000.

## v59-qa17 (2026-12-30)
- Story missions: long scenes now take a break. After the first part, Kiro gets a short mission (defeat 120 enemies, 300 in New Game+, or any boss) shown under the objective, and the rest of the scene plays when it is done. Saved across reloads. Settings › Story missions turns it off.
- The boss bar no longer fades in and out when the number of bosses hovers around five.

## v59-qa16 (2026-12-30)
- Black Field: the falling ash now drifts at the same speed on every screen. On 120 Hz phones it was falling twice as fast.

## v59-qa15 (2026-12-30)
- Skill names are back on screen when used: OMNI SLASH (gold), THOUSAND CUTS OF SILENCE (red) and BLACK FIELD (violet) each show a large title for about 2 s, like Zillion Cuts.
- The Black Field is a quiet end of the world:
  - a still, deep-indigo dark with a pale dying moon;
  - ash drifting down like snow;
  - lava veins breathing slowly under the floor;
  - poison bubbles rising gently and popping into light;
  - fire rocks falling as slow embers with soft tails.

## v59-qa14 (2026-12-30)
- Final Unbound: Black Field works again from the Unbound button. An old tap guard was blocking it.
- Zillion Cuts shows its name on screen again, in a large solid title, while the eclipse and the dead sun play.

## v59-qa13 (2026-12-30)
- Fusion All defeats about twice as many: twice the zap targets (5 to 6 zaps plus the 3 extra zaps in seed form), Messiah Souls zap 40 at a time instead of 20, and Kiro's own hits while fused deal 4x. In a 20 s test it went from about 2,100 to about 4,700 kills.
- In the Final Unbound, Black Field takes over the Unbound button, with its timer and the kill count, in the button's usual colours.
- The dead suns are now quiet suns: dim and deep orange, with soft granulation, two sunspots and a faint corona.
- The big skill names (Thousand Cuts of Silence, Black Field, Zillion Cuts) no longer cover the battlefield.
- Upright phones: Forms, Ultimate Kiro, Cloud Nine, Trinity Summon and Fusion All stack in one column in the bottom-left corner.

## v59-qa12 (2026-12-30)
- Ultimate Kiro's blue hair is brighter, with crisp outlines and clear strand lines on the hair, the loose front strands and every lock of the ponytail. The same hair shows in the Final Unbound.
- New act: **Heart of the Balance**, right after the Purge, in three parts. The Purge now only lends Ultimate Kiro.
  - Each part has a scene, a kill goal in that form, a scene, a trial boss and a closing scene.
  - Part 1, Ultimate Kiro: 1,000 kills, then the Hollow Outline.
  - Part 2, Unbound Storm: 3,000 kills, then the Sealed One.
  - Part 3, the Final Unbound: 9,999 kills, then the Unchosen.
  - Saves that already had these forms keep them. NG+1's narrator no longer hands out Unbound Storm.
- Final Unbound:
  - It ends only with End Ultimate.
  - Thunder becomes **Zillion Cuts**: it gathers every chest on the map, a 10 cm eclipse then a dead sun fill the middle of the screen, and every enemy it cuts takes 100x poison and 100x burn every 0.5 s for 10 s and is frozen 10 s.
  - The Black Field button sits above the Unbound button.
  - Its damage is 10x and it takes a tenth of the damage.
  - Grey hair, a third eye on the forehead, and the right look in customisation and in dialogue portraits (no longer cut off).
- The Unbound button shows a 60 s countdown and the count to 9,999.
- Fusion All's 3 extra zaps go for off-screen enemies first.
- Dialogue and pause names: Vaelzareth dark red, Dravoryn purple, Nyxara pink.
- The Fusion All, Scales of Fate and Unbound buttons hide during scenes.
- The Forms buttons sit under the buff line, and move left when the first column is empty.
- Unified World, first journey: 1,000 defeated to find the egg, 1,000 more for the Masked Host, then 1,000 more until the Storm Cloud comes and the journey moves on to Ashgrim's Hollow.
- Lava glints are soft dots instead of short lines.

## v59-qa11 (2026-12-30)
- New act: **Bond of Legends**.
  - It starts when all three heroes are transformed while Nyxara is Crowned on the map.
  - Their powers become four threads (golden white, blood red, nightshade purple, dark violet) that knot into a swirling six-hued orb.
  - The five travel to **Before Time**, a new pale-violet land, and fight **Time Itself**, an hourglass boss.
  - The **Ethereal Queen** awakens and **Trinity Summon** unlocks. Saves that already had Trinity keep her.
  - Three new scenes.
- Ethereal Queen: four burning orbs (one per hero colour, a quarter of her size) circle her in heart-shaped orbits 8 cm wide. They hit twice a second, never grow, and every enemy they finish helps her galaxy orbs grow.
- Nyxara rests during Fusion All and Ultimate Kiro, and stays with Trinity.
- Fusion All:
  - The main attack adds 3 zaps that can hit anything on screen.
  - A Messiah Soul hit by Kiro's zaps deals 50% more and cools down 1 s faster per second of touch.
  - Scales of Fate also wipes every enemy at or below Kiro's level, all over the map, every 0.5 s of its 5 s.
- Unbound Storm: each Thousand Cuts of Silence has a 25% chance to add 15 s, or 50% if it defeated more than 100.
- New form: **The Final Unbound**.
  - It wakes after 9,999 defeated in one Unbound and lasts until you release him with the Unbound button.
  - Look: Ultimate Kiro with eight feathered angel wings, black devil horns, red-black armour with violet lines and dark skin. His blue hair and eyes are kept.
  - He uses the blade and the claws together, and his Sevenfold Dawn is six transparent black spirit copies.
  - Every 4 s a slash splits the screen in two: one half dies and the other freezes for ever. Bosses take 300x instead.
  - The new **Black Field** button: 10 s of a black map with a lava floor, poison bubbles and fire rocks. It hits for 1000x every 0.1 s with full penetration and block -100%, then needs 10 s to recharge.
  - It has an unlock scene, and it appears under Ultimate Forms in customisation and in the Atlas.

## v59-qa10 (2026-12-29)
- Dying faces now fit each kind of boss:
  - Snakes: slit eyes squeezed shut or rolled up, the jaw hanging open with two fangs, and a forked tongue lolling out.
  - Beasts and dragons: a lighter muzzle and nose, bared fangs, a snarl or a howl of pain, and the tongue hanging out. Dragons puff smoke from their nostrils.
  - Demons: glowing eyes that flicker and fade, and a jagged screaming maw full of teeth.
  - People and angels: the face from before.
  - Normal snakes and beasts get X eyes at the very end.
- The face takes the boss's own colour (the middle colour of the area around its face, not a single pixel), and its edge fades into the body, so it no longer looks like a sticker. Dark bosses get light lines so their faces still show.
- Cerberus no longer smiles as he dies: only the kind bosses do.
- Pause screen: tapping an option no longer hides it, or the rows around it, in the hidden Display box. This covers Ascended Forms, Party health bars and the other options.
- The "1 boss ready" counter no longer shows during dialogue or scenes.
- Ascended Forms unlock only from New Game+ 1. An old unlock left over from an earlier save, or from titles, no longer opens them on a first run.

## v59-qa9 (2026-12-29)
- Hades has his own look as the old King of Hell:
  - a black iron crown with one spire broken, and golden dragon horns curling from its sides;
  - a mantle of red dragon scales and a dragon-skull pauldron, gifts from his old friend Dravoryn;
  - a long white beard and hair, calm soul-fire eyes, an obsidian robe with glowing cracks, a cape lit with embers;
  - a bident topped with a soul flame, and another flame resting over his open hand.
- The Storm Elders now look like ancient grandfather storms: dark thunderheads with long white cloud beards, bushy brows, moustaches, glowing eyes, wrinkles and lightning flickering inside. The eldest wears a crown of three lightning bolts, one holds an old staff, and one has wind curls like ram horns.
- Hades and the Elders draw their own death faces, so their smiles fit their new looks.
- Boss collapse smoke is softer: fewer, rounder bits of rubble and smoother puffs, with no line-like streaks.

## v59-qa8 (2026-12-29)
- Boss death animations, played in place while the fight goes on:
  - Normal bosses (2.5 s): a blast, then they shake in pain and collapse like a falling building into smoke and rubble.
  - Angel bosses: light pierces out of the body again and again until it implodes in a flash.
  - Devil bosses: a dark tunnel opens behind them and shrinks them into nothing, then blinks shut.
  - Story bosses last 5 s: an agony face, then looking up in pain.
  - Kind bosses smile while they go: the Father, Hades, Ashgrim, and the ones who turn good (the Masked Host, Envy, Solvane, the Storm Elders).
  - At most 4 play in full at once; any others get a short fade, so big crowds stay smooth.

## v59-qa7 (2026-12-29)
- The Forms and Cloud Nine buttons moved out of the joystick area: under the stats card on upright screens and beside it on sideways ones. Opened forms appear in a small grid: Trinity Summon and Fusion All, with Ultimate Kiro under Fusion All. On short phones Ultimate Kiro goes at the end of the top row so nothing reaches the joystick. ATLAS and pause slide aside if anything would cover them. Ultimate Kiro's button is now 44 px tall too.

## v59-qa6 (2026-12-29) — sweep
- The main screen's Settings no longer has Kiro's Wardrobe. It stays in the pause menu.
- On short phones the hero ultimate buttons no longer cover ATLAS and pause. On sideways screens Release no longer covers them either: the HUD checks twice a second and moves them apart.
- The Forms and Cloud Nine buttons are now 44 px tall, the minimum touch size.
- Speed: the four Fivefold Dawn copies are drawn once and stamped four times. In a 250-enemy Unbound Storm test a frame took 26 ms to draw instead of 115 ms.
- Checked with no problems found: no growing lists over a 55-second Unbound Storm crowd session, no page errors, every button on screen at 3 screen sizes.

## v59-qa5 (2026-12-29)
- New levelling curve. A level costs 10 kills, then 25 from level 200, 50 from level 1,000 and 100 from level 100,000. After the first star of star power (1,000,000 kills) a level costs 500 kills, after the second (6,000,000) 1,000, and after the last (36,000,000) 5,000. When both apply, the bigger cost wins. Stats (damage, HP, speed and the party level bonus) follow the new levels, so growth is slower. The same curve applies to heroes and enemy level tags. How to Play explains it.

## v59-qa4 (2026-12-29)
- Fix: enemy health bars could vanish even when you wanted them. "Name tags" (Kiro and the 3 nearest bosses, by default) hid every normal enemy's bar, and crowds of more than 12 enemies hid them all. There is now one setting in the pause menu, **Enemy health bars**:
  - Show (default): every enemy on screen gets its bar, even in big crowds.
  - Auto: the old behaviour.
  - Hide: no bars.
  Name tags no longer affect enemy health bars.

## v59-qa3 (2026-12-29)
- Story read-through from the Purge to Act 8. The Father now says Kiro once refused rebirth and was right to, so this time the choice is truly his. "Be reborn, one day" is a promise for when this life ends, so Acts IX to XI follow naturally. Act 8 now ends with "End of Act II" instead of "The End", and the closing message points to Begin Act IX in the Unified World.

## v59-qa2 (2026-12-29)
- Story read-through from Nyxara's egg to Ashgrim's Hollow. A season now passes after the hatching, so Nyxara can talk on her first morning. The Unified World's grey shard, usually the first one found now, no longer says Kiro already carries the others, and newborn Nyxara no longer talks as if she knows the Masked Host.

## v59-qa1 (2026-12-29) — one story
- **The first run is now one long journey.** After the Father, the Shadow and Nyxara's egg, the story goes straight on into Act II (Nyxara's Act, the Purge, the Hollow Crown, Acts 3 to 8, Acts IX to XI, the Celebration Garden). There is no rebirth in between and nothing is replayed. The Storm Cloud joins when Nyxara hatches. New Game+ unlocks at the Celebration Garden.
- **New Game+ 1 is the narrator's run.** Kiro is reborn and finds his friends again in their lands. Ascended Forms can be switched on from the pause menu. The whole Kagami Ren story (the hints, the nine letters, the reveal and The Last Room) now happens in this one run, and Unbound Storm unlocks at its end.
- **New Game+ 2 and later:** Aurelith, Vaelzareth, Dravoryn and Nyxara are all there from the first step.
- Saves that were on New Game+ 1 or later keep their levels, gear and unlocks, but their story starts again in the meadow.
- How to Play, the main menu, the New Game+ screens, the customisation locks and STORY.md describe the new order.
- Fivefold Dawn's copies are now easy to see (almost solid, with a golden glow); in Unbound Storm they are black silhouettes with his red rim.
- Tests updated for the new run order, plus two new ones: the first run turns into Act II after the egg, and NG+1 tells the narrator's story and unlocks Unbound Storm.

## v58-qa47 (2026-12-28)
- The Ultimate Kiro button now sits below Fusion All.
- Omnipresence's Gravity Well: softer, less opaque lines, with rainbow lights travelling around its edge.
- Unbound Storm runs on all fours, with his hands planted in front, and moves 20% faster than Ultimate Kiro.
- Unbound Storm's eclipses and dead suns (around him and drifting across the field) now hit every enemy they touch for 100x every 0.1 s and pin it in place for 5 s (a dark red ring marks pinned enemies). Bosses take the damage but are not pinned.

## v58-qa46 (2026-12-28)
- Ultimate Forms looks now show in battle. Heart of the Balance uses its own body colour, glow, palette and size. Unbound Storm's shadow body takes your body colour and its edge glow takes your glow colour (default stays black with a crimson edge).
- The customisation preview of Unbound Storm now colours him the same way as in battle.

## v58-qa45 (2026-12-28)
- Unbound Storm: eclipses and dead suns orbit Kiro, and huge ones drift slowly across the battlefield.
- Unbound Storm's main attack is now called Balance Slash (Zap button and Atlas).
- Character customisation: the Fusion All tab is now "Ultimate Forms" and has a third form, Unbound Storm (unlocks after using Unbound Storm once).
- Fivefold Dawn: the four copies now swing only when Kiro swings his main attack (Balance Strike / Balance Slash), all together, instead of on their own timer.
- Test updated: the customisation check expects the new Unbound Storm form.

## v58-qa44 (2026-12-28)
- Fix: with recharge cuts (Infernal Armour, star power, rarity), the Unbound Storm button and its "recharges" message showed the uncut time (for example 120 s when the real wait was 60 s). They now show the real wait, matching the World Atlas.

## v58-qa43 (2026-12-28)
- Omni Slash: every one of the 10 strikes now has its own electric crackle, and the 10th lands with a deep boom.
- Unbound Storm: the screen edges darken briefly with each heartbeat; Kiro's scorched footprints now burn enemies that stand on them (5x a second).
- The first time Unbound Storm ends, Kiro has a short moment: "Kyu...?" as the black smoke fades.
- Bug sweep: all 23 lands checked with Unbound Storm and Thousand Cuts active; no errors, blank frames, NaN or freezes found.

## v58-qa42 (2026-12-28)
- Fix: in Unbound Storm the Thunder button still said "Omni Slash". It now turns blood red and reads "Thousand Cuts" (with its countdown), pulses and shows "Silence" while the Cuts are running, then goes back to Omni Slash when the form ends.

## v58-qa41 (2026-12-28)
- Ultimate Kiro's Omni Slash now strikes 10 times in the same 2 seconds (was 5). Every strike throws twice as many lightning bolts (10 instead of 5; the final strike 20), and the frenzy at the end has twice the lightning too.
- Unbound Storm:
  - Thousand Cuts of Silence uses a darker set of colours: near-black, deep crimson, dark violet, ash grey and blood red. The silence is deeper, with a crimson edge, and the title is blood red.
  - A slow, heavy heartbeat thumps while the form lasts, quickening in its last 10 seconds.
  - He leaves scorched footprints where he walks: black burns with glowing crimson cracks that fade after 4 seconds.
  - The Atlas help page shows the live recharge time, with how much your cooldown cuts take off.

## v58-qa40 (2026-12-28)
- Unbound Storm:
  - First time only: a short scene where the narrator who drew Kiro watches him come undone.
  - His long arms now swing as he walks.
  - Space warps around each black hole: the ground around it bends and slowly twists (skipped in Low effects mode).
  - Speed fix: the shadow look now works only on the small area around Kiro instead of the whole screen, so drawing him is about 8 times faster.
  - Dark energy pours off him like black flame: tongues of black and deep violet fire with crimson edges and drifting embers, leaning with his slouch.
  - The Unbound Storm button is now dark: black and deep crimson with a smouldering flame glow (it throbs crimson to violet while active) instead of rainbow.
  - Unbound Storm's 120 s recharge now follows the usual cooldown rules: Infernal Armour halves it, and star power, rarity and the Shadow cut it. Hero buffs and passives that cut all cooldowns cut it too (Seed Spirits, cooldown-cutting kills), and Golden Blow holds it at 0.5 s.

## v58-qa39v / k2-v118v (2026-12-28)
- Art: Unbound Storm now looks like a black monster wearing Ultimate Kiro's shape: living shadow with a red rim, black smoke rising off him, burning red eyes and a jagged grin. The rainbow lightning around him is gone. Low effects mode skips the red glow.
- Art: in Unbound Storm he slouches forward low, like a beast about to crawl.
- Unbound Storm now lasts 60 seconds. It then recharges for 120 s, or sooner if Kiro defeats 9,999 enemies first (the button shows both). It no longer ends early at 9,999 kills.

## v58-qa39s / k2-v118s (2026-12-28)
- Speed: during play Seven Sins is drawn once per frame instead of twice (owner chose speed over the doubled glow). Its glow is softer; Seven Sins fights take about 14% less drawing time.

## v58-qa39 (2026-12-28)
- New: Unbound Storm, Ultimate Kiro's possessed form. Tap the rainbow button above Thunder while in Ultimate Kiro.
  - Look: his samurai hair band snaps off and his hair burns straight up in rainbow flame; he hunches forward with long arms hanging to his knees and dark red talons; his eyes go white with red slits; rainbow lightning crackles around him.
  - Black holes: every 3 s, ethereal black holes (5 cm, glowing white photon rings and drifting starlight) cover the whole map. Enemies within 3 cm are pulled in and take 10x a second; the core deals 100x every 0.25 s. Bosses take the damage but are not pulled.
  - Claw waves: his main attack becomes dark red claw waves with double the hits and a longer wave.
  - Thousand Cuts of Silence replaces Omni Slash (Thunder): everything stops and the world turns grey for 3 s while every enemy on the map takes 333x every 0.1 s, cut 30 times in white, black, gold, red and purple. Cooldown 6 s.
  - His Ultimate Kiro passives still apply. After 3 minutes or 9,999 kills he comes back to himself ("Kyu? Where... am I?"), and the button recharges for 60 s.
  - Its own sounds: a deep roar and crackle on transforming, a time-stop boom for the Cuts, a low hum for each wave of black holes, and a soft chime when he returns.
  - Atlas help page has an Unbound Storm section.

## v58-qa38 (2026-12-28)
- Fix: the hidden voice's "No. Not like that... Ultimate. Every time." line kept popping up after every boss that fell outside Ultimate Kiro (and again for each boss in mass kills). It now appears at most once every 10 minutes and never stacks on another dialogue. Bosses still count towards the secret as before.

## v58-qa37 (2026-12-28)
- Scales of Fate sound, dread and holy, louder than other skills:
  - Sky darkening: a low cathedral-organ drone and a slow wordless choir swell under the whole 5 s, with a deep boom at the start.
  - Chains dropping: a rain of 16 iron chain links, ending in a heavy shackle clamp.
  - Each judgement: a great bell toll as the beam jolts (with a groan), then small verdict stings: a falling knell for death, a cracking note for 1 HP, a soft chime for half health. Condemned souls rise with a ghostly whisper.
  - End: a gentle high chime as the scales fade.
  - The music dips while the scales are out, then returns.

## v58-qa36 (2026-12-28)
- Fusion All: Kiro's own damage while fused raised from x6 to x7, so Fusion All leads the Ethereal Queen by about 35-40% in damage and comfortably in kills.
- Scales of Fate redrawn:
  - The sky darkens and a rune circle turns around Kiro.
  - A colossal balance with an unblinking eye looms over the map, crimson DEATH pan and pale LIFE pan, jolting at every judgement.
  - Golden chains drop onto every enemy and shackle it in place; enemies cannot move or attack while the scales are out.
  - Each verdict is branded above the enemy (skull, cracked heart or half moon), and condemned souls are dragged up into the crimson pan.
- Atlas help page: new Ethereal Queen and Heroes (Elevated by the Crown) sections; Fusion All section updated.
- First time Queen's Radiance fires, the Ethereal Queen and Kiro share a short line.

## QA (2026-12-28)
- Checked v58-qa34 (Nyxara 20% lower in the normal party) and v58-qa35 (Power ranking) in all copies: every test tier passes in both games. No game changes.

## v58-qa35 (2026-12-27)
- Power ranking now runs Ultimate Kiro > Fusion All > Ethereal Queen > Nyxara > the three heroes > pet cloud, in both damage and kills:
  - Ethereal Queen: her hits splash 40% to up to 4 nearby enemies. New Queen's Radiance: twice a second she strikes 4 small enemies around her for half their health, finishing the weakest first.
  - Fusion All: Kiro's own damage x6 while fused (Nyxara unchanged).
  - Dravoryn: all his damage x2.5 in the normal party. His ordinary hits cleave up to 8 enemies nearby (70%).
  - Aurelith: her ordinary hits also strike 2 more enemies nearby (60%).
- Fix: the heroes' ultimates can no longer be cast while Kiro is in Ultimate Kiro (their buttons were hidden, but other triggers could still cast them).

## v58-qa34 (2026-12-27)
- Balance: in the normal party (not Trinity or Fusion All), Nyxara's hits and burns are 20% lower so the three heroes carry more. The heroes' share of party damage rises from about 22% to 34-39%, and Nyxara's falls from about 66-69% to 51-56%.
- Bug sweep: every land checked in both games with all forms and skills running; no errors, blank screens, broken numbers or stuck enemies found.

## QA (2026-12-27)
- Story notes: STORY.md now records the Crowned Nyxara elevation scene and who is on the field in each form. No game changes.

## v58-qa33 (2026-12-27)
- Crowned Nyxara elevates the heroes. Once she is Crowned and the party is past the first star, a short scene plays (once) and the three heroes grow stronger:
  - Aurelith: main arrow 8x (was 5x) and pierces 3 enemies; every song also looses a ring of 6 feather arrows at 3x.
  - Vaelzareth: spells cast in 1 s (was 2 s); Death Scythe triggers with more than 4 enemies nearby (was 6) and hits 4x per sweep (was 2x).
  - Dravoryn: shoulder bash every 1 s (was 1.5 s) at 20x (was 10x); each slam leaves burning ground for 2 s.
  - All three: +50% on every attack except their ultimates.

## v58-qa32 (2026-12-27)
- Who is around in each form:
  - Trinity Summon: Nyxara and the pet cloud stay, and the 3 heroes join the Ethereal Queen.
  - Fusion All: Nyxara and the pet cloud stay; the 3 heroes are fused into Kiro.
  - Ultimate Kiro: the 3 heroes and Nyxara step aside, and her passives still apply. The pet cloud stays.

## v58-qa31 (2026-12-27)
- Fix: Nyxara's burns now keep ticking while Kiro is in Fusion All. Before, they were applied but never did damage during the fusion.

## v58-qa30 (2026-12-27)
- Fivefold Body (x4 stats) now applies to Fusion All alone. Nyxara's hits and burns stay at her normal strength while Kiro is fused.

## v58-qa29 (2026-12-27)
- Gravity Well is easier to see: a dark vortex with spinning arms, inward-falling sparks, a dashed edge, a timer label, and chevrons over enemies caught in it.
- Atlas help page gains a Fusion All section that lists every Fusion All skill and passive.
- Crowned Nyxara roams the map freely (like the Ethereal Queen) during Trinity, Fusion All and Release, and comes back when you tap Gather.
- Outside Trinity, Fusion All and Ultimate Kiro (and unless released), the three heroes stay within about 4 cm of Kiro, and Nyxara within about 4.5 cm (5.5 cm when Crowned). Their attack dashes can still reach further for a moment.

## v58-qa28 (2026-12-27)
- Fusion All is much stronger:
  - Fivefold Body (passive): all stats x4.
  - Heaven's Static (passive): every 12 s, a 3 s storm covers the map. It deals 25x a second, cuts enemy defence by 25% and paralyses enemies for 3 s.
  - Main attack reaches the whole map and hits twice as many enemies.
  - Messiah Souls hit 10x harder.
  - Fivefold Judgement's field takes 50% of each enemy's maximum health twice a second, and its release deals 100x.
  - Omnipresence: every jump leaves an 8 cm Gravity Well for 2 s. It deals 15x a second, slows enemies by 75% and heals Fusion All by 5% of the damage it deals.
  - New manual skill, Scales of Fate (button above the Messiah Soul button, 15 s cooldown): for 5 s, every enemy on the map is judged every 2.5 s, including new arrivals. Each judgement is 1 in 3 death, 1 in 3 left at 1 HP, 1 in 3 left at half health, ignoring buffs.
- Nyxara now fights beside Fusion All. In Ultimate Kiro she steps aside again, but her passives still apply.

## v58-qa27 (2026-12-27)
- Forms button now holds only Ultimate Kiro, Trinity Summon and Fusion All. Ultimate Kiro (Heart of the Balance) moved there from the pause settings; picking one form ends the others.
- During Ultimate Kiro, Aurelith, Vaelzareth, Dravoryn and Nyxara stay and fight; only Kiro transforms (story scenes still send them away).
- Cloud Nine is always its own button, outside Forms. Riding it sends the heroes away; dismounting brings them back (this used to be the other way round).
- Pause screen tidied into Party, Power and Sound. Display, graphics, performance and "count first journey's kills" settings are now on the main-menu Settings only.
- Gold ring: a ringed boss is dizzy and frozen for 10 s (stars and timer above it). If nobody taps it, it regains 10% health and fights again. With more than 3 rings, one tap fells every boss on the map.
- Seed Spirits: much wider, longer fire breath that sways left and right like real fire; fiercer heads (horns, brows, glaring eyes, fanged open jaws, whiskers, mane), clawed hands and spiked flame tails.
- Holy Waves: phoenixes redrawn as fenghuang with flapping feather wings, crest plumes and long eye-spot tails. Their colours and light now flow through the rainbow. Each one leaves 2 cm flames for 1.5 s that burn and damage enemies.

## v58-qa26 (2026-12-27)
- Seed Spirits: the three dragons circle the Ethereal Queen when they arrive and before they leave; each dragon roars in its own pitch when it breathes; a three-colour cooldown dial floats above the Queen; sealed enemies show red chains.
- More enemies: with all three heroes in the party and 1,000,000+ kills, the enemy limit rises up to 2.6x (1.8x on Low graphics). It only rises while frames stay smooth and drops back as soon as the game slows.

## v58-qa25 (2026-12-27)
- Ethereal Queen, new skill Seed Spirits (every 30 s, lasts 15 s): three see-through Chinese dragon spirits (purple, red, gold) with small hands holding glowing orbs and glowing eyes wind around the map. They deal 6x on touch and breathe for 10x. Purple breath burns (2x a second for 5 s). Red breath seals (2.5x a second for 3 s, 20% less defence, no skills, no movement). Gold breath saps (3x a second for 5 s, heals the whole party, and each kill cuts every cooldown by 2 s). They drift slowly with no enemies, move normally towards enemies, and rush to crowds of more than 4 within 2 cm.
- Trinity passive, Trinity Resonance: every hit from the Ethereal Queen echoes to the 3 nearest enemies for 50%.
- Trinity passive, Throne of Creation: a golden 5 cm aura around the Queen deals 2x every 0.5 s and halves enemy defence, and the party deals +30% damage while she is summoned.
- The damage ownership test now expects the +30% Throne bonus.

## v58-qa24 (2026-12-27)
- Ethereal Queen: all her moves (Rain, Hand, Doomsday, Eclipse, Galaxy and her Herald attacks), Creation's End and her galaxy orbs now hit with the three heroes' combined power instead of one ally's. In a 30 s test her damage rose about 6x and her share of the party's damage from about 6% to about 26%.

## v58-qa23 (2026-12-27)
- Omni Slash: the lightning fans out wide across the map from the sword tip on the very first frame, and its damage sweeps out faster. After the 5th strike, 1.5 s of frenzy: rainbow lightning shocks up and down across the map in front of Kiro (hits every 0.25 s with a short freeze).
- Seven Sins Harassment: each head leaves a short trail in its colour, chimes when it sets an enemy alight, and at the end the seven heads fly back and form a crown above the giant.
- Golden no-cooldown: the gold sweep flashes when a skill is cast.
- Mirage Trio babies pop into little clouds when they leave.

## v58-qa21 (2026-12-26)
- Phantoms flicker and leave a short coloured afterimage as they move, and stay tinted on every graphics setting.
- Elder Nimbus's Mirage Trio babies (Kiro and Nyxara) get a soft dashed cloud outline.
- No-cooldown time: a gold sweep spins round every skill button, once per 0.5 s minimum.
- Seven Sins Harassment: the seven sins are now just their glowing heads, each with a big glow in its own colour; they pick different targets and spread away from each other.

## v58-qa19 (2026-12-26)
- Phantom copies: Crowned Nyxara's Eclipse Waltz copies are see-through glowing purple, Vaelzareth's Teleport Demise and Shadow Cloak doubles see-through glowing red (the Shadow Cloak double is now actually drawn), and Ultimate Kiro's Fivefold Dawn copies see-through glowing blue.
- Seven Sins is drawn on top of everything while it is out.
- Gates of Hell skull rocks burst into embers and skull halves when they land; the map fire fades sooner on Low graphics.
- Holy Waves: the golden and front phoenix lines swap places every 10 s, and every phoenix radiates slowly turning rainbow rays.
- No-cooldown time now keeps every skill at a 0.5 s minimum, so nothing can recast every frame.

## v58-qa18 (2026-12-26)
- Gates of Hell: the falling shadow shows where the comet will land, with a rumble and whoosh as it falls and a boom on impact. The comet now has an evil skull rock inside its fire. On impact it spits skull fire rocks for 2.5 s within 7 cm (4x where each lands), and from the first rock the whole map burns (no more crack lines).
- Holy Waves: a second, golden line of flaming phoenixes flies behind and between the first, so the line fills the screen; both lines deal damage. A phoenix cry plays as each wave starts, and the rainbow trails leave falling sparkles.
- Fix: during no-cooldown time Crowned Nyxara recast Eclipse Waltz every frame and multiplied into dozens of copies. She now has at most 4 copies and one set of whirlwinds at a time.

## v58-qa16 (2026-12-26)
- Fix: Seven Sins and Gates of Hell could vanish. When cooldowns were zeroed (golden blow no-cooldown, heavy cooldown cuts) the ultimate restarted every frame, so Seven Sins stayed faded out and the Gates of Hell comet never landed. A running ultimate can no longer restart, and Party mode no longer replaces one.
- Gates of Hell: the comet is engulfed in fire, and its impact cracks the ground into a spreading fire that crosses the map.
- Holy Waves: much bigger fire phoenixes trailing rainbow light; the phoenixes deal damage (6x and burn) as well as the light.

## v58-qa15 (2026-12-26)
- A small purple eye floats above every enemy fleeing from Vaelzareth's all-knowing eye (it blinks now and then).
- Bug sweep: every land in both games with every ultimate and mode, no errors.

## v58-qa14 (2026-12-26)
- Cloud Aura (Aurelith) and Dragon King Reigns (Dravoryn) now unlock at True Fruited, with a message when they do.
- Vaelzareth's all-knowing eye (True Fruited): his attacks never miss, his orbs follow their target and switch to the nearest enemy if it dies, and every enemy he hits flees from him at half speed for 3 s.
- Chains of Heaven: 15x damage (was 10x) and bound enemies have 25% less defence for 6 s.

## v58-qa13 (2026-12-26)
- Ethereal Queen: big "Creation's End" banner; afterwards the party deals +50% damage for 5 s.
- Galaxy orbs grow 50% for each enemy that dies at them (at least 1 s per size), up to 10x; then they spin fast for 5 s, burst out as golden balls for 75x across the whole map in 2 s, and fly back small and golden in 1 s for another 75x.
- Holy Waves heals show a short gold ring on each hero.
- Atlas: new Ultimates page listing what every ultimate does.

## v58-qa12 (2026-12-26)
- Holy Waves party blessing: each wave that passes Kiro, Aurelith, Vaelzareth, Dravoryn or Nyxara heals them 5% and cuts their cooldowns by 2 s, with a small '+5% · -2s' tag.

## v58-qa11 (2026-12-26)
- Ethereal Queen upgrade: casts two moves per attack, attacks faster, six galaxy orbs circle her and hit what they touch, and every 15 s she casts Creation's End: three seed-coloured spirals close in and hit everything on screen for 30x.
- Fix: in crowded Trinity Summon fights the screen could turn white, because the canvas was left in additive mode from the frame before. Every frame now starts and ends with a clean canvas state.
- Fix: screen flash colour can no longer turn into an invalid colour at tiny values.
- Fix: Abyssal Tempest growth now counts kills correctly.
- Fix: an enemy missing its chest list could stop the game; every enemy now always has one.
- Fix: the golden blow's 10 s no-cooldown now starts straight away, even when it is the first golden blow of a session.
- New tests: blend-mode leak, final-blow card hiding, Legion Blow.

## v58-qa10 (2026-12-26)
- Seven Sins: rotates through the 7 sins every 5 s (Wrath x2 damage, Greed pulls chests, Gluttony heals, Pride stuns, Envy splashes, Sloth slows, Lust pulls), Sin Mark bursts at 7 stacks, Hammer Quake after each spin, and each kill grows the hammer 7.5% and speeds it 5% for 5 s (up to x3 size, x2 speed).
- Abyssal Tempest: Collapse for 50x at the end, grows 5% per kill up to x2, Twin Tempest with Party on, 24 fireballs every 1.5 s leaving dark fire.
- Holy Waves: rising tide (1x, 2x, 3x, 5x, last wave twice as wide), Rebirth mark phoenixes, crossing light pillar.
- Gates of Hell: 10x comet impact, Hell's hunger (+0.5 s lava per kill, up to 8 s), gate eruptions every 2 s, burning chains on bosses (+50% damage taken).

## v58-qa9 (2026-12-26)
- Infinite-health bosses (Celebration Garden) now get the gold ring, so Legion Blows work there.
- Holy Waves: when the last wave ends, the phoenixes dive into enemies.
- Gates of Hell: the comet cracks the ground with glowing lava cracks where it lands.
- No-cooldown time: gold ring around every skill button.
- Legion Blow card with the faces of every boss finished at once.
- Party + Fusion All: each hero steps out with a light pillar, burst and name call.

## v58-qa8 (2026-12-26)
- Party on + Fusion All: Aurelith, Vaelzareth, Dravoryn and Nyxara now fight alongside fused Kiro.
- More than 3 golden rings: tapping any one finishes all of them as golden blows (Legion Blow).
- Golden blow: no cooldowns on any skill for 10 s, with an on-screen timer.
- Gates of Hell: flaming comet with circling flames. Seven Sins: flame spits and a spinning flaming hammer. Holy Waves: a legion of fire phoenixes with rainbow rays from Aurelith.
- Fix: one broken lightning bolt can no longer blank a whole frame.

## v58-qa7 (2026-12-26)
- Fivefold Judgement map phase opens with a screen shake and white flash, and leaves rainbow scorch marks that fade over 2 s; old vertical white zaps removed.
- Omni Slash: 5th strike splits into twice as many lines, crackle sound on every strike, enemies flash the colour of the line that hit them.

## v58-qa6 (2026-12-26)
- Fivefold Judgement: realistic rainbow lightning, field crackles, map phase now thick see-through bolts radiating diagonally from Kiro.
- Omni Slash: a horizontal beam from Ultimate Kiro's sword tip that splits into rainbow diagonals across the map in front.

## v58-qa5 (2026-12-26)
- Final-blow card now really closes after 4 s or on tap (CSS was overriding hidden); smaller, see-through, bottom-left.
- Enemy pictures reused (faster), small TAP ring in crowd mode, Nyxara poison spreads on death, Performance mode setting.

## 25 Dec 2026 (crowd mode, frame-rate counter, boss status chips, Nyxara's poison)
- Each land is drawn once in the background as it loads, so its art is ready before you can move.
- Crowd mode: with more than 10 bosses alive, particles are cut to 40%, lightning glow is turned off, enemy glow filters are skipped and status rings are hidden, so huge boss rushes stay smoother.
- New setting: Frame-rate counter (shows fps in the bottom-left, with "crowd mode" while it is on).
- Bosses no longer get a big ring around their body; their status shows as small chips under the boss health bar (Holy burn, Bleed, Poison, Weakened, Sealed 1.2s, Slowed, Stagger, TAP to finish!).
- Nyxara's hits now poison enemies for 4 seconds (15% of the hit every 0.5 s), shown with a green ring; weakened enemies are now blue.

## 25 Dec 2026 (status marks, soak test, Heaven's Gate speed-up, final-blow card 4 s)
- Bleed rings (dark red, Seven Sins bleed) and weakened rings (green) join the burn rings.
- Bosses show a "Frozen 4.4s" ice bar under their big health bar.
- A small ice-crack sound and sparkle when a frozen enemy thaws.
- Sealed enemies show "SEALED 1.4s" under them.
- New setting: Status rings and timers on enemies, Show or Hide.
- New test: 60 game seconds of heavy fighting in every land (enemy waves, a boss, burns, freezes, seals, Fusion All, Dark Thunder and Fivefold Judgement), failing on any error or a very slow frame.
- Speed-up: Heaven's Gate (and other lands where the guide spirit floats beside Kiro) drew the guide through a canvas colour filter every frame, which made frames up to 7x slower in long fights. The guide now glows without the filter, and the hero-glow filters are skipped on Low graphics. The heavy soak in Heaven's Gate went from about 60 s to 13 s of drawing time.
- The final-blow card now closes after 4 seconds, and once you tap it, it stays closed (no more lines appear in it).

## 25 Dec 2026 (burn rings, Omni Slash seal, thaw bars, card swipe, judgement slow motion)
- Every burning enemy shows a flickering flame ring in its burn's colour: holy burn gold, dragon fire orange, Seven Sins fire red, shadow burns violet, Fivefold Judgement's burn pink and gold. Rings are capped in size and softer on bosses.
- Omni Slash now seals and freezes every enemy it hits for 2 seconds.
- Frozen enemies show a small ice bar that shrinks until they thaw.
- The final-blow card can be swiped away or tapped away; tapping it no longer lands a final blow on a boss underneath.
- Half a second of slow motion and a flash when Fivefold Judgement floods the map (follows the slow-motion setting).
- New test: no enemy stays at 1 HP longer than 1 second in any land.
- Soak-tested 25 seconds of fused, normal and Celebration Garden fighting with no errors.

## 25 Dec 2026 (rainbow Fivefold Judgement, faster freeze deaths, tap to close final-blow card)
- Fivefold Judgement button: rainbow and glowing when ready, grey only while it recharges.
- Fivefold Judgement looks like Omni Slash: thick rainbow lightning and a spinning rainbow ring around Kiro.
- Every enemy it hits is sealed and frozen for 2 seconds, moves at half speed for 3 seconds, and burns for 5x damage every second for 3 seconds. Enemies it kills simply fall.
- Freeze holds: no enemy is held at 1 HP by a freeze for more than 1 second (Gates of Hell's doom hold was 2 s, the Seven Sins hold was 2.5 s), and any hit during the hold finishes it. Dark Thunder's kills fall at once.
- The final-blow card closes after 5 seconds, or straight away when you tap it.
- Merged the automatic QA's glow tweak for low effects into this build.

## 25 Dec 2026 (line strength, softer ultimates, low effects, stagger interrupts, soul dots)
- New setting: Attack line strength (Soft, Normal, Bold) for every lightning and attack line.
- Hero ultimates are softer at the edges too: Gates of Hell's shockwaves, Anger slashes, holy beams and every ring.
- Graphics set to Low (or Auto on a slow phone) now also lightens the Messiah Souls: one bolt per soul, no scorch marks and no five-soul star.
- Stagger now also cancels the boss's current attack warning and delays its next skill a little.
- Five coloured dots on the Thunder button show how many souls are out (gold, white, blue-grey, red, violet).
- New test: Fivefold Judgement is cast in every land and must finish.
- Bug fixes found by the new test: Fivefold Judgement could stay switched on after its 5 seconds if the last moment fell between two hits, and it froze for good when a story dialogue opened during it.
## 25 Dec 2026 (QA: lighter Messiah effects in low effects mode)
- Messiah Soul glows and Fivefold Judgement effects drop their soft glow in low effects mode (Auto on a slow phone, or Low), like the rest of the game's effects. Full effects look the same.

## 25 Dec 2026 (softer lightning, boss stagger, soul sounds and names)
- All lightning and attack lines (zaps from every hero, skill and soul) are drawn as smooth curves instead of sharp zigzags, and are a little see-through so the fight shows through them.
- Messiah Soul lightning is softer; the Void soul's darkness spirals now curl smoothly and taper to thin tips. Fivefold Judgement's field and map lines are softer too.
- Bosses stagger (shake and squash) with a "STAGGER!" word on every map-wide hit of Fivefold Judgement.
- Each Messiah Soul has its own sound when it appears, and its name ("Soul of Anger") rises above it.
- Bug fix: Fivefold Judgement's announcement called a helper that does not exist in this part of the game, which threw an error each time it was cast. It is now safe.

## 25 Dec 2026 (each Messiah Soul has its own lightning)
- Each Messiah Soul now has its own lightning colour and shape, with a dark outline so it stands out on bright ground: Joy, a gold sun of spikes; Happiness, white spirals; Sorrow, blue-grey bolts pouring down like rain; Anger, thick red forks that branch; Void, black tendrils dragging inward around a black core rimmed in violet.
- A scorched, cracked mark burns on the ground under every soul; the link between 5 souls is a darker violet so it no longer drowns the souls.
- Fivefold Judgement now has a deep thunder sound, Kiro's line "Kyu!!! (Five hearts, one storm. JUDGEMENT!)" and a reply from a hero.
- The Thunder button shows "Messiah Soul 3/5" while the souls gather.
- How to play and the Atlas (Fusion All skills card) now explain Fusion All, every soul, both thunders and Fivefold Judgement.

## 25 Dec 2026 (Messiah Souls: stronger look, team-wide support, Fivefold Judgement)
- Messiah Souls look far stronger: a pulsing violet aura, a turning rune ring, lightning arcs around each soul and strikes into the ground; with 5 souls, a crackling star links them.
- The souls' heals and cooldown cuts now reach the whole team (Kiro, every hero and Nyxara), not only Kiro. The Soul of Happiness heals the team 12% and cuts cooldowns 10%; Light Thunder gives the team 10% regen per second for 10 seconds and cuts cooldowns 8%. Cooldown cuts come straight off the timers, so they stack beyond the 95% cooldown cap.
- Dark Thunder now freezes enemies for 5 seconds (was 10). Enemies it kills stand as ice statues for 0.5 seconds, then shatter. Its blast is bigger: shockwave rings and lightning from the soul.
- New skill, Fivefold Judgement: with 5 souls out, the Thunder button becomes Fivefold Judgement (10-second cooldown, glows when ready). An electric field surrounds Kiro for 3 seconds (10 cm, 12x damage every 0.5 s), then floods the whole map for 2 seconds (24x damage every 0.5 s).

## 25 Dec 2026 (Nyxara and Nimbus final-blow lines, golden blow, stuck enemies fixed)
- Nyxara and Elder Nimbus add a third line after the final blow on the 20 biggest story bosses (Hatchling Nyxara has her own cuter lines).
- The final-blow lines now appear in one card with the boss's portrait, instead of separate messages.
- Golden final blow (1 in 20): a golden card, a special Kyu line and +100 kills for every party member.
- A rising sound sting plays when a boss reaches its last sliver.
- Atlas: a Boss lines gallery under Final blows, with every line of each boss you have finished.
- New test: Celebration Garden enemies still fall at infinite stats.
- Fixed: enemies hit by the Messiah Soul (and other attacks) at infinite stats could get stuck at broken health, frozen and unable to die. They now fall.

## 25 Dec 2026 (final blow comes to Storm Fields, garden enemies fixed)
- The Kiro 2 final-blow rule now applies here too: bosses stop at their last sliver and glow with a TAP ring until Kiro taps them. The narrator and Aurelith teach it once, and heroes remind you every 30 seconds. A "bosses ready" counter sits above Auto, and the final blow plays half a second of slow motion.
- Celebration Garden fix: with infinite (∞) stats, the garden's enemies got infinite health, and infinite damage against infinite health gave "not a number", so they never fell (only the Fusion All seal kept showing). They now have a finite health and fall normally, and any enemy whose health becomes "not a number" falls.
- Every boss now has its own two-beat final-blow line: Kiro's Kyu line, then a hero's reply (only heroes you have recruited speak). Echoes and final-trial versions of the heroes get gentle, loving lines.
- In Party mode, one other hero cheers in their own voice after each final blow.
- A gold trail flashes from Kiro to the boss on the final blow.
- New setting: Final blow slow motion On or Off.
- Atlas: a Final blows card with your total and how many different bosses you have finished.
- Kiro's bracketed meaning is never cut by the Short messages setting.

## 25 Dec 2026 (Masked Host counter timing)
- The Masked Host counter only shows once the Unified World is unlocked (it appeared on a brand-new game).

## 25 Dec 2026 (Act IV travel button stays put)
- The "Begin Act IX", "Visit the Unified World" and "Return to ..." button no longer jumps around. It flashes in the middle when it appears, then settles in the bottom-left corner, away from the text.

## 25 Dec 2026 (Unified World before the Celebration Garden, Atlas shortcut)
- Odd New Game+: after Nyxara's Act you go to the Unified World first. Act IX starts when you tap "Begin Act IX" there.
- During Act IV (Acts IX to XI and the Celebration Garden), a "Visit the Unified World" button appears when no boss is fighting, so you can hunt for the Masked Host; "Return to ..." takes you back.
- Atlas: new Masked Host card with a progress bar and a "Go to the Unified World" button.
- The big boss health bar fades when more than 5 bosses are alive.
- IMMUNE, CURSED and similar floating words: at most 2 of each on screen.
- The folded Forms button shakes once when a form becomes ready.
- The Masked Host counter on the stats card fills as a progress bar.
- Focus mode: one switch that turns on every clean-screen setting (and Off restores your previous choices).
- Kiro 2: the mastery and relic rows no longer squeeze their text behind the +1 and Equip buttons.

## 24 Dec 2026 (less crowded fights)
- Stats card: when every stat is ∞ it shows one line, "All stats ∞☆ · tap for details". The HP line shows ∞ instead of NaN.
- Name tags setting: All, Kiro + 3 nearest bosses (default), or Kiro only.
- Boss skill and SUPER ARMOR messages merge into one line ("Bosses · SUPER ARMOR! ×3"); at most 3 messages on screen.
- Kiro's idle speech bubbles wait until no enemies are near.
- "Drag here to move" only shows on the first land of a first journey.
- When 3 or more form buttons show, they fold into one "Forms" button (setting: Folded or Always open).
- Masked Host label: outside the Unified World it now says bosses only count there, and once ready it says "go to the Unified World".
## 24 Dec 2026 (QA: private app sync)
- QA checked the cleaner-screen update in both games (all checks pass; settings save and reload, no errors).
- The private app now has the chest-power count fix too, so it matches the public app exactly.

## 24 Dec 2026 (cleaner screen)
- Guide arrow size setting: Normal, Large, Extra large.
- The goal line in the stats card hides while the arrow is showing (setting).
- Chapter title cards: Full, Short (title only, about 2.5 s) or Off.
- Buttons that cover the target turn see-through until you move away.
- Other messages are shortened (asides in brackets removed, long ones cut at about 90 characters). Setting: Short or Full.
- A soft chime plays once when you get close to the target (setting).
- All of these are in the pause menu's Display section and the main Settings.

## 24 Dec 2026 (QA: chest power message)
- Fixed: taking several chest powers from a defeated enemy showed the long message even with Chest messages set to Short or Hide. It now shows one short line with the right count (e.g. "Chest power +3") and respects Hide. Build v58-chest2.

## 24 Dec 2026 (arrow behind buttons, hero markers, Display section, short chest messages)
- Fixed: after lighting a Memory Flame, the next flame was often on screen but hidden behind the buttons, so its arrow was hidden too. A target now only counts as visible when no button covers it; otherwise the arrow circles Kiro, clear of the buttons, with the name and distance beside him.
- Off-screen heroes get a coloured marker (A, V, D) on the screen edge, kept clear of buttons.
- Release keeps heroes within about half a screen of Kiro on lands with a goal.
- Pause menu: new Display section (Hint arrows, Buff line, Chest messages, Ascended Forms, Graphics, Show on map, Party health bars), a Report a bug button that copies the details, and a toast when a new build loads.
- Chest messages are now one short line (e.g. "Rare chest · CDwn -19% · Regen +2%/s · AttUp +10% · +15% HP"). Settings: Short, Full or Hide. The buff line under the stats card can be hidden.

## 23 Dec 2026 (arrow safety pass, health bars option)
- The guide arrow is now drawn in a final safety pass, so a problem earlier in the frame can no longer hide it.
- The pause menu's "Party health bars" row now has its Show and Hide buttons (they were only filled in on the main settings screen).
- The pause menu shows the build name at the bottom, so an old cached copy is easy to spot.

## 23 Dec 2026 (guide arrow under the top cards)
- When the target is above Kiro and off screen, the guide arrow used to sit at a fixed height that was hidden behind the stats card, buffs line and hero cards. It now sits just below whatever is at the top of the screen.

## 23 Dec 2026 (Memory Flames arrow, part 2)
- The Memory Flames arrow now takes priority over every other guide in Ashgrim's Hollow (Grey shard, portals, bosses), until all five flames are lit.

## 23 Dec 2026 (Memory Flames arrow)
- Ashgrim's Hollow: the guide arrow to the next Memory Flame (and the three lessons) now shows even when a portal is open in the land.
- Settings: "Kiro 2: use your Kiro 1 kills as strength" is renamed "Second journey (Infernal Armour): count your first journey's kills as strength".

## 23 Dec 2026 (Masked Host retry fix)
- "Retry the Masked Host now" restores Kiro's health and counts as the Host's trial again. Before, Kiro started the retry with no health, fell at once, and the loss was not counted as a Host attempt (no weakening, no retry button).

## 23 Dec 2026 (tap alignment)
- iPhone: button taps now line up with the drawn buttons. Big button sizes use transform scaling instead of zoom, and the page stays pinned to the top so fixed buttons can't drift below their touch areas.

## 23 Dec 2026 (cooldown card, Masked Host helpers, boss rush)
- The Storm Cloud and Elder Nimbus's baby clouds now use every cooldown reduction.
- Pause menu: a Cooldowns card shows your total cut and where it comes from.
- Unified World: "Masked Host 37/100" progress in the top card; Boss rush (setting, on by default) spawns bosses twice as often after 50.
- Masked Host: "Host weakened ×N (−X%)" shows in the fight and on the loss screen; "Retry the Masked Host now" restarts at once, with no pop-up.
- Songs show a "−20%" pop-up over each button they shorten; Hero buttons and the Crown glow for 2 s when ready.

## 22 Dec 2026 (cooldowns and the Masked Host)
- Cooldowns: every cooldown reduction now also shortens the Hero forms and the Crown; Infernal also halves Nyxara's Dusk Regent rotation; Party On ultimates use all reductions; songs also shorten Kiro's Thunder, Release/Gather and Omni Slash; Star power cuts cooldowns 5%, 10% or 15%; Elder Nimbus's Healing Rain cuts every cooldown 10%. Cooldowns can never be cut more than 95%.
- The Masked Host now appears after 100 bosses in the Unified World (was 1000).

## 22 Dec 2026 (more settings)
- New settings: Auto-use ultimates (Off, Heroes, All), Hint arrows (On, Faint, Off), Confirm before New Game+ (tap the button twice), Night mode (dimmer screen).

## 22 Dec 2026 (QA: left-handed layout in landscape)
- Left-handed button side, phone landscape: the Trinity Summon and Fusion All buttons moved to the right and covered the Atlas and pause buttons. They now sit lower, below Atlas and pause, at every button size.
- Left-handed: the "Drag here to move" hint now follows the movement area to the right side instead of sitting under the Auto button.

## 21 Dec 2026 (new settings)
- New settings: Button size (Normal, Large, Extra large), High-contrast buttons, Cooldown numbers (Show or Sweep only), Screen shake (Full, Low, Off), Flash effects (Full or Reduced), Party On effects (Full or Simple), Button side (Right- or Left-handed), Dialogue text size (Normal or Large), Story pace in New Game+ (Full, Short, Minimal). Saved on this device.
- With big buttons, the Crown moves beside the Hero column instead of covering the pause button.
- Nyxara's ultimate button is now the same size as the other heroes' ultimates; while Abyssal Tempest cools down it shows the next Dusk Regent move and the Tempest countdown only.

## 21 Dec 2026 (QA: Nyxara button in landscape)
- Phone landscape: the Crowned Nyxara button is smaller there (60 px), so the move name, Tempest countdown and "Tempest" label spilled out of the circle and the label was cut off. They now use slightly smaller text in landscape and fit inside the button. Portrait is unchanged.

## 21 Dec 2026 (Nyxara button readability)
- Crowned Nyxara's button while Tempest is out: the move name sits on top in small text, the Tempest countdown is big and bold (19 px), with a small "Tempest" label, all in white on the dark cooldown sweep.
- How to Play now says Ascended Forms unlock after New Game+ 1, and that Nyxara stays in even runs once unlocked.

## 21 Dec 2026 (Tempest button)
- Crowned Nyxara's button: once Abyssal Tempest is summoned, it stays on the field and the button shows its cooldown sweep like Seven Sins ("Tempest 20s"). While it is out or cooling down, tapping the same button uses the Dusk Regent rotation (Feather Eclipse, Blindsight Veil, Last King's Roar).

## 21 Dec 2026 (Nyxara from the start)
- Once Nyxara is unlocked, she is in the team from the start of NG+2 and every later run, with the forms she has earned. Aurelith, Vaelzareth and Dravoryn still join along the way in even runs.

## 21 Dec 2026 (pet cloud, buttons, Ascended Forms)
- The Storm Cloud pet now stays with Kiro in every form once unlocked (not only in Seed Form), except on the journeys he must walk alone.
- Fusion All and Trinity Summon buttons are hidden on the solo journeys (Lightless Cave, Skeleton Gate, Grand Ball, Seed Origin gate) where they could not be used.
- The "Keeper of the Undivided Heart" title (close the three wounds) is removed; the act itself remains.
- Ascended Forms unlock after finishing New Game+ 1 (from NG+2), and stay unlocked.

## 21 Dec 2026 (Fusion All in Party On)
- Kiro can now use Fusion All during Party On, including the Celebration Garden. Party On no longer blocks or undoes the fusion; the Fusion All party member steps aside while Kiro is fused.

## 21 Dec 2026 (level stars in menus)
- The main menu's Continue line, the pause menu's manual save line, and the Load Saved Data panels now show level stars instead of empty boxes at very high levels.

## 21 Dec 2026 (Nyxara level star)
- Nyxara's card now shows the black level star like the other heroes, instead of an empty box.

## 21 Dec 2026 (QA: touch targets)
- Settings option buttons and the cinematic Skip button are now 44 px tall (were 40 px), the minimum comfortable tap size on phones.
- New automatic check (`qa/touch.py`) that every visible button on the main screens is at least 44×44 px on a phone. App cache updated to v59-touch1.

## 21 Dec 2026 (Party ultimates, Purge, Nyxara levels)
- Party On ultimates: Aurelith Holy Waves, Vaelzareth Arise Seven Sins (15 s), Dravoryn Gates of Hell, Nyxara Abyssal Tempest (10 s) every 45 s; Trinity Chains of Heaven (10x damage, bind 6 s, bosses 4 s) and Elder Nimbus Healing Rain (8 s, 12.5% a second, removes harmful effects) every 20 s. The Messiah Soul is Fusion All's only.
- The Purge can no longer be missed: in odd New Game+ runs with adult Nyxara and Elder Nimbus, the Unified World's New Game+ milestone waits for it, and it starts sooner after the Seneschal.
- Nyxara joins the levelling system: her kills raise her level (on her card), adding up to +50% damage and toughness. Heroes 1000+ levels above another share 60% of their new kills with the heroes below until the gap is under 1000.
- Crowned Nyxara uses her Dusk Regent rotation while Abyssal Tempest is active or cooling down; Abyssal Tempest goes first whenever it is ready.

## 20 Dec 2026 (QA: offline check)
- New automatic check that both app versions and Kiro 2 install, cache their files and open with the network off. All pass. No game changes.

## 20 Dec 2026 (Party On Messiah Souls)
- Adult Nyxara's rotating ultimates button now uses black text, like Abyssal Tempest.
- Party On: Trinity and Fusion All use their ultimate. Every 45 s each calls a Messiah Soul that fights for 20 s (it does not split, and leaves if Kiro fuses himself).

## 20 Dec 2026 (QA: speaker colour)
- The Shadow's name in his Heart Trial line now uses his usual purple (it was a slightly different shade). Other colour variants are intentional and were kept.
- Private app copy: a catch-up branch with all 20 Dec changes is waiting for the owner.

## 20 Dec 2026 (baby cloud balance)
- Elder Nimbus's baby clouds now deal 20% damage each (was 50%), and their slow (2.5 s) and freeze (1 s) last half as long. Measured: about 10-20% more damage than the old Elder Nimbus.

## 20 Dec 2026 (Hero buttons, Party On, Elder Nimbus)
- The three Hero buttons now look like Crowned Nyxara's: white text with the swords above the number. Abyssal Tempest's text is black.
- Party On: every hero walks around slowly and freely near Kiro and uses a signature skill every 7-10 s; Elder Nimbus stays at Kiro's side.
- Elder Nimbus no longer strikes by itself: five baby clouds (white, gold, red, purple, black, no pacifiers) circle it and strike like the old Storm Cloud, each at 50% power.

## 20 Dec 2026 (QA: menus on phones)
- Checked that the start menu, settings, pause, World Atlas, game over and New Game+ screens fit a phone in landscape (844×390) and portrait (390×844): every button is on screen or reachable by scrolling. All fit; no game changes. New check `qa/fit.py` (tier 2) keeps it that way.

## 20 Dec 2026 (QA tooling)
- New automatic check (`qa/appcheck.py`, part of tier 2): both app copies must have exactly one game script with the update checker after it, and must load, start a new game and register for offline play with no errors. It catches the 20 Dec app bug. No game changes.

## 20 Dec 2026 (QA)
- Fix: in the installable app, the update-checker script had been inserted in the middle of the game, so everything after it (the Kagami secret, New Game+ field requests, Angel pacing and later story parts) either never ran or stopped with an error. The checker now sits after the game, and the app matches the web version.
- The Storm Cloud and Nimbus now show the cloud portrait in dialogue and the story archive.

## 20 Dec 2026 (Echo trials)
- NG+1, NG+3 and other odd New Game+ runs skip the heroes' Echo dialogues and fights at the Origin (they belong to the original journey); each hero keeps the two Echo orbs.

## 20 Dec 2026 (Soul Eater and song)
- Ultimate Kiro: new passives Soul Eater (below 20% HP or after losing 20% within a second: heals 5% of damage enemies take for 10 s, no cooldown) and Soul Feeder (over 40% lost within a second: invincible for 5 s, hits are turned back on the attacker). Regenerates 10% HP a second, like Fusion All.
- Transformed Aurelith's song: every 9 s, heals the whole party (Nyxara too), 1.5 s invincibility, everyone's cooldowns drop 20%; the song lasts 3 s.
- Portrait Hero column now has a fixed spot above the ultimate row, so it no longer moves when rotating or when ultimates appear.

## 20 Dec 2026 (pacing)
- Portrait: the Hero column now sits above the ultimate row, so Holy Waves no longer covers Aurelith's Hero button.
- New Game+ pacing: shorter opening (3 lines after the narrator), power talks wait for a quiet moment and arrive together with 2 lines each, short Guardian Angel scenes, and varied short field requests. NG+1 reading time in the first 10 minutes fell from 44% to 23%.
- Hero-form unlock text now says 40 seconds every 60 seconds, matching the game.

## 20 Dec 2026
- Hero transformations and Nyxara's Crown: 60 s cooldown, halved to 30 s by the Infernal Divine Armor. The Crown button shows the same cooldown sweep as the Hero buttons.
- Portrait phones: all Hero buttons stack in one column on the far right with the Crown on top; the Crown no longer covers Gather during Trinity.
- The Masked Host's trial now comes before the New Game+ choice, so it can't be skipped by accident.
- Ashgrim's Echo and Hades now look the same in dialogue as in their fights.
- Nyxara's Crown is now a pink "⚔ Hero" button above the three heroes' Hero buttons. Her rotating ultimates and Abyssal Tempest share one spot: rotating ultimates as adult, Abyssal Tempest when crowned.
- Fixed: Nyxara's Crown button (and similar ability buttons) no longer stay on screen during cutscenes, dialogue and menus.
- New Game+ dialogue flows better: scenes that used to flash, pause and restart between pieces now play as one conversation; back-to-back talks continue in the same box; very long scenes pause after 8 lines and continue after 300 more enemies or any boss. No lines were removed.
- Seven Sins: spin attack now swings its hammer instead of a scythe. New skill Seven Sins Harassment: every 14 s, seven little coloured Seven Sins run around for 7 s and set enemies on fire in their colours (3 s, damage every second).
- Fixed: with the Infernal Divine Armor, Fusion All now really combines Kiro's and all three heroes' strength plus 50% (x7.2); it used to make Kiro slightly weaker (x0.96).
- Fixed: the Infernal Divine Armor's "walk 20% faster" bonus was described but never applied; it now works.
- Infernal Divine Armor rebalanced: skill cooldowns and the heroes' and Nyxara's ultimates are 50% shorter (were instant); debuffs that land last half as long and deal half their damage over time; after 3 hits in one second, further hits that second are nullified.
- Nyxara no longer appears before her egg scene in the first playthrough; she joins when the scene ends.
- The second echoes of Aurelith, Vaelzareth and Dravoryn now show their Fruited forms in dialogue (they used to look like sprouts) and speak as "…, Fruited".
- Fixed: on-screen buttons could stay hidden after opening the World Atlas or pause menu on a phone, because their close buttons were far down a long list. Both now have an always-visible ✕, a pinned Resume / Return button, and a safety check that brings the buttons back if any screen is left stuck.
- Transformed Vaelzareth holds his scythe at his left, taller than him, so it no longer covers his face or horns in dialogue.
- Automatic QA: new boss-difficulty bot (`qa/balance.py`) measures time-to-win and damage taken for each main boss. Measuring only; no game numbers changed. Every main boss can be beaten (Guardian Angel about 40 s, the Shadow about 70 s).

## 19 Dec 2026
- New opening for ? ? ?: the squirrel wants "to be more than small... to matter". The Father and Nyxara answer it in the endings.
- NG+5 secret: Kagami Ren, the hidden illustrator, with hints from NG+1, horror sound cues and an "accidental recording".
- True Fruited Dravoryn: fiercer scarred eye and a small black prism.
- Dialogue pass: Nyxara is never called by her old name, Vaelzareth's lines fit his blindness, the Masked Host's name is consistent, long lines split.
- Dialogue boxes fit phone landscape screens.
- Automatic QA: checks every update for bugs, dialogue, visuals and old saves.
- Automatic QA: long playthrough checks no longer fail on the blocked web-font request in the test sandbox.
