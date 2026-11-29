> **Standing rules now live in `CLAUDE.md`** (loaded automatically). This file is the history log. Per export run
> `python3 scripts/team/update.py <export>` (or `/export <export>`); state is in `workspace/team/state.json`.

# Hand-off notes: Pokémon Rejuvenation Chapter 8 team analysis

Read this first in a new session. It's the current state as of **2026-11-05, after the 10:14 export (414 mons)**. The live guide is the report page
(`output/chapter8_report.html`, also published at https://claude.ai/artifact/DvaTJ8A4uqwsyDihPii6DS).

## Player and rules (confirmed by Vincent)
- V14, **Classic Mode teams** (walkthrough sets; if a battle shows two sets, use the bigger/higher one).
- In **Chapter 8**, just finished Chapter 7, **7 badges** (Glacier Badge). **Level cap 55**.
- Hard-mode style: big fights are 6v6, many are doubles. Wants **one six for all of Chapter 8, no swapping per field**.
- **Legal moves:** level-up ≤ 55 (incl. evolution / Lv 1 moves), Egg moves, **all TMs obtainable in Chapters 1–7**
  (71, see `workspace/team/allowed_tms.json`), **tutors unlocked at 7 badges** (Luck's Tent tiers 0/3/5/7 = Marshie,
  Margo, Marvin, Marnie; Wispy Shop; Kakori/Terajuma Beach), plus anything the mon already knows.
  Not allowed: Move Relearner, Life Orb, Megas (Omni Ring is Chapter 12), Trick Room (TM92, about Chapter 9).
- **Do not suggest Chapter 8 pickups** (TMs like Rock Blast TM134, Akuwa Town tutors incl. Bounce, Zoroark/Electrode
  Crests, Chapter 8 shadow catches). He reviews those at the end of the chapter.
- Report preferences: start with the **lead / mid / closer** table. Keep it condensed: team table, Active-box tier list,
  to-do list. Metadata stays hidden in the page (`<script id="report-data">`).

## Current recommendation (one six, singles and doubles)
| Role | Pokémon | Ability | Nature | EVs | Item | Moves | Change in game |
|---|---|---|---|---|---|---|---|
| Lead | Annihilape | Defiant | Adamant | 252 Atk / 252 Spe | Black Belt | Close Combat, Shadow Punch, **Sucker Punch**, Protect | teach Sucker Punch over Fire Punch (Vincent can teach it) |
| Lead | Gholdengo | Good as Gold | Modest | 252 HP / 252 SpA / 4 SpD | Metal Coat | Make It Rain, Shadow Ball, Recover, Protect | none |
| Mid | Rhyperior | Solid Rock | Adamant | 252 HP / 252 Atk / 4 SpD | **Hard Stone** | Stone Edge (learns at Lv 54 naturally), Headlong Rush, Slack Off, Protect | item: Focus Sash → Hard Stone (from Lapras) |
| Mid | Glaceon | Ice Body | Modest | 252 HP / 252 SpA / 4 SpD | Never-Melt Ice | Freeze-Dry, Blizzard, Icy Wind, Protect | done |
| Closer | Golisopod-Aevian | Skill Link | Adamant | 252 HP / 252 Atk / 4 SpD | Soft Sand | Bone Rush, Pin Missile, Swords Dance, Protect | none |
| Closer | Leavanny-Aevian | Intimidate | Adamant | 252 Atk / 252 Spe / 4 HP | **Focus Sash** | Rage Powder, X-Scissor, Dragon Claw, Protect | item: Dragon Fang → Focus Sash (16 boss hits OHKO it) |

As of the 11-05 export the party IS this six; only the two item swaps remain. Vincent levels naturally (no grinding).
Benched: Azumarill (Huge Power, best bench, ties Gholdengo), Whiscash, Lapras-Aevian. Donphan is S tier alone but lowers the team score (doubles up on Ground). Game plan: lead for fast damage (remove Typhlosion before Eruption);
Rhyperior walls Fire; Glaceon's Icy Wind slows foes; **Leavanny Rage Powder → Golisopod Swords Dance → sweep**.
Lead tweaks only: Eli & Sharon → Rhyperior + Gholdengo; Groudon → Glaceon leads, Gholdengo sits out; Giratina → lead the
closer pair; Amber → Rhyperior leads; Texen (bring 3) → Gholdengo, Annihilape, Golisopod.

Scores (current party as built → new six): overall 1.31 → 1.36, doubles 1.40 → 1.45, singles 1.21 → 1.25.
Robustness: Rhyperior, Golisopod-Aevian, Annihilape in 8/8 weightings; Gholdengo 7/8; slots 5–6 are a near-tie
(Glaceon + Leavanny is the best *ready-now* pair; Meganium is +0.2% but needs a Lv 25 Chikorita raised).
Swords Dance check: Golisopod one-shots 51/68 boss mons, or **60/68 after one Swords Dance**.

## Key findings to remember
- **Aevian perks are in the damage maths:** Skill Link (5 hits), No Guard (accuracy), Rock Head, Grassy Surge, Tough Claws,
  Fur Coat, Filter, Intimidate, Lunar/Solar Idol, Whiscash Crest Grass immunity, Deep Earth Gravity accuracy,
  always-crit moves (Flower Trick, Frost Breath). Magic Bounce and Rage Powder can't be scored for damage; they're
  credited as support.
- **Forum sentiment (rebornevo.com; Reddit is blocked by the environment service):** Aevian Golisopod = "THE MVP" (V14);
  Hisuian Electrode "breaks the midgame" (needs its Chapter 8 crest); Shadow Cacturne praised; Aevian Froslass "a demon".
- **Chapters 1–7 collection: complete** (11-05 export). New catches: Totodile (unevolved, evolves on next level-up), Aevian
  Froslass, Azumarill (Mystery Egg), Throh, Runerigus, Cinccino, Fidough, Galarian Corsola. Cairo crests all bought.
- Mystery Egg hatched **Azumarill (Huge Power)**, the best possible result.

## Files
- `output/chapter8_report.html`: the guide (generated by `scripts/team/make_report5.py` from the latest export + `f11_*.json` + `team/promote_final_<date>.json`, then `box_audit.py` adds section 04).
  Tier list tags: only **Party**. Tiers are Chapter 8-specific (scored vs the remaining Ch8 bosses).
- `output/Rejuvenation_Team_Workbook_v50.xlsx`: Vincent's workbook with Ch8 tabs. **Its Ch8 tabs show an older six
  (Hariyama/Tangrowth) and older move rules. Use the report, not these tabs.**
- `output/Rejuvenation_Pokemon_Database.xlsx`: every Pokémon with stats, learnsets, moves, abilities.
- `workspace/`: everything the analysis reads (game data, boss teams, roster). `workspace/party_and_boxes_2026-11-05.txt`
  is the latest export (roster: `workspace/team/roster2.json`). Box layout: party = #1–6, Active box = #364 onward
  (set `ACTIVE_START=364` for run.py), everything else is Overflow.
- `scripts/team/engine.py`: damage calc and matchup engine. `bosses.py`: Chapter 8 battles (walkthrough Classic sets) and
  field effects. `run.py`: team search. `finalize.py`: builds and per-battle plans. `pair_test.py` / `egg_test.py`: what-ifs.

## How to re-run (from the repo root)
```bash
cd workspace
export MOVE_RULES=ch7            # Chapter 1-7 TMs + 7-badge tutors
# optional: export EXTRA_TMS=TM134   # only once a Chapter 8 TM is allowed
for f in native Singles Doubles; do FORCE_FORMAT=$f python3 -I ../scripts/team/run.py "$PWD" team/roster.json team/r_$f.json; done
export MOVES='{"Golisopod (Aevian Form)":["Bone Rush","Pin Missile","Swords Dance","Protect"],"Annihilape":["Close Combat","Shadow Punch","Fire Punch","Protect"],"Gholdengo":["Make It Rain","Shadow Ball","Recover","Protect"],"Rhyperior":["Stone Edge","Headlong Rush","Slack Off","Protect"],"Glaceon":["Freeze-Dry","Blizzard","Icy Wind","Protect"],"Leavanny (Aevian Form)":["Rage Powder","X-Scissor","Dragon Claw","Protect"]}'
for f in native Singles Doubles; do TEAM="Golisopod (Aevian Form)|Annihilape|Rhyperior|Gholdengo|Glaceon|Leavanny (Aevian Form)" FORCE_FORMAT=$f python3 -I ../scripts/team/finalize.py "$PWD" team/r_$f.json.pkl team/f9_$f.json; done
```
New export: replace the .txt, then `python3 -I ../scripts/team/roster.py "$PWD" <export.txt> team/roster.json`
(roster.py needs `scripts/` on the path, so run it from `workspace/`). Walkthrough/wiki/forum hosts allowed in this repo's
cloud environment: rejuvenation.wiki.gg, bigjra.github.io, www.rebornevo.com, pokeapi.co.

## Next up (Vincent's plan)
1. Make the team changes in game (report section 01), then do the to-do list (section 03).
2. End of Chapter 8: send a new export; review Chapter 8 pickups (Rock Blast TM134 for Golisopod, Zoroark/Electrode Crests,
   Shadow Tatsugiri, Akuwa tutors) and re-run for Chapter 9 (Trick Room arrives).

## Standing procedure for every new export (Vincent's request, 11-05)
Report: (1) new mons since the previous export, (2) Active-box yes/no (tier vs Active median ~0.50, weakest ~0.2-0.3),
(3) for keepers: ability, nature, EVs, 4 moves. Move rules for this check: level-up <= 55, Egg, Ch1-7 TMs, known moves
(no tutors). Run from workspace/: `MOVE_RULES=ch7_notutor python3 -I ../scripts/team/new_mons.py "$PWD" team/<old roster>.json team/<new roster>.json team/new_mons_<date>.json`
- Box audit (report section 04): `python3 -I scripts/team/box_audit.py output/chapter8_report.html <new export> <old export> <old ACTIVE_START>`.
  It finds the Active box by the A-Z reset after the party. 10:27 export: Active starts at #357 (58 mons), Overflow 350.
  Active-box bar (Vincent, 11-05): only mons strong enough to contend on their own, genuinely top tier; the bar is high.

## Report rebuild (since 10:43 export)
```bash
cd workspace
python3 -I ../scripts/team/roster.py "$PWD" <new export> team/roster3.json
PICK=<overflow dumps> MOVE_RULES=ch7_notutor python3 -I ../scripts/team/new_mons.py "$PWD" team/roster2.json team/roster3.json team/promote_<date>.json
python3 -I ../scripts/team/current_box.py <new export> party_and_boxes_2026-11-05.txt team/f11_native.json   # Overflow scan + Active tiers
python3 -I ../scripts/team/make_report5.py <new export> <old export> team/f11_native.json team/f11_Singles.json team/f11_Doubles.json team/promote_final_<date>.json ../output/chapter8_report.html
python3 -I ../scripts/team/box_audit.py ../output/chapter8_report.html <new export> <old export> <old ACTIVE_START> team/promote_final_<date>.json "<note>"
```
- To-do list is verified against the export (party item/ability/nature/moves vs plan). Done items drop off automatically.
- Promote bar: A tier (>= 0.58) alone under BOTH move rules (with tutors and ch7_notutor), ready now (no unavailable
  item/trade), and species not already in party/Active. 10:43: Mudbray->Mudsdale, Passimian, Hariyama, Slowbro.
  Near misses: Clawitzer (B without tutors), Scraggy->Scrafty (needs Lv 39), Golett->Golurk (Lv 43 + capsule),
  Ursaring->Ursaluna (S but needs Peat Block).
- 10:43 export is byte-identical to 10:27. Active box has 43 mons below A tier: candidates for a cut review.
- "Team strength" panel now shows one-shot counts (66/68, 37/68 moving first, 60/68 after SD) + per-fight table.
- 10:55 export: all 4 promoted (Active now starts at #353, 62 mons; Overflow 346). Builds verified; only Hariyama's
  nature (Quiet → Adamant) is open. make_report5 now verifies promoted mons' builds; pass box_audit only the promotes
  still in Overflow (numbers shift between exports). Set EXPORT_LABEL for the header.
- Report layout (11-05 feedback): EVs shown as stacked top-2 (or 3) stats; no job text under team names; no fight-by-fight
  table; tier list has no intro legend and each card uses a written description from `workspace/team/blurbs.json`
  (add one for any new Active mon). Box audit shows only "Since last export" (completeness check kept as an HTML comment).
  Final step of every rebuild: `python3 -I scripts/team/highlight.py output/chapter8_report.html` bolds+underlines every
  Pokémon name; party mons use role colours (lead teal, mid amber, closer green).
- Box cleanup (11-05): `workspace/team/cuts.json` lists Active mons to move back to Overflow ("move") and borderline
  ("maybe"). make_report5 turns them into to-dos (auto-dropped once they leave Active); box_audit tags them. Kept despite
  low scores for future value: Zoroark (Ch8 crest), Electrode-Hisui (crest per forum; cut if it doesn't show in Ch8),
  Chandelure & Meowstic (Mega stones, Ch12), Ampharos-Aevian (crest, late), Froslass-Aevian, Sylveon (Hyper Voice at
  9 badges), Porygon-Z, Drapion-Aevian, Tangrowth (backup Rage Powder).
- 11:33 export: cleanup done (Active 43, starts #372). Vincent also moved Froslass-Aevian and all 5 "maybe"s out.
  Only Mismagius-Aevian (#398) still in Active. Meowscarada kept on purpose (his starter); removed from cuts.json.
  Second Annihilape (shadow: Sucker Punch/Explosion/Cross Chop/Swagger) is in Overflow; none of those help the party
  Ape (Sucker Punch/Explosion aren't in Annihilape's learnset; Cross Chop is Lv 22 relearn-only and weaker than CC).
- Role colours are now lead blue / mid amber / closer magenta (vars --lead/--mid/--closer in highlight.py).

## State at 11:44 export (last sheet before Vincent plays through Chapter 8)
- Party unchanged; Active box 42 (starts #373), Overflow 366. Box cleanup complete (Mismagius-Aevian moved).
- Open to-dos: Annihilape Sucker Punch replaces Fire Punch (same 38/68 one-shots, +1 moving first: Gengar; Fire Punch had
  no unique KOs); Rhyperior Stone Edge at Lv 54.
- Next time: end-of-Chapter-8 export → run the standing procedure (new mons, promote scan, cut list), then review
  Chapter 8 pickups (Rock Blast TM134, Zoroark crest, Akuwa tutors) and re-run for Chapter 9 (Trick Room).

## Move rules, refined (11-05, after the cleanup)
- Tutors: only those with a wiki badge number <= 7 (Luck's Tent 3/5/7 Badges incl. Hiyoshi City, Terajuma Beach 5 Badges).
  No-badge tutors (plain Luck's Tent, Wispy Path Shop, Akuwa Town, Goomidra, Neo East Gearen, Axis High) are skipped.
  engine.py ALLOWED_TUTORS updated; the current six is unaffected (all its moves are already known).
- Move Relearner (still not allowed) is the big lock: it unlocks relearner-only moves (e.g. Rage Fist on Annihilape,
  Hammer Arm on Rhyperior) AND any level-up move below a mon's current level that it never learned. Future builds should
  treat "level-up" as moves at or above the current level, unless already known. Already-recommended bench builds that
  break this: Azumarill Aqua Tail (Lv 21) / Play Rough (Lv 25), Cursola Strength Sap (Lv 35).
- Vincent: Showdown player; wants the most meta, community-proven builds (Aevian gimmicks, crests, Trick Room when it
  arrives); fine retrying; goal = best team for the CURRENT chapter only. Factor speed tiers / AI behaviour into builds.

## Move Relearner unlocked (11-05, after 11:44 export)
- MOVE_RULES=relearn: Ch1-7 TMs + badge tutors (<= 7) + every level-up move <= cap + relearner-only moves + Egg (breeding).
  Runs: team/r_relearn_{native,Singles,Doubles}.json(.pkl), finals team/f12_*.json (report now reads f12).
- Six unchanged (best team; Ludicolo swap is +0.4% but loses Rage Powder). New party moves:
  Annihilape CC / **Rage Fist** / Sucker Punch / Protect (Rage Fist: 38 → 44 one-shots after 1 hit, 54 after 2;
  engine models it at base 50, so team counts undersell it); Gholdengo Make It Rain / Shadow Ball / **Power Gem** / Protect
  (+4 one-shots); Rhyperior Headlong Rush / **Rock Blast** / Slack Off / Protect, Stone Edge at Lv 54 replaces Rock Blast.
  Team: 66/68 one-shot, 39/68 moving first (was 37).
- Active-box relearner builds: workspace/team/upgrades_relearn.json (all moves validated legal vs relearn_1144.json).
  Big ones: Camerupt Eruption (Modest mint), Glalie-Aevian Grassy Glide + Grassy Surge capsule, Porygon-Z Nasty Plot,
  Feraligatr Agility (Adamant mint), Crobat Tailwind, Throh Storm Throw/Bulk Up/Wide Guard, Arcanine/Solrock Flare Blitz,
  Azumarill Aqua Tail/Play Rough. Report section 02 shows cards that flip to Done once the export matches.
- Sections now: 01 team, 02 relearner upgrades, 03 tier list, 04 to-do, 05 box audit.

## 13:03 export (relearner changes made) + Lv 55 assumption
- Vincent levels anyone in consideration to 55, so scoring uses team/roster5_lv55.json (all levels = 55) and every
  level-up move <= 55 counts. Runs: team/r13_*.json(.pkl), finals team/f13_*.json (report reads f13).
- Party matches plan (Rage Fist, Sucker Punch, Power Gem, Stone Edge learned). Six still best. 66/68 one-shot, 39 first.
- 24 Active relearner builds done. Open: Meowscarada Knock Off (Lv 52), Zoroark Nasty Plot (Lv 52), Runerigus Adamant mint.
- Overflow promotes at Lv 55 (team/promote_final_1303.json, builds shown as cards in report section 02):
  Braviary, Golett→Golurk (Iron Fist), Clawitzer, Stantler→Wyrdeer (capsule Intimidate), Scraggy→Scrafty,
  Slowking-Galar (knows Trick Room), Palossand. Near misses: Swampert (Water/Ground role covered), Slowking (Slowbro),
  Musharna (Musharna-Aevian); gated: Ursaluna (Peat Block), Exeggutor-Alola (Leaf Stone), Nidoking (Moon Stone).
- Runerigus = optional cut once Golurk/Palossand are promoted (cuts.json "maybe").

## 13:29 export: team rebuild review
- Party = Golisopod only (Vincent emptied it to re-pick). Party size is now auto-detected (current_box.party_size: the
  Overflow run starts at the first 'A…' name that sorts below the previous entry). run.py still takes PARTY_N env.
- 6 of 7 promotions landed with exact builds (Golurk in Active; a second Golett stays in Overflow). Runerigus → Overflow.
- Search (Party+Active only: POOL_NO_OVERFLOW=1, Lv 55, relearn): r14_*.json, f14_*.json. Best six = same six
  (native 1.357, singles 1.250, doubles 1.465). Chandelure-for-Gholdengo ties (1.357; better doubles 1.482, worse singles
  1.229). Trick Room six (Camerupt + Slowking-Galar) 1.296, clearly worse.
- Win-con check (alone, Lv 55): Golisopod +2 SD 60/68 one-shots but only 11 first (Spe 77); Annihilape Rage Fist after
  1 hit 44 (36 first), after 2 hits 54 (44 first), one-shot by only 5/68; Porygon-Z +2 NP 57 (47 first) but 2-shot by
  53/68. Plan: Annihilape = main win con, Golisopod = backup closer. Slowking-Galar: Power Gem > Venoshock (no Sludge Bomb).

## Full Chapter 8 coverage (after Aelita loss, 13:29 export)
- The model only had 12 fights. bosses.py WALK now has 22 (added Aelita, Narcissa, Danni & Layla, Troye & Helen, Zena,
  Kyogre, Holly & Rorim, Manaphy, ??? Factory, Marcie & Chikie; 113 boss mons). Skipped: POV/virtual-trainer fights
  (Pryce/Clair), partners, small grunt fights, Malamar's Lv 50–90 Inkay gimmick. Late fields are rough approximations.
- Engine: foe type gems 1.3x, Gem/itemless Acrobatics 2x; Speed Boost foes x1.5 Speed, Unburden x2; Kyogre rain.
- NEW SIX (r15/f15, Party+Active, Lv 55, relearn): Annihilape + Arcanine (lead), Chandelure + Lapras-Aevian (mid),
  Golisopod-Aevian + Glalie-Aevian (closer). native 1.277 / singles 1.180 / doubles 1.407 vs old six 1.256/1.160/1.388;
  best in 6/8 weightings. One-shots 105/113 (65 first) vs old 100/113 (56). Goli +2 SD 95/113; Ape RF 67 (1 hit) / 83.
  Hardest: Kyogre (nobody one-shots). Chandelure is one-shot by 16 boss mons (keep Focus Sash).
- make_report5 now verifies EVs (stats >= 100) and finds the Active copy when a mon isn't in the party.

## 14:24 export (426 mons)
- Party = the new six, fully built (to-do list empty). Old six members Gholdengo/Rhyperior/Glaceon/Leavanny in Active.
- Layout now: party #1–6, Overflow A–Z #7–366, a new-catch box #367–378 (unsorted), Active #379–426 (48).
  current_box.active_start: last A/B-name reset whose previous entry starts with M–Z; box_audit uses it too.
- 12 new catches scored (team/new_mons_1424.json): none reach A. Best: Gastrodon West Aevian (Ground/Fairy) 0.552,
  Roselia-Aevian → Roserade-Aevian 0.548 (needs Sun Stone). Rest C/D.
- Evolution items: Vincent evolves catches immediately if the item exists in Ch1-7 (engine ITEMS_CH1_7: all elemental
  stones, Upgrade, Reaper Cloth, Sachet, Whipped Dream, Galarica, Apples, Metal Coat). Peat Block, trade evos etc stay gated.
  Re-scan r16 (22 fights, Lv 55): no Overflow mon reaches A. Roserade-Aevian 0.548, Roserade 0.506, Gothitelle 0.480.
  Near: Musharna 0.570, Exeggutor-Alola (Leaf Stone) 0.567. Team option: Meganium (Chikorita #55, Lv 25) + Rhyperior for
  Glalie + Lapras = +1.1%, better in 8/8 weightings but small; not recommended unless he wants to raise Chikorita.
  Engine only follows each species' first evolution branch (e.g. Eevee → Vaporeon).

## After Aelita (singles-first rebuild)
- Vincent beat Aelita with the counter six (Goli lead, Gholdengo for Hawlucha, Rhyperior for Blaziken/Staraptor, Lapras Sing).
- Engine env: DONE=aelita,narcissa (fights beaten), SINGLES_W=2 (singles count double; his preference: CPU singles are
  the hard part). Protect is the 4th move on every mon. Runs r17_*.json, finals f17_*.json.
- NEW SIX: Annihilape + Chandelure (lead), Rhyperior + Exeggutor-Alola (mid; Exeggcute #101 Lv 36 + Leaf Stone),
  Golisopod-Aevian + Glalie-Aevian (closer). Out: Arcanine, Lapras-Aevian (back to Active).
  native 1.200 / singles 1.136 / doubles 1.348 vs previous six 1.164 / 1.093 / 1.332; wins 8/8 weightings.
  One-shots 99/103 remaining (singles 40/44) vs 95 (39); fewer "moving first" (44 vs 58): slower but bulkier.
  Best-score six (1.204) used Ludicolo instead of Glalie, but worse in singles; not chosen.
- Singles win cons (44 singles boss mons): Golisopod 31 one-shots (37 after SD), one-shot by 6; Annihilape 22/27/32
  (fresh/1/2 hits), one-shot by only 2. Golisopod stays the main win con in singles.

## Correction: no Alolan Exeggutor (11-05)
- Bug: engine took the FIRST evolution entry. Entries are 5 fields (target, form, method, param, condition); the first
  Exeggcute entry is the conditional Alolan one. New engine.evo_paths(): skips entries with a condition, respects
  gender-locked methods, and enumerates EVERY route (Eevee, Oddish/Gloom, Tyrogue, Wurmple...). run.py scores each route.
- Re-run r18 (DONE=aelita,narcissa, SINGLES_W=2) + exhaustive.py (every six from the top ~25): top 12 sixes within 0.4%,
  i.e. a tie. Picked on practicality: FINAL SIX = Annihilape + Chandelure (lead), Rhyperior + Azumarill (mid),
  Golisopod-Aevian + Glalie-Aevian (closer). All already built (only Rhyperior/Azumarill to party, Sitrus on Azumarill).
  f19b_*.json: 100/103 one-shots (singles 41/44), same as the Exeggutor version, but Azumarill is one-shot by 3 boss
  mons vs Exeggutor's 19. Exeggutor version only wins Groudon (0.60 vs 0.41).
- Regular Exeggutor (Exeggcute #101 + Leaf Stone, Chlorophyll) = A tier bench, the Groudon specialist (promote json 1424).
- Tier cutoffs rescaled (remaining fights + singles x2 compress scores): S .60 / A .53 / B .48 / C .40.
  Top 5 = the team core (Golisopod .649, Annihilape .622, Glalie .610, Azumarill .601, Rhyperior .597).

## 15:27 export: weakness rule + field-neutral rebuild
- Narcissa gauntlet = 3 battles (narcissa1/2/narcissa in WALK, '#N' picks the Nth listing). Beaten with Braviary +
  Mabosstiff in for Annihilape + Chandelure. DONE=aelita,narcissa1,narcissa2,narcissa.
- Box detection: Overflow ends at the first reset after a W–Z name; Active = next reset starting with A/B (a new-catch
  box can sit between). 15:27: Active #380–428; new catches Swinub, Delibird; Exeggcute evolved → Exeggutor (Active #428).
- Engine NOFIELD=1 switches field multipliers off. exhaustive2.py: every six from the top ~24, WEAK_MAX=2 (no attacking
  type super-effective on 3+ members; Whiscash Crest = no weaknesses; Levitate/Flash Fire/absorb abilities, Thick Fat),
  objective = average(field, no-field). Runs r20_* (field) and r20n_* (no field). Top 15 within 1% again.
- IDEAL SIX (Active-only, no training): Annihilape + Chandelure (lead), Azumarill + Whiscash (mid),
  Golisopod-Aevian + Glalie-Aevian (closer). Shared 2x weaknesses only Flying/Ghost/Ice/Water (2 each).
  f20: one-shots 95/103 with fields, 92/103 without; singles 39/44 both. Whiscash: EQ / Aqua Tail / Rock Tomb / Protect.
  Close alternative: Mabosstiff for Whiscash (better doubles, slightly worse singles).
- Report: section 02 now shows only open relearner cards (done ones disappear).
- Report consistency (11-05): make_report5 builds ACTIONS {export # -> what to do} for: party members not in the ideal six
  (move out), ideal-six copies in Active (move in), promotes still in Overflow (matched by species, never by number:
  the old #101 tag landed on Farfetch'd after renumbering), cuts. Saved to workspace/team/actions.json; box_audit
  highlights exactly those rows red (no tags) and the To do list carries the same items. Tier-list "Party" badge = the
  ideal six (section 01), not the current party. "Since last export" is split into columns by change type.
- 15:54 export: party = the ideal six, fully built; to-do empty, no red rows. party_size() now needs a 15-entry A–Z run (an 'A' name like Azumarill in the party had been mistaken for the Overflow start).

## Defensive-matrix rules (Vincent, 11-06)
- Rules: (a) no attacking type super-effective on 3+ of the six; (b) every type resisted or immune on >= 1.
  Net (weak − resist) is secondary. scripts/team/defense_search.py (env WEAK_MAX, RESIST_MIN, NET_MAX, NET_POS_MAX);
  Whiscash Crest = Sap Sipper (Grass immunity) — its only weakness, so crested Whiscash has none.
- IDEAL SIX: Annihilape + Gholdengo (lead), Azumarill + Mabosstiff (mid), Golisopod-Aevian + Glalie-Aevian (closer).
  Best-scoring six passing (a)+(b): 1.179 (vs 1.190 for Chandelure/Whiscash six, which fails (b): no Flying/Psychic/Ghost
  resist). Net +1 on Fire, Flying, Ghost, Fairy (switch-ins Azumarill, Gholdengo, Mabosstiff, Gholdengo).
  Zero-red option: Whiscash for Annihilape, 1.158 (−1.8%). f21_*: 93/103 one-shots (52 first) with fields, 89 without;
  singles 39/44; max one-shot threats on any member 9 (Mabosstiff).

## Option B = ideal six (11-06): rules (a)+(b)+(c) + field use
- scripts/team/rules_search.py: (c) = every type hit SE by >= 1 member's attacks; field users per fight = members with
  an attack boosted >= 1.2x by that field. 2,958 sixes pass (a)+(b)+(c) from a 42-mon pool; best per ace in
  team/rules_aces.json. Max field coverage 19/20 (Amber's Concert Venue: nobody has sound moves) costs ~8%.
- IDEAL SIX (Option B): Annihilape + Gholdengo (lead), Clawitzer + Musharna-Aevian (mid), Golisopod-A + Glalie-A
  (closer). Score 1.173 (A = 1.179), field users in 16/20 fights (A: 11/20). f22_*: 95/103 one-shots (50 first),
  89 without fields, singles 41/44; max one-shot threats per member 7 (Gholdengo). Uncovered fields: Zena, Factory
  (Electric fields), Giratina (Wasteland), Amber (Concert Venue).
- To do from 15:54 export: Clawitzer needs 252 HP / 252 SpA EVs + Sitrus (from Azumarill); Musharna-A Sitrus (Braviary's).
- 16:41 export (429): party = Option B six, fully built (Clawitzer EVs + Sitrus done). To-do empty, no red rows. New catch: Golett (Overflow; Golurk already in Active).
- 11-06: Musharna-Aevian Moonlight → Glare (speed control; Protect stays 4th). Leads unchanged.

## Smogon knowledge layer (11-06)
- Hosts added to the environment: www.smogon.com, data.pkmn.cc, pkmn.github.io.
- workspace/smogon/sets_gen9{ubers,ou,uu,ru,nu,doublesou}.json = Smogon analysis sets (pkmn.github.io/smogon/data/sets/).
  chaos_*.json (gitignored, 20 MB) = smogon.com/stats/2026-10/chaos usage (OU-1695, DOU-1695, UU/RU/NU-1630, VGC regG);
  usage_digest_2026-10.json = top moves/abilities/items/spreads/teammates per species per format (committed).
- scripts/team/smogon_meta.py: meta(species), usage(species, fmt), sd_name() (Rejuv → Showdown; Aevian/Idol → None),
  analogs(ability) = SV species running that ability (templates for Aevian forms: Skill Link → Cloyster/Toucannon,
  Tough Claws → Lycanroc-Dusk/Perrserker, Grassy Surge → Rillaboom/Thwackey).
- Use on every rebuild: compare each build with the meta sets/usage and flag meta moves that are legal under our rules.
  First pass (ideal six): Clawitzer meta = Water Pulse/Aura Sphere/Dragon Pulse(90%)/Dark Pulse(39%);
  Gholdengo meta third move = Recover (we use Power Gem for Fire coverage + fields); Nasty Plot/Focus Blast not legal.
- National Dex added (11-06): SV lacks many species (Dexit). sets_gen9nationaldex{,uu,ubers,doubles}.json + chaos
  gen9nationaldex-1630, gen9nationaldexuu-1630, gen9nationaldexdoubles-1500. Coverage of party+Active (55 species):
  39 SV, 7 National Dex only (Crobat, Cursola, Jellicent, Pangoro, Tangrowth, Throh, Unfezant), 9 Rejuv-only forms
  (Aevian/Idol → analogs by ability). Champions data not used: smaller roster + different mechanics = different meta.
- 11-06: Clawitzer item Sitrus → Mystic Water (meta uses damage items; rules unaffected). Dark Pulse kept over Dragon Pulse: both pass rule (c); Dark Pulse one-shots 49/103 vs 44/103.

## Sheet upgrades from "what I've learned" (11-06)
- scripts/team/sheet_extras.py: rules_panel() = Team rules (a)/(b)/(c) pass/fail + Half-Dozen-style defensive matrix
  (Weak/Resist/Net, abilities + Whiscash crest) and offensive matrix (SE/NVE/Net from attacking moves) for the ideal six;
  next_fights() = next 3 fights in walkthrough order (lead, one-shot answers, field users, setup/speed/one-shot threats
  with answers). Fights drop off via DONE=... when the f-file is regenerated.
- Level check: party members below 55 get "Lv X → 55" in the Change column and ONE combined to-do line.
- Header now shows real counts (boss mons / fights left) and the current move rules. Stale Rage Fist numbers removed.
- Vincent profile: Showdown player, wants meta/OP builds, hard rules (a)(b)(c), Protect 4th, one six per chapter,
  singles weighted, fields a bonus; verifies everything → accuracy and cross-section consistency matter most; likes a
  condensed sheet (no clutter); items owned = type boosters, Sitrus, Focus Sash, Lum; Meowscarada kept (starter).
- Tabs (11-06): scripts/team/tabs.py runs LAST (make_report5 → box_audit → highlight → tabs). Tabs: Team (s1: table +
  game plan bullets), Fights (s1f: next fights, lead by fight, field use, strength), Rules (s1r: rules panel + matrices,
  net +1 switch-ins), To do (s3 + s1b relearner), Tier list (s2), Boxes (s4). Remembers the last tab; #hash links work.
  Long paragraphs replaced with bullets.
- Clean-up (11-06): matrices behind 'Show matrices'; C/D tiers collapsed; header = export, fights left, cap; relearner section hidden when nothing pending.
- Guide mode (11-06): page = "Chapter 8 Guide", 5 tabs: Team (table, rules ✓ + matrices toggle, "How to play it"
  5 bullets), Fights (next 3 fight cards: lead + threats → answer; lead by fight), To do, Tier list (no descriptions;
  C/D collapsed), Boxes. Explanations live in chat, not on the page. "To change" column only appears when something
  is pending. Relearner section only lists non-party mons and is removed when empty.
- 6 Nov 10:52 export: Mystic Water on Clawitzer + Glare on Musharna done; only open to-do = level the six to 55. No box moves.
- 6 Nov: Vincent keeps an unsorted new-catch box at the START of Active (after the A–Z Overflow run). active_start()
  now returns the first reset after the Overflow Z… names. Those 15 (#366–380 in the 10:52 export) all score below the
  Active bar on r20 (best: Gastrodon West Aevian 0.527 with capsule, Swinub→Mamoswine 0.484) → cuts.json "move"
  (Gastrodon@55 = the West Aevian one; the regular Gastrodon stays). Box-cleanup to-dos are folded into one line.
- STAGING box (6 Nov): Vincent's box between Overflow (A–Z) and Active (A–Z) is a staging area for new catches.
  current_box.staging_range()/box_of(): Overflow ends at the first reset after a W–Z name; Active = first later reset
  that starts with an A/B name and runs (mostly) A–Z to the end (≤ max(8, len/4) out-of-order names, since party swaps
  get dropped in loosely). Staging mons get a verdict: → Active if A tier (≥ 0.53) and species not already in
  Party/Active, else → Overflow (red rows + one To do line). Staging is excluded from the tier list. 10:52 export:
  #366–380, all 15 → Overflow (best: Gastrodon West Aevian 0.527, Swinub→Mamoswine 0.484).
- Golden Chalice (HAUNTEDCHALICE) = key item that starts Narcissa's Hauntings (Ch8 → expires Ch16); quest rewards:
  Gengarite G, Shiinotic Crest, Fairy Memory, a stamp, Dazzling Gleam TM. No battle use.
- 6 Nov 11:09 export: staging emptied (all 15 → Overflow). Only open to-do: level the six to 55.
- Colours: highlight.py reads workspace/team/team_roles.json (written by make_report5 from TEAM); a role colour only
  applies to the exact form on the team (plain Glalie/Musharna never get it), and inside box lists role colours are off,
  so in the Boxes tab only red (= move it) carries meaning. "Since last export" has Staging → Active/Overflow columns.

## 6 Nov 22:44 export (434 mons)
- Party levels 51–54; Musharna-Aevian lost its Sitrus Berry (to-do). Staging #381–385: Grimer-Alola, Golbat, Garbodor,
  Salandit (male: can't become Salazzle), Zoroark-Hisui holding the Zoroark Crest. All below the Active bar → Overflow.
- Engine fix: regional/Aevian forms with blank Evolutions inherit the base form's route when the target has that form
  (Grimer-Alola → Muk-Alola, Zorua-Hisui → Zoroark-Hisui, Shellos Aevian → Gastrodon Aevian); form matching prefers an
  exact FormName (West Aevian ≠ West Sea). Runs r23_* (roster9), finals f23_* (95/103 one-shots, 50 first).
- Zoroark Crest (wiki): copies the ability + STAB types of the mon Zoroark is disguised as (last party slot). Not in the
  damage engine. Hisuian Zoroark legal set: Nasty Plot / Shadow Ball / Bitter Malice / Extrasensory; no pulse or strong
  coverage moves, so the crest adds little now. It's a Chapter 8 pickup → review at end of chapter (Hyper Voice tutor at
  9 badges may change it).
- 6 Nov 23:04 export: Groudon lineup in party (Glalie-A, Musharna-A, Exeggutor, Glaceon, Camerupt, Golisopod-A), all
  Lv 55, all holding Focus Sash; Zoroark-Hisui (crest, Nasty Plot set) moved to Active as a specialist.
  Camerupt is Modest with 252 HP/252 Atk → needs 252 SpA (Eruption/Earth Power are special).
- FIGHT mode: env FIGHT=groudon makes make_report5 show a "Now: <fight>" hard-counter panel (lineup checked against the
  export + 5-step plan) on Team and Fights; main-six differences become "After <fight>: …" notes (no red rows, no
  priority to-dos) plus one "swap back" to-do. COUNTERS dict in make_report5. Unset FIGHT after the fight.
- DONE now also has texen, guard1, guard2, tommen (he's at Groudon). f24_*: 16 fights left.
- 7 Nov: Groudon beaten → DONE += groudon, f25_* (15 fights left; next crawli, danni, troye, zena, neved, kyogre…).
  FIGHT mode off; report built from the 23:04 export so the to-do = swap back (3 in, 3 out, items back to main-six).
  "Lead by fight" is now generated from plans (was hard-coded and kept beaten fights).
- One-team check (7 Nov): 705 sixes pass rules a/b/c; best-for-Groudon passing six was 98.3% overall but drops both
  aces and loses Giratina. Main six B stays. Next known-hard: Leviathan Kyogre (Lv 60, Drizzle, Calm Mind, Muddy Water
  OHKOs 5/6; best hit Glalie Wood Hammer 36%) — no box mon does better; needs a strategy/new catch before it.
- 7 Nov: Crawli beaten → DONE += crawli, f26_*. Fights tab rebuilt: SX.hard_fights() = table of every remaining HARD
  fight (boss, or 6+ opposing mons; story order) with format / boss / field / mons / lead / "your six" status, then one
  card per hard fight (field notes, lead, field-boosted moves on the six, threats → answers). Lead-by-fight list dropped.
  Build: scratchpad build.sh equivalent = make_report5 (f26) → box_audit → highlight → tabs.
- Hard-fight check (10 fights): main six is #2 of 1016 rule-passing sixes (99.9% of #1 = noise). Every legal move swap
  on the six tested: best +0.6% (Annihilape Fire Punch) → no changes. Kyogre unsolved by any six (best 0.26 vs 0.24).
- CHAPTER RULES (7 Nov, Vincent's new rule set): scripts/team/chapter_rules.py (+ chapter_rules_variants.py).
  Only the 10 HARD fights left count. Threat types = opponents' damaging move types after field type changes (Volcanic
  Top: Rock gains Fire) and -ate abilities, weighted by fight (singles x2, field/weather multipliers). Vincent chose
  "weighted": types in 2+ hard fights or on a boss = MAJOR (hard rule), others only in weighted exposure.
  (b) no MAJOR type SE on 3+, (c) every MAJOR type resisted, (d) every opposing mon hit SE by >=1 member (real typing,
  immunity abilities). Result: 17 of 18 types are MAJOR (only Dragon, Rock/Fire minor) → (b)/(c) barely change; current
  six passes them. Strict (d): only 1 six passes (Glalie-A, Azumarill, Camerupt, Gholdengo, Wyrdeer, Vikavolt), 94.8% of
  the current six's hard-fight score. Current misses SE on Gyarados (Geara, Volcanic Top), Weezing (Levitate), Victreebel,
  Scizor, Escavalier; it one-shots Weezing/Victreebel/Scizor anyway → only Gyarados (73%) and Escavalier (83%) lack an
  answer. Asked Vincent how strict (d) should be.
- 7 Nov: Vincent agreed: (d) = every opposing mon in the hard fights is hit SE OR one-shot by someone; at most 2 misses.
  Result: current six is #1 of 1059 passing sixes (misses: Gyarados in Geara 73% Glalie, Escavalier in Holly 83%
  Golisopod). With ≤1 miss the best is Chandelure for Annihilape (98.4%). Team unchanged.
  Rules panel now reads team/chapter_status.json (written by `TEAM_NAMES='[...]' chapter_rules.py . 30 --status`, run with
  the same DONE) → "Chapter rules" checks. Re-run --status whenever DONE or the six changes.
- 7 Nov 08:33 export (441): swapped back to main six (Golisopod has Soft Sand; Musharna + Glalie have NO item → Sitrus
  to-do; Clawitzer Lv 54). Staging #385–391 scored (team/new_mons_1107b.json, roster10, r24_*, f27_*, ACTIVE_START=392):
  Veluza-Aevian 0.487 C, Gastrodon (West Aevian, Storm Drain) 0.472, Golisopod (regular) 0.458, Mantyke→Mantine 0.415,
  Drifblim (purified: Hurricane/Mystical Fire) 0.385 D, Overqwil 0.348, Purugly (purified: Thrash/SD/EQ/Sucker Punch) 0.330.
  All → Overflow. None helps Kyogre (best in whole box still Glalie 0.18; Overflow Raichu/Pawmot 0.20–0.22, all OHKO'd).
  Build script: scratchpad build.sh (make_report5 f27 → box_audit vs 2304 export, oldstart 385 → highlight → tabs).
- 7 Nov 08:43 export (447): Neved skipped → DONE += neved (9 hard fights left). roster11, r25_* (+ r25n), f28_*,
  ACTIVE_START=397. Staging #394–396: Machamp 0.496 C, Chimecho 0.329 D, Swalot 0.310 D → Overflow. Blissey (new, put
  straight into Active #397, Healer support set) 0.248 D → cuts.json move. Pyukumuku ×2 + Gastrodon went to Overflow.
  chapter_rules.py now reads CR_RUN (default r25). Current six still #1 of 1592 passing sixes; same 2 misses.
  Danni & Layla = Team Xen Danni & Layla, normal double battle (7 mons combined), Beach Field; one-shot 7/7.
- HARD redefined (7 Nov, Vincent: "only HARD fights"): boss, or a trainer bringing a full 6 (2-trainer doubles: each
  side needs 6) → sheet_extras.is_hard(), shared by chapter_rules. Left: Kyogre, Geara & Zetta, Giratina, Manaphy,
  ??? (Factory), Amber. Dropped: Danni & Layla (3+4), Eli & Sharon (5+5), Holly & Rorim (3+3).
  Chapter rules on these 6 (30 mons): 12 major types; current six passes with 1 miss (Gyarados, Geara). Rank #3 of 9611,
  0.7% behind #1 (Slowking-Galar for Gholdengo, 2 misses) = noise → no change.
- HARD redefined again (7 Nov, Vincent: boss or an actual hard fight, not grunt fodder): hand-checked trainer classes
  from walk_ch8 → sheet_extras.HARD_WHY / NOT_HARD (unknown new fights: bosses only). Hard: Kyogre (OPTIONAL — walkthrough
  path "Saving Amber (Optional)"), Eli & Sharon, Geara & Zetta, Giratina, Holly & Rorim, Manaphy, ??? Factory, Amber.
  Not hard: Danni & Layla, Troye & Helen (Team Xen grunts), Zena (Xen Analyst, 4), Jenner (4 at Lv 50–51), Marcie & Chikie (4).
  Fights table has a "Why hard" column. Chapter rules on these 8 (46 mons): current six #1 of 1631; misses Gyarados, Escavalier.
- KYOGRE counter (7 Nov): Kyogre hp_mult 3.4, Lv 60, Spe 144, Muddy Water/Ice Beam/Ancient Power/Calm Mind, rain +
  Water Surface. off% already includes hp_mult, so team damage just has to add to 100%. Sim (scratchpad kyo2.py): each
  mon's total damage before fainting with Sash/Sitrus, speed order, no recoil on Sash. Lineup (FIGHT=kyogre, COUNTERS):
  Meowscarada 52% (2 Flower Tricks), Electivire (Overflow #98, already Jolly 252/252, Lv 45) 60%, Annihilape 36%,
  Glalie 36%, Vikavolt 35%, Exeggutor 22% → ~240% total. All Focus Sash. Physical first (Calm Mind = SpD).
  Counter rows for boxed mons now show box location + level/item/move to-dos. Swap-back line lists main-six members
  missing from the counter lineup. build_k.sh = build.sh with FIGHT=kyogre.

## STANDING RULE (7 Nov): DEBUG MODE — build effort never counts
- Vincent plays with debug mode: any owned Pokémon can be levelled, given any nature/EVs/ability (capsule) and any
  legal move instantly. NEVER filter or rank by build effort, level, or "already built". Pick purely on battle merit
  (speed, field, moves, typing, how hard the foe hits). Still: owned Pokémon only, legal moves (learnset ≤ cap,
  relearner, egg, Ch1–7 TMs/tutors), no Megas/Life Orb, items he owns.
- KYOGRE counter v2 (debug mode, 7 Nov): scripts/team/kyogre_counter.py scans EVERY owned mon × evo branch × ability ×
  spread (bulky/fast, phys/spec) × item; sums damage dealt before fainting (speed order, Sash/Sitrus, recoil as share
  of damage dealt to Kyogre's 3.4x HP — this kills Wood Hammer users; special moves x0.85 for Calm Mind; Swift Swim x2).
  Output team/kyogre_counter.json. Six (all outspeed Kyogre in rain): Ludicolo (Swift Swim, Sitrus) 58%, Heliolisk
  (Helioptile #143 + Sun Stone, Dry Skin, Sitrus; use Thunder: 100% in rain, engine undervalues it) 59%, Electivire
  (#98, Sash) 60%, Boltund (Yamper #388, Sash) 60%, Togedemaru (#347, Sturdy + Magnet) ~66%, Meowscarada (Sash) 55%
  → ~350%. v1 (Glalie/Annihilape/Vikavolt/Exeggutor) was ~200% after the recoil fix. CF_PREEVO maps counters to the
  pre-evolution he owns; counter to-dos are one line per mon.
- 8 Nov: Vincent CRUSHED Kyogre with counter v2 (Ludicolo/Heliolisk/Electivire/Boltund/Togedemaru/Meowscarada) →
  validates the debug-mode counter method (kyogre_counter.py: every owned mon × ability × spread × item, damage dealt
  before fainting, recoil vs boss HP). Use the same method for the next boss counters (Manaphy, Giratina).
  DONE += kyogre, f29_*, FIGHT mode off. 7 hard fights left; main six back.
- 8 Nov 08:32 export (453): main six back in party, all Lv 55 + right items (Clawitzer now 55). Vincent's boxes:
  Overflow A–Z to #392, then ONE unsorted box #393–403 (new catches + the Kyogre crew), Active A–Z from #404 (Ampharos-A).
  Auto-detection picked 395 → current_box now honours env overrides keyed by export size: ACTIVE_AT=453:404,
  STAGING_AT=453:393-403 (only applied to the export with that many mons). roster12, r26_*, f30_*, chapter_rules
  CR_RUN default r26. New: Abomasnow #397 0.538 A → Active; Boldore (Gigalith needs trade) 0.527, Palossand-A ×2
  0.515/0.512, Nidorino→Nidoking 0.488, Cryogonal 0.296 → Overflow. SPECIALISTS dict in make_report5: boss-counter mons
  (Kyogre crew, Groudon crew, Meowscarada) always → Active. Six: #3 of 2744 under chapter rules, 0.3% off #1 → no change.
- 8 Nov fixes: Team table ALWAYS shows a "Status" column (Done ✓ per member); hiding it when nothing was pending made
  the ✓ disappear. SPECIALISTS now only covers fights NOT in DONE (_SPEC_ALL fight keys); Kyogre/Groudon crews get the
  normal Active-bar verdict → Ludicolo + Abomasnow Active, rest of the Kyogre crew Overflow. Meowscarada always (starter).
  Note: with 12 fights left, 20 Active mons score < 0.53 (scale shifted as fights dropped) — offered an Active clean-up /
  rescaled bar, not done yet.
- 8 Nov: Move Relearner suggestions now enforce Protect (replace the last non-setup move with Protect) — Meowscarada's
  card wanted Play Rough over Protect. New To do box "Build fixes" (section s1c, tabs.py To do = s3+s1b+s1c): Active
  mons with no EVs in their attacking stat, a nature that doesn't boost it (phys ok: Adamant/Jolly/Brave; spec ok:
  Modest/Timid/Quiet), a better ability (capsule), or no Protect (unless their relearner card already adds it).
  Party checks stay in the Team table/Team to-dos.
- 8 Nov 08:45 export (455): staging emptied, Active A–Z from #404. New: Druddigon (#93 Overflow) A 0.692 → Move to
  Active (team/promote_1108.json = Exeggutor + Druddigon; ACTIONS text now carries the build). Heracross C 0.492.
  Druddigon allowed in the chapter-rules search (ALSO_OVF env) but no passing six with it beats the current one.
  roster13, r27_*, f31_*, CR_RUN default r27. Keep ACTIVE_AT/STAGING_AT=453:… set when the 0832 export is the "old" one.
- LAYOUT CHANGE (Vincent): To do tab = PROFILE FIXES ONLY, one card per Pokémon (Team changes, Kyogre-style counter
  issues, relearner moves, build fixes, promo gaps all merged per mon via PROFILE dict; s1b/s1c sections removed).
  Box moves never appear in To do: Boxes tab only, GREEN = move into Active/party (ACTIONS text starting Move to Active /
  Move into the party / Promote), RED = move out. Build-fix category (phys/spec) comes from the moves the mon actually
  knows (tie → engine attacks), so a physical Ludicolo isn't told to go special.
- 8 Nov fixes: "Teach Protect" always names the move it replaces (lowest value: not an engine-recommended attack,
  status moves not in KEEP go first, then weakest attack). Protect-likes (Detect, King's Shield…) count as Protect.
  NO_PROTECT = {'Lapras-Aevian'} ONLY (agreed No Guard Sing / Dragon Dance / Rock Slide / Zen Headbutt set). Old
  relearner tips that drop Protect (Lunatone Ancient Power etc.) are overridden. Mons moving Overflow/Staging → Active
  (green) get a To do card ("Overflow → Active #n") with their full build gaps, teaches paired with what they replace.
- 8 Nov 08:55 export (459): staging #403–406 (Beartic 0.458, Piloswine→Mamoswine 0.520, Sandslash-Alola 0.239,
  Vulpix→Ninetales 0.415) → all Overflow. ACTIVE_AT=459:407 STAGING_AT=459:403-406. roster14, r28_*, f32_*, CR_RUN r28.
  Druddigon now in Active, fully built. Abomasnow/Cetitan/Reuniclus fixed by Vincent.
- "Protect replaces X" picker (make_report5 _val): utility attacks (Fake Out, U-turn, Icy Wind…) = 2; attacks using the
  wrong attacking stat for the build = 0.5 (Knock Off on special Tangrowth); weaker same-type duplicate = 1.0 (Psyshock
  next to Psychic); engine-recommended attacks = 3; KEEP status (setup, sleep, Yawn, Leech Seed, Trick Room…) = 2;
  recovery on Regenerator mons = 1.5 (Slowking-Galar drops Slack Off). Vincent's calls: Gastrodon keeps Yawn (drop
  Muddy Water), Meowstic keeps Fake Out (drop Psyshock), Slowking-G gets Protect (drop Slack Off), Tangrowth keeps Leech Seed (drop Knock Off).
- 8 Nov 09:01 export (470): staging #403–417 (4 old + 11 new), Active from #418. Env overrides now take lists:
  ACTIVE_AT=459:407,470:418 STAGING_AT=459:403-406,470:403-417. roster15, r29_*, f33_*, CR_RUN r29.
  New → Active: Armarouge 0.596, Drampa 0.571, Turtonator 0.566 (staging→Active mons get a To do build card via
  plan_moves(): recommended attacks + Protect, free slot keeps the best existing move by move_value — keeps Calm Mind /
  Shell Smash). Rest → Overflow (Ceruledge 0.513, Bellibolt/Tadbulb 0.463, Starmie 0.429, Centiskorch 0.407, Heatmor,
  Absol, Barraskewda). Team search widened to 36-mon pool (seko36.py): current six #6, 0.3% off #1 → no change.
- GASTRODON (doubles, Vincent asked straight): Smogon Doubles OU usage → Earth Power / Muddy Water / Yawn / Protect,
  Modest 252 HP/252 SpA, Storm Drain, Sitrus. Ice Beam (67% usage) not learnable yet. Recover only 8% → it goes.
  Stored in upgrades_relearn.json (overrides earlier "drop Muddy Water" advice, which was wrong for doubles).
- Ceruledge (#414, 09:01 export): engine score 0.513 ignores Swords Dance. Checked: plain 22/69 one-shots, +2 SD 50/69
  (Golisopod 44 → 63), one-shot by 12 boss mons (frail). → Active as a Swords Dance sweeper (SPECIALISTS, permanent),
  not the six. Build: Flash Fire, Adamant 252 Atk/252 Spe, Bitter Blade / Shadow Claw / Swords Dance / Protect,
  Focus Sash suggested (to get the SD up). Poltergeist not learnable.
- 8 Nov: Vincent: EV/nature advice must be ONE answer, never "X or Y". ev_pick(): attacking stat + Spe if base Speed
  ≥ 85 (same threshold as engine.spread_for) else HP. nat_pick(): Speed spread → Jolly/Timid, HP spread → Adamant/Modest.
  (Ceruledge therefore Jolly 252 Atk / 252 Spe.)
- 8 Nov 09:13 export (470, last for a while): all sorted, no staging, Active from #414, no new mons. Everything built:
  To do empty, no box moves, party 6/6 Done ✓. Box overrides now keyed '<size>@<n>=<Species>' (current_box._override_hit)
  because 0901 and 0913 were both 470: ACTIVE_AT=470@403=Beartic:418 STAGING_AT=470@403=Beartic:403-417.
  roster16, r30_*, f34_*, CR_RUN r30. Team (36 pool): current #12, 0.8% behind #1 (Golisopod, Glalie, Musharna,
  Armarouge, Gholdengo, Ludicolo). Within model noise → no change, but Armarouge + Ludicolo keep showing up; revisit
  if the gap grows. Next: Eli & Sharon, Geara & Zetta, Giratina (boss), Holly & Rorim, Manaphy (boss), ??? Factory, Amber.

- 8 Nov: AUTOMATION. CLAUDE.md = standing rules (auto-loaded). scripts/team/update.py = one command per export
  (copy → box layout → roster → 4 engine runs → new catches → finalize ×3 → chapter rules → team_check.py (36 pool)
  → make_report5 / box_audit / highlight / tabs → summary), state in workspace/team/state.json, /export slash
  command in .claude/commands/export.md. Verified: replaying the 09:13 export gives a byte-identical page text
  (75 s). current_box overrides keyed "<size>@<n>=<Species>".

- 8 Nov: GAME DATA. Vincent uploaded Scripts.zip (game code + Definitions). Classic = trainertext/bosstext (the _story
  files are Story mode). scripts/gamedata/{to_json.rb, gamedata.py, fields.py, compare.py}; data in workspace/gamedata
  (gitignored, public repo). Engine now: exact Classic teams for the 7 hard fights (bosses.load_battles_walk source=game),
  exact fields (bosses.FIELD overridden from fieldtext incl. add/mtype2 second types, Concert roll 0.85), bosses split
  into HP-bar phases (hp_mult = bars; stages; field_override), calc_stats iv param. Corrections: Giratina shields (none →
  2 = 3 bars, last bar Dragon/Poison +1 Atk/SpA), Manaphy 3 bars (+3 SpA, Water Surface last bar), Kyogre 5 bars,
  Oricorio Pom-Pom, Rotom-Mow, 6 missing Hidden Powers, Volcanic Top / Wasteland / Beach / Factory / Water Surface
  multipliers. Code-verified: EV default min(85,lvl*1.5), NPC IV default 10, shield = full heal, 2nd-type multiply.
- C&A checks tab (s5, scripts/team/checks.py; tabs.py tab 'checks'); update.py runs compare.py + checks.py before tabs.
- Team on exact data: current six #25 of 6809, best six +2.24% (Annihilape, Rhyperior, Armarouge, Vikavolt,
  Musharna-A, Ludicolo [special Ludicolo]); 2-swap option (Armarouge + Ludicolo for Annihilape + Clawitzer) +1.0%.
  Verified robust: B ahead with/without fields and singles x1/x2/x3. Asked Vincent before changing.
- 8 Nov: NEW SIX (Vincent: "best team for the remaining hard fights") = #1 of 6809 on exact game data:
  Lead Rhyperior (Stone Edge/Headlong Rush/Fire Fang/Protect, Hard Stone) + Musharna-A; Mid Armarouge (Flamethrower/
  Psyshock/Calm Mind/Protect, Sitrus) + Annihilape; Closer Vikavolt (TB/Bug Buzz/Sticky Web/Protect, Magnet) + Ludicolo
  (special: Fake Out/Energy Ball/Hydro Pump/Protect, Modest 252 HP/SpA, Mystic Water, Swift Swim). Move tests on this six:
  Hydro Pump = Surf (and doesn't hit the partner in 4 doubles fights); Mud Barrage ≈ 0 on Armarouge/Vikavolt (keep
  Calm Mind / Sticky Web); Fire Fang over Slack Off +0.3%. Out: Golisopod-A, Glalie-A, Gholdengo, Clawitzer → Active.
  Only coverage miss: Clefable (Geara & Zetta, Rhyperior 86%). make_report5: TEAM drives ORDER/roles/PLAY bullets;
  team card merges its box fixes (TEAM_SRC) and ignores generic Ability/Nature/EV lines; teach lines pair replacements;
  team_check/chapter_rules take members from Party else Active; checks.py party check accepts green moves-in.
- 8 Nov: SUPPORT CHECK (scripts/team/support_check.py; ALSO_OVF=<top Overflow names>, NO_PETALDANCE=1): re-ranks the top
  300 rule-passing sixes (pool Party+Active+top-12 Overflow, 20,785 pass) with setup moves (CM/SD/DD/NP/Bulk Up ×1.5–2 if
  it survives a hit, −15% for the turn), Glare/Thunder Wave/Stun Spore (foe Speed ÷2), Sticky Web (÷1.5 grounded), Fake
  Out (+3% doubles). Lock-in moves (Petal Dance/Outrage/Thrash) re-scored out — they made Venusaur look +1.3–1.5%.
  Result: new six #4 of 300, top is +0.7% (Golisopod/Glalie/Azumarill/Armarouge/Scrafty/Ampharos) = tie; new six has
  the highest raw score of the top group. Kept. Not modelled: AI move choice, partners, Rage Fist/Defiant growth.
- 8 Nov: RULE (e) SYNERGY / ONE IDENTITY (Vincent): no dead conditional abilities/moves (enabler must be on the team),
  no anti-synergy, one stated game plan. Box scan: no Drizzle/Drought/Sand Stream owned (only move weather), Snow
  Warning (Abomasnow, Vanilluxe, Ninetales-A), Trick Room only Slowking-G / Porygon-Z / Oranguru, lots of speed control.
  Current identity: slow hard hitters + speed control (Glare, Sticky Web) + Fake Out tempo; Annihilape fast cleaner.
  Dead piece fixed: Ludicolo Swift Swim (no rain) → Own Tempo. checks.py: 3 synergy checks (state.json "abilities").
- 8 Nov: roles now = game plan, not matchup: Lead Vikavolt (Sticky Web) + Ludicolo (Fake Out); Mid Rhyperior, Armarouge,
  Musharna (Glare); Closer Annihilape. Fights tab column renamed "Best opener (matchup)" (per-fight engine pick).
- 8 Nov DEEP CHECK (scripts/team/deep_check.py; log workspace/team/deep_check_1108.log): whole box (all Overflow allowed,
  FORCE_POOL identity specialists incl. Trick Room setters), 123,139 sixes pass rules; support-aware (setup, Glare/Web/
  T-Wave, Fake Out, Trick Room mode), lock-in moves out, role/identity filter. Current six #4, top +0.70%
  (Golisopod-A, Glalie-A, Azumarill, Armarouge, Scrafty, Ampharos) = tie; current has the highest raw score of the top
  group (1.1315 vs 1.1053). No Trick Room team in the top 2000. Kept.
- Visual pass (desktop 1280 + phone 390, all tabs): role cell rowspan = role size (3 Mids broke the table); Team, Fights
  and C&A tables stack into labelled cards under 680px; tab bar wraps; header shows "Hard fights left 7"; fight cards
  say "Opener".
- 8 Nov: SINGLES + ONE STRUCTURE (Vincent: most battles are singles; same leads/positions every fight). lead_check.py:
  every member vs the exact opposing leads (game order; doubles = each trainer's first mon). Singles-only score: current
  six best (1.102 vs deep#1 1.052, deep#2 1.091, old 1.063) — the overall ties came from doubles. Vikavolt is NOT a safe
  lead (one-shot by Honchkrow @Eli, Camerupt @Amber). Musharna survives every opposing lead in all 7 fights → Lead;
  Rhyperior survives all 4 doubles leads → 2nd lead (one-shot by Manaphy, singles, so it's in the back there).
  Party order = plan: Musharna, Rhyperior, Vikavolt, Armarouge, Ludicolo, Annihilape.
- 9 Nov: CRESTS. Game map PBStuff.POKEMONTOCREST → workspace/gamedata/crest_map.json (66 species). Effects from game code
  (Rejuv/Battle/Battler.rb crestStats; Battle_Move.rb crest damage mults, irregularTypeMods, finalmult, crest STAB) in
  scripts/team/crests.py; engine applies them when CRESTS=1 (or a species list). Whiscash stays item-modelled. Not
  modelled: Castform, Cherrim, Luvdisc, Zoroark, Furret, Swalot, Zangoose, Thievul, Vespiquen, Plusle/Minun, Sunflora,
  Ledian, Delcatty, Probopass. crest_tier.py + crest_tab.py → new "Crests" tab (S–D vs the six's members); update.py runs
  a CRESTS=1 engine run (rc<run>) every export. 56 owned crest-eligible mons; held crests seen: Ariados, Furret x2,
  Whiscash, Zoroark x2 (bag crests are NOT in exports → state.json "crests_owned" list, ask Vincent).
  Crested S tier: Druddigon 0.69, Crabominable 0.68, Wyrdeer 0.60, Sawsbuck, Ampharos-A, Cinccino, Dusknoir.
  Deep check with all crests (CR_RUN=rc1): best +1.35% (Golisopod/Ampharos-A/Chandelure/Musharna/Whiscash/Ludicolo) is
  WORSE in singles (1.080 vs 1.102); +1.2% Crabominable/Druddigon/Wyrdeer/Rhyperior/Ludicolo/Gholdengo ties singles
  (1.106), doubles +3%, 0 misses, Gholdengo survives all 7 leads. Needs 3 crests → waiting on Vincent's crest list.
- 9 Nov: crest availability (BIGJRA walkthrough Ch1-8 in workspace/walkthrough; rejuvenation.wiki.gg is blocked by the
  session network): Ch5 Ariados (Griselda T2) + Cairo's house Route 4 (Noctowl, Plusle, Minun, Simisage/sear/pour,
  Thievul); Ch7 Furret, Whiscash; Ch8 Fearow (Griselda T7), Zoroark, Silvally (Geara & Zetta reward), Phione (Tale of
  Two Hearts). Enemy-only: Crabominable (Neved, skipped), Relicanth, Swalot. Druddigon/Stantler/Sawsbuck/Ampharos-A/
  Cinccino/Dusknoir/Reuniclus/Meganium/Luxray/Boltund not in Ch1-8 → later. Vincent has none of Crab/Drudd/Stantler.
  → No team-level crest is available now; current six stays. Crests tab has an Availability column (crest_tab.py AVAIL).
- 9 Nov: general Tier list tab dropped. "Crest tiers" = only crests Vincent holds (Whiscash A, Zoroark ×2 / Furret / Ariados D;
  Zoroark/Furret effects situational, not scored). New "Aevian tiers" tab (scripts/team/aevian_tab.py, s7): every owned
  Aevian form, tier by hard-fight score + OP stars / signature tool + learn level / meta analog (kit facts from montext).
  Fillet Away (Veluza-A) now counted as setup (+2/+2/+2 at half HP). Deep check with every Aevian forced in
  (team/deep_check_aevian_1109.log): best Aevian six +0.58% with 2 misses vs 1 = tie; Veluza six −0.08%. Six kept.
- 9 Nov export (8 Nov 22:32): ideal six now in the party, 5/6 Done ✓; only fix left: Ludicolo Focus Sash → Mystic Water.
  No box moves. Team still #1 of 6040. checks.py: a party member with a To do card now counts (was a false FAIL).
- 9 Nov export (8 Nov 23:03): new Growlithe-Hisui A 0.603 (→ Arcanine-H, Active), Tepig A 0.646 (→ Emboar, Active),
  Turtonator B (Overflow). Ludicolo fixed; Musharna lost its Sitrus (card). Team search: current #5, best +0.69%
  (Glalie-A, Armarouge, Arcanine-H, Musharna-A, Whiscash, Ludicolo) = within 1%, one-six rule → kept.
- 10 Nov: Vincent LOST Geara & Zetta with the per-fight best six (Rhyperior, Clawitzer, Dragalge, Whiscash, Glalie-A,
  Gholdengo). Model gaps: Volcanic Top eruptions not modelled (EQ/Earth Power/Eruption → end of turn 1/8 HP × Fire
  effectiveness to every non-Fire mon; immune: Fire types, Solid Rock, Sturdy, Battle/Shell Armor, Flash Fire, Magic
  Guard...; Gholdengo takes 25% per eruption), tag battle double-targeting. Field-aware rescore (deff×1.5 + eruption chip):
  best six Rhyperior, Veluza-A, Dragalge, Glalie-A, Whiscash, Swampert. CLAUDE.md: fields are now a core factor.
- 10 Nov: Geara & Zetta FIGHT MODE on the page (state fight=geara; make_report5 COUNTERS['geara']): field-built six
  Rhyperior, Veluza-A, Whiscash, Swampert, Glalie-A, Dragalge with field plan (boosts, eruptions, Shell Trap turn 1).
  Swampert keeps Rock Slide + Amnesia (setup rule): Earthquake replaces Take Down, Protect replaces Muddy Water.
  Fight mode now writes Boxes moves too (green into party, red out "until after <fight>").
- 10 Nov: Geara lineup revised (Vincent: "why Water if the field shuts it down?"). Facts: Water moves only ×0.9 (Surf/
  Muddy Water/Hydro Pump/Water Spout ×0.5); Water typing resists the boosted Fire and Rock+Fire. All-field-attacker six
  = −6.6% (Fire types die to their Ground/Water). Final: Rhyperior, Veluza-A (Jolly per EV rule), Arcanine-H (for
  Dragalge: −0.2% tie, + Intimidate on both foes, both STABs field-boosted), Glalie-A, Whiscash, Swampert.
  make_report5 fight mode: pre-evo lineup members keep their real moves (replacements), one card per export entry,
  fight-mode box moves win over staging verdicts.
- 10 Nov export (12:16): party = Geara lineup, all 6 ✓ in fight panel. New: purified Tatsugiri (Droopy) B 0.577 →
  Active. Dondozo: wild only, Evergreen Trench Lv 78–84 (2%) / Xen Garden water Lv 80–95 (5%) = far post-Ch8, so
  Commander is dead for now. plan_moves now never cuts setup/KEEP_STATUS moves (Tatsugiri card had Protect replacing
  Nasty Plot); "Evolve into X" no longer shown for form names (Tatsugiri Droopy Form).
- 12 Nov: Geara lost twice more. Missed by the model: Grimmsnarl Prankster Reflect + Light Screen (Light Clay, 8 turns)
  and Zetta's Silvally is CRESTED (SILVCREST in trainer items → Battler.rb: +20% Atk/SpA, Ground Memory → Sheer Force).
  Melia partner = ENIGMA 5 (Lv 53-55 Noivern, Zoroark, Snorlax, Togekiss, Azumarill, Hydreigon; best match, not
  confirmed). Fight score now: screens ×0.67 unless a screen breaker (×0.9), Silvally ×1.4, Typhlosion Flash Fire ×1.3,
  eruptions, double-targeting. Breaker = +28% (0.846 vs 0.662). New lineup: Rhyperior, Unfezant-A ("Unfezant-M" in
  export; Brick Break), Arcanine-H, Veluza-A, Turtonator, Whiscash (Grapploct six 0.8462 vs this 0.8428 = tie, field fit).
- 13 Nov: Geara lead → Unfezant-A (Vincent asked re Defiant). Krookodile's Intimidate fires once, on the lead turn, so
  Defiant only works as lead; Unfezant outspeeds both leads (164), Brick Break 117% on Krookodile, takes 84% from its EQ
  (Sash covers a double-target), and is already in when Grimmsnarl screens. Rhyperior 2nd.
- 13 Nov: Vincent confirmed Melia = Noivern lead, Zoroark, Snorlax, Togekiss, Azumarill, Hydreigon (ENIGMA 5) and
  Typhlosion's Hidden Power = GRASS (game data had no type). Turn-by-turn lead check (engine damage_pct, Intimidate,
  Telluric Seed +1 Def, Shell Smash, Minior Core +2 = 318 Spe): lead CLAWITZER (special Water Pulse 132% Minior t1 =
  no Shell Trap, 92% Krookodile t2, takes 39% max). Whiscash out (−1.7%, least loss). Order: Clawitzer, Unfezant-A,
  Rhyperior, Veluza-A, Arcanine-H, Turtonator. Rhyperior is NOT a Typhlosion answer (HP Grass 67%).
- 13 Nov export (10:27): Geara lineup in the party, 5/6 match. CLAUDE.md rule corrected (Vincent): setup moves stay only
  when clearly better than a coverage move for the job. Turtonator: Flamethrower replaces Shell Smash (Overheat cancels
  the +2 SpA, Shell Smash drops its defences while it tanks). Unfezant runs Protect (= Detect).
- 13 Nov: BEAT GERA & ZETTA (Clawitzer lead lineup). Fight mode → giratina (Taken Tyrant, Wasteland, boss 2 shields,
  crested Relicanth + Swalot). Game code: Wasteland consumes hazards (Spikes 33% grounded, SR double, TSpikes 12.5% +
  poison), EQ 0.25x, sludge 1.2x, Liquid Ooze 2x; boss delayed action lays Toxic Spikes on the player side every turn.
  Scored with that: Golisopod-A (Bone Rush + Spikes), Gholdengo, Rhyperior, Bruxish, Exeggutor, Roserade (0.931).
  make_report5: CF_PREEVO Roserade←Roselia (Shiny Stone); pre-evo cards now say "Evolve into X".
- 13 Nov export (10:55): Giratina lineup in the party, 5/6 match; Roserade needs a Sitrus Berry. New: Abra (D, Overflow).
- 13 Nov: Roserade Venoshock → Extrasensory for Giratina (Venoshock resisted by all three: Giratina 1/4, Swalot/Relicanth 1/2; engine took the Wasteland 130 BP at face value). Engine gap to fix: move choice should weight resistances of the actual targets.
- 13 Nov: Vincent flagged the Venoshock miss → full Giratina re-check (scripts/team/fights/giratina_eval.py): every owned
  mon × ability, FULL legal moveset scored vs each foe form (engine damage_pct, field), foe best hits, and the Wasteland
  hazard code (Battle.rb 7018: Spikes 1/3 per layer grounded, SR 1/4 × Rock eff to all, TSpikes 1/8 + poison not
  Steel/Poison/airborne; Magic Guard immune to all; TSpikes every turn only after shield break 1 via queueDelays).
  New six: Golisopod-A, Reuniclus (Magic Guard), Rhyperior, Lunatone-Idol, Annihilape, Roserade = 0.852 vs 0.814 old
  (Gholdengo, Bruxish, Exeggutor out: Bruxish/Exeggutor take ~100% from Giratina). Fight mode hides cards of mons leaving.
- 13 Nov: Giratina lead → Golisopod-A + Rhyperior (Vincent: why lead Magic Guard when no hazards are up yet). Reuniclus saved for the last form (Toxic Spikes every turn + SR/Spikes, +1/+1).
- 13 Nov: BEAT GIRATINA (+ Eli & Sharon). Left: Holly (Beach, doubles), Manaphy (Beach boss), Factory, Amber (Concert).
  New general six via scripts/team/fights/remaining_eval.py + remaining_team.py (full legal movesets vs every foe, field
  game code, chapter rules b/c/d): Vikavolt, Chandelure, Ludicolo, Whiscash, Crabominable, Heliolisk (1.219; old-method
  best Glalie-A/Ludicolo/Chandelure/Turtonator/Musharna-A/Whiscash = 1.210 on the new method, +2.8% on the old = tie).
  Identity: block their main attack type (Flash Fire / Dry Skin / Levitate + Ground). Dry Skin counted live (Water
  immunity) in checks/deep_check/CLAUDE.md. update.py needs ALSO_OVF=Heliolisk while it sits in Overflow.
- 13 Nov: move swaps defended with marginal damage per foe: reverted Vikavolt Mud Barrage → Sticky Web (only gained vs Arcanine) and Chandelure Shock Wave → Will-O-Wisp (only Manaphy bar 3 / Clawitzer). Kept Surf (Ludicolo, Heliolisk), Zen Headbutt, Glare. Rule added to CLAUDE.md.
- 14 Nov: Vincent getting crushed by Holly & Rorim. Cause: their team is all setup (SD x3, Quiver Dance, Bulk Up +
  Aqua Step, Calm Mind +2/+2 on Beach) + Oricorio Dancer copies every dance; Lv 55-58. The evaluator only scores the
  first unboosted hit. Fight mode holly: Arcanine-H, Crobat (Haze/Tailwind), Turtonator (Roar), Chandelure (Haze),
  Solrock-Idol, Heliolisk = 1.469 vs general six 1.209 on Holly (+21%), plus 3 anti-setup tools. Fix: fight mode
  no longer looks for a pre-evo when the evolved mon is owned. TODO: model setup turns in the evaluator.
- 14 Nov: Holly and Manaphy are back to back on the Beach with no team change (Vincent). Manaphy boss data checked:
  break 1 = SpA +3 for 2 turns (bossStatChanges index 3 = SpA, from seed descriptions) + status cure + Phione SOS;
  break 2 = Water Surface (Electric 1.5x, Ground 0x, Fire blocked, Take Heart +2/+2), Elemental Seed (+1 SpD, Aqua Ring).
  Nothing restores its Def/Spe → Screech plan (Vincent's tip). One six for both: Crobat (Haze + Screech), Veluza-A,
  Glalie-A, Abomasnow, Raichu (from Pichu #256), Turtonator (Roar). Fight mode "holly" now covers both fights.
- 14 Nov export (13 Nov 17:15): Holly/Manaphy lineup in the party, 5/6 match; Raichu has Volt Switch (special) instead of
  Volt Tackle. New: built Chandelure (#413 staging → Active), Mareep x2, Clamperl, Cutiefly (Overflow). Fight mode now
  hides generic Active-box rebuild cards; staging cards for team species follow the team build.
- 14 Nov retro (Vincent: why did it take several iterations; why nothing for Take Heart Manaphy at first?). Causes: the
  evaluator is one-hit at +0 stages (setup threats and utility answers invisible); boss/trainer data read only after a
  loss; general six first, fight checks after; overconfident "best" claims; no community tips; unverified mechanic claims.
  Fix: "Fight protocol" section in CLAUDE.md (brief → win conditions → named answers → boss stat plan → ask for tips →
  evaluator + sanity check → state blind spots → turn/phase plan). TODO: add setup turns to the evaluator.
- 14 Nov: Phione Crest owned (state crests_owned) → Crest tiers: Phione C (0.26 vs 0.21). Factory (???) built per the fight
  protocol: brief (Raichu-Alola Sash + Surge Surfer, Orthworm Earth Eater + Shed Tail, Rotom-Mow White Herb, Swampert Rindo
  + Earthquake flips field to Short-Circuit, Xurkitree Lv64 Beast Boost + Shuca, 2 Max Potions) → scripts/team/fights/
  factory_team.py (Sash cap, Earth Eater, Shuca/Rindo, no field-flip moves; requires a multi-hit breaker + non-Ground
  Orthworm answer). Six: Golisopod-A (lead), Glalie-A, Turtonator, Armarouge, Dragalge, Tsareena (from Bounsweet #42).
- 14 Nov: Factory lead → Glalie-A (Wood Hammer into Raichu's Sash, then priority Grassy Glide); Golisopod-A saved for Xurkitree. Vincent: the lead only faces their lead. Rule 8 added to the fight protocol. Walkthrough tip found: "Be very careful of a Xurkitree sweep"; fight is optional (Infinite Potential quest); 8th badge → cap 60 (LEVELCAPS).
- 14 Nov: BEAT ??? (Factory). Left: Amber (Concert Venue, gym, 8th badge → cap 60) and Holly/Manaphy if not done.
- 14 Nov: Amber brief (scripts/team/fights/amber_team.py): variable power from game code (Fever Pitch 40/130, Reversal
  200 and Magnitude 150 at Hype 4, rolls min/max); best six Jellicent, Arcanine-H, Rhyperior, Annihilape, Swampert,
  Armarouge (Hype 4 60% / Hype 1 40%). Waiting on Vincent: low-hype plan (finish above Hype 1 for +3 Amber) or high-hype.
- 14 Nov: Amber lineup (low-hype plan, Vincent: "whichever helps me win"): Swampert (lead, Yawn), Jellicent, Slowking-Galar
  (Yawn + Eerie Spell to lift hype on the last turn), Veluza-A, Arcanine-H (Flash Fire), Rhyperior (closer; Solid Rock
  raises hype on entry). Scored at Hype 1 with >= 2 hype-lowering tools required (1.427). Fight mode amber.
- 14 Nov export (09:06): Amber lineup in the party, 5/6 match; Veluza-A holds Focus Sash (Mystic Water: take Clawitzer's).
  New: Magby (C), Inkay (C), Chansey (D) → Overflow. Fight-mode Team table now shows ability · nature · EVs per member.
- 14 Nov export (11:26): 18 new mons; staging #416-429 (override saved). Gallade S 0.766 and Cranidos→Rampardos A → Active;
  12 to Overflow. Amber re-check with Gallade: lineup unchanged (1.427 vs best Gallade swap 1.421). Scolipite / Houndoomite
  noted: Megas not allowed until the Omni Ring (Ch 12). Staging cards no longer shown for mons going to Overflow.
- 14 Nov: items rule added (every build card names the best owned item; implementation TODO for staging cards). Gallade
  Sitrus (Black Belt is on Crabominable, in the general six), Rampardos Hard Stone (from Solrock-Idol), Typhlosion full
  profile in chat (Flash Fire, Timid, Eruption / Flamethrower / Mud Barrage / Protect, Focus Sash). Decidueye B 0.51 →
  Overflow (Active bar 0.53).
- 14 Nov export (11:40): Amber lineup 6/6; Gallade, Rampardos, Typhlosion built as told; Decidueye in Overflow. Vincent
  has unlimited items (no Leftovers / Life Orb): CLAUDE.md item rule = reusable type booster of the main attack, Sash /
  Sitrus only by job, no gems / Choice / Assault Vest (Protect). make_report5 best_item() adds the item line to staging
  cards. Swampert (Amber) → Mystic Water; Gallade → Black Belt; Typhlosion → Charcoal.
- 14 Nov: Holly and Manaphy beaten (state). Only Amber left in the Chapter 8 hard-fight list; Vincent heading in with the
  Amber lineup.
- 14 Nov: Vincent's new rule: one dedicated counter per opponent Pokémon (fight protocol #9). scripts/team/fights/
  counters.py (best one-to-one pairing; counter = deals >= 90% or outspeeds + OHKO, takes < 70%) and counters_tab.py
  (Fights tab "Counters" section, run by update.py). Amber: current six already 6/6 (66.32 vs best 66.40, which drops
  Slowking-Galar's hype tools) → kept.
- 14 Nov: CHAPTER 9. Amber beaten; state chapter 9, cap 60 (update.py levels to state cap; page shows Chapter/cap).
  8 Ch9 fights wired from the game files (gamedata.FIGHTS + bosses.CH9; boss typeChange per bar, trainer-effect retypes,
  fields HOLY / HAUNTED / MURKWATERSURFACE; compare.py matches per-bar boss rows). Evaluated all 8; box_counters.py gives a
  one-counter-per-foe preview per fight (Fights tab "Counters"). Garbodor 0/4 → needs a boss plan later.
  Dark Gardevoir lineup (fight mode): Muk-Alola lead (Knock Off Lum, Clear Smog CM), Glalie-A (Switcheroo Iron Ball),
  Copperajah (bar 1, Iron Head 126%), Klinklang (bar 2), Escavalier, Crobat (Infiltrator vs Reflect/Safeguard).
- 14 Nov export (12:35): Dark Gardevoir lineup in the party, builds all match except level (all Lv 55 → cap 60). Glalie-A
  keeps Miracle Seed + Rock Slide until the fight (Vincent); Iron Ball + Switcheroo go on right before Gardevoir.
- 16 Nov: Ch1–8 TMs + Ch8 evo items unlocked (no 8-badge tutor tier exists). New ONE blended tier scale (tier_all.py:
  0.6 Ch9 fight percentile + 0.4 Smogon meta/BST; Aevians by OP stars) for Crest / Aevian / new "Tier list" tabs (tier_tabs.py,
  kits.py). New Cores tab (cores.py): 2 cores each for Balance, Trick Room, Setup/HO, Grassy, Electric, Sun, Snow, with role
  builds, Ch9 coverage, shared weaknesses, answers and best 2 swaps. Vincent will pick a core of 4 + 2 swaps per fight.
- 16 Nov: Vincent picked the Balance core: Arcanine-Hisui / Golisopod-A / Gholdengo / Vaporeon (#1 core score of 89,985;
  top-3 when general-battle power is weighted 50/50). Dark Gardevoir swaps: Copperajah (bar 1, Iron Head 126%) + Muk-Alola
  (rule c: only Dark Pulse resist; Clear Smog vs Calm Mind keeps our boosts; Knock Off Lum). Escavalier was dropped for it. Old DG specialists Glalie-A, Klinklang, Escavalier, Crobat → Active. checks.py now checks the core
  (no 3+ weak) and the fight six vs its own fight's types (core-of-4 model).
  make_report5: real export ability for pre-evo cards (was the engine's evolved guess), status text when team == fight six.
- 16 Nov lead check (Vincent asked "why Arcanine + Golisopod?"): Golisopod-A survives every Ch9 lead (max 59%, 102% only vs
  Incineroar's Flare Blitz, cut by Intimidate) → slot 1. Arcanine-H takes 110% from Runerigus Body Press (Karrina, singles) →
  slot 2, doubles partner (Intimidate vs Incineroar / Electivire). Per-fight: Gholdengo leads Spector day, Vaporeon Spector night.
- 16 Nov export (12:24): all six builds match (ability, nature, EVs, item, moves); only levels 55 → 60 left. Party order in the
  export is Arcanine-H first; guide order is Golisopod-A first (singles lead). Klinklang (old DG specialist) → Overflow.
- 17 Nov: Cores "Answers" now names who covers each (e.g. "Haze: Vaporeon (Haze)"). Vincent's picked core is pinned as the
  first Balance card with his real builds (the generator had shown Roar / Shadow Sneak he doesn't run). Re-score put
  Azumarill over Vaporeon by 0.005 (noise); kept Vaporeon: +1 Ch9 foe countered and the core's only real Haze.
- 17 Nov guide upgrade (all 9 suggestions): (1) automatic lead check per fight plan (blocking); (2) Fight plans table: core +
  best 2 swaps + lead for every Ch9 fight (fight_plans.py; Garbodor 1/4 flagged: needs community tips); (3) whole-chapter-six
  warning replaced by plan checks; (4) setup counted (one setup turn, survive it) in evals/tier counters; (5) cores ranked by
  the moves their builds run; (6) cores penalised per major Ch9 type nobody resists; (7) header + dead scripts removed;
  (8) tier list "as X" glitch fixed, core / swap / plan-swap badges; (9) "Level up first" banner on the Team tab.
  With (6), Arcanine/Gholdengo/Golisopod/Azumarill now edges the picked core (0.93 vs 0.905: Azumarill resists Dark).
- 17 Nov: app redesign (theme.py, last build step, data untouched): Rotom-Dex app bar with Poké Ball, party slots with level
  bars, Next battle card, 6-tab bottom bar / desktop rail, Dex switcher (Pokémon / Aevian / Crests), checks behind the shield
  icon, legends folded into "How this works", stacked phone layouts for lineup + fight-plan tables. Fonts: Chakra Petch,
  Nunito Sans, IBM Plex Mono. Light + dark.
- 17 Nov: caption text removed (Vincent: "wouldn't be there in a regular app"): party subtitle, boss caption on the lineup card,
  "(plan…)/(box preview…)" tags, Hard-fights subtitle; lineup notes → role chips; Fight-plans legend folded. All in theme.py.
- 17 Nov: removed from the page (data kept): fight lineup card + turn plan, Team rules panel, How to play it, Fight plans
  table, Cores card score/identity/role/bullets. Counters tables kept. Plans now go in chat.
- 17 Nov: fight cards lose the boss description line and the threat notes under Field boosts (Vincent); Opener + Field boosts stay.
- 17 Nov: Team tab = party cards only (build table merged into them); Fights: Best opener column dropped; Cores: compact grid (tier chips, key piece, alt as swap option). Fixed an old .tier grid rule that clipped tier letters (Dex too).
- 17 Nov: Fights 'Your six' column dropped; Cores 'Other core' lines mark their own key (only Setup: Braviary vs Kangaskhan).
- 17 Nov: Cores swap options now inline: grey '⇄ tier name' to the right of the member they replace.
- 17 Nov: Fights rebuilt as one collapsible card per fight from fight_plans.json (Bring / Lead / Field + foe→counter bars, weak first, next fight open). Fixes the opener mismatch between old fight cards and the counter tables. Cores: more space around ⇄.
- 17 Nov: sprites from Vincent's Battlers.zip (sprites.py, embedded once per sprite; page ~0.95 MB); Boxes = Move in / Move
  out lists by box #; Dex rows open a detail sheet. Rift Garbodor fight protocol (game code verified): Corrupted Cave poisons
  grounded non-Poison/Steel mons each turn; Garbodor heals 1/8 Poison Heal (no status needed here) + 1/8 Black Sludge (doubled);
  no effectClear on its breaks, so Gastro Acid / Heal Block persist; items reset each bar. Plan: Muk-Alola lead (Gastro Acid,
  Knock Off, Clear Smog) + Clodsire (Unaware); Golisopod-A Swords Dance + Bone Rush (non-contact, Rocky Helmet-safe) wins.
  fight_plans: hand plans (plan_swaps/plan_leads), single lead in Melia fights, boss bars may share a member, rule-9 fix.
- 17 Nov: ideal builds (game trainer sets + Smogon, legal only) now drive engine, fight evals, Dex; win conditions per foe
  with answers (incl. "teach X" on swaps) weigh into swap picks: Spector day = Zoroark-H (teach Taunt vs Perish Song) +
  Oranguru (teach Safeguard vs sleep), matching the community tip. Auto next-fight switch + plan_builds (tested with a dry
  --beat darkgardevoir, then restored). Cap → 65 after Erick. To do and Checks restyled (cards, problems first).
- 18 Nov: phone fix: party cards 1 per row under 640px; name/types/level keep clear of the sprite (no overlap).
- 18 Nov: core re-check (ideal builds + answers + gaps): yours #12 of 300 (0.907); top = Gholdengo/Golisopod-A/Clefable/
  Vaporeon 0.936 (+3%, Clefable for Arcanine-H). Vincent decides. Boss simulator added (boss_sim.py): Dark Gardevoir WIN solo
  and with Melia; Rift Garbodor WIN with Melia only (no pair of 60 wins solo; hand plan Muk-A + Clodsire is best). Crests:
  Zoroark-H crest A tier (best last slot Nidoqueen, Sheer Force + Poison STAB), Furret crest B (sub counted). Phone pass on all
  tabs: no overflow; Cores swap line drops under the name on phones, Dex score on one line.
- 18 Nov: Cores swap options must keep the tier (replacement ≥ replaced, paired by tier). Balance swap now Vaporeon ⇄ Clefable (S⇄S).
- 20 Nov: Vincent: legal EV spreads only (510 total / 252 per stat), no debug over-legal EVs. Icy Wind for Vaporeon is a Luck's Tent 11-badge tutor, so not legal yet.
- 20 Nov: Dark Gardevoir beaten (--beat darkgardevoir, old 16 Nov export). Next: Rift Garbodor, six = core + Muk-A (Gastro Acid) + Clodsire. Sash question: no blanket Sash on boss counters (overflow lost at breaks, Corrupted Cave poison chip, bar-4 Rock Blast); Arcanine-H keeps its Sash for bar 2.
- 20 Nov: Team tab = general play order (Vincent): Gholdengo · Arcanine-H · Golisopod-A · Vaporeon · 2 swaps; roles by slot. Hard-fight leads only on the Fights tab.
- 20 Nov 13:52 export (505): party = general order (Gholdengo, Arcanine-H, Clodsire, Muk-A, Vaporeon, Golisopod-A), levels 55-58. To do: level to 60, Clodsire Unaware capsule + Sitrus. 5 staging catches → Overflow. box_audit: fixed crash on an 'evolved' line without ': '.
- 20 Nov: Fights tab boss card redone (Vincent: bars/field made no sense): bar_plan.py searches the six's switch order turn by turn; Garbodor plan = Muk GA+KO → Clodsire (Curse/Recover/EQ) bars 1-2 → Golisopod Bone Rush bars 3-4; all six live (worst-case targeting); no sure win without Clodsire. Field row = real multipliers; Boosted row; Speed row.
- 21 Nov: Garbodor beaten (--beat garbodor). Next: Karrina (Singles, Blessed Field): swaps Diggersby + Clefable, lead Clefable. Hand pairing (state plan_pairs, new fight_plans override): Runerigus-Clefable, Musharna-Arcanine-H, Granbull-Vaporeon (special: Intimidate + Babiri), Alakazam-Golisopod-A (Skill Link vs Sub), Fearow-Gholdengo, Nidoking-Diggersby. Waiting on community tips.
- 21 Nov: Amanda beaten out of order (--beat amanda). Vincent wants ONE six for all remaining fights (Karrina, Spector day/night, Jenner, Erick): one_six prepass in fight_plans (rules first, then counters) → core + Florges + Scrafty. Counters: Karrina 5/6, Spector day 5/6, night 3/6, Jenner 4/6, Erick 3/6. Armarouge+Scrafty had more counters but 3 Ground weaknesses (rule b).
- 21 Nov: back to core + 2 swaps per fight (one_six off). Core roles: Gholdengo lead (singles + doubles left), Arcanine-H lead 2, Vaporeon mid, Golisopod-A closer. Closer check (remaining fights): Golisopod SD 9/24 full HP, 11.5 at 60% HP vs DD Crawdaunt 4/24. Karrina swaps: Diggersby + Clefable, hand pairing restored.
- 21 Nov: Team tab order/labels (Vincent): Core 1 Lead Gholdengo · Core 2 Lead partner Arcanine-H · Core 3 Mid game Vaporeon · Flex 1/2 (Battle start / Mid game / Closer) · Core 4 Closer Golisopod-A last. core order in state = [lead, partner, mid, closer]; team = core[:3]+swaps+core[3:]. Fights 'Boosted' row now computed from real move category (Blessed Field boosts special Normal/Fairy only).
- 21 Nov: 20 Nov 17:24 export (518): party built (Karrina six at cap except Arcanine-H 59). Fights: Lead row removed (Vincent). Typhlosion Crest modelled from game code (contact x1.3, Atk=SpA): stays B — its legal contact moves are weak (no Flare Blitz / punches). update.py: 5 engine runs in parallel, 140s → 78s.
- 21 Nov: Fights cards simplified (Vincent): Bring + Field only. Field = type pills with green ▲ / red ▼ multipliers + notes (special only) + '▲ Yours' boosted moves; foe→counter list and x/n badge removed.
- 21 Nov: Fights Field section: 'Your moves here' one line per move (▲/▼ ×N, sprite, Pokémon, move, type pill or 'field bonus'); shows weakened moves too (Gholdengo Shadow Ball ×0.5 on Blessed). Bone Rush ×1.5 on Haunted Field is real (fieldtext damageMods, 'Spooky scary skeletons!').
- 21 Nov: field display audited vs game code (Battle_Move.rb 1365: move bonus x max(flag, type) bonus; typeCondition via eval; x0 = move fails). Added flag boosts (Concert sound moves), all condition notes, ✕ fails, swap moves from ideal builds. Erick (Murkwater Surface): Ground moves fail -> Golisopod-A Bone Rush unusable there.
- 21 Nov: Fights tab shows only the upcoming fight; later fights folded ('Later fights · n'). Field move-bonus rows shortened ('N named moves').
- 21 Nov: fight cards show the ace's sprite (Karrina Nidoking, Spector Banette, Jenner Klinklang, Erick Toxtricity) instead of a number.
- 21 Nov (trial): Fights upcoming card gets 'Faster' (foes faster than all six: Alakazam 228, Fearow 205, Nidoking 188 vs Arcanine-H 155) and 'Watch' (Musharna Sleep → Safeguard; Runerigus Toxic Spikes → Clefable/Gholdengo immune; Fearow Focus Energy). Team cards: red line for weakened/blocked moves next fight (Gholdengo Shadow Ball ×0.5 on Blessed). Next battle card: no x/n.
- 21 Nov: Cores rebuilt by role (Vincent): Lead / Doubles lead / Flex / Closer per core, closer needs a setup move, setters lead, swaps by role + tier. theme T keeps the best row per name (crested Zoroark-H = A).
- 21 Nov: Cores = best 4 per style, same method for all (Vincent's core no longer forced on Balance). Notable swaps only (one role, tier >=, within 0.01) — none qualify now. Balance best: Arcanine-H / Overqwil / Slowking / Golisopod-A (1.041); his core 1.034 (#5, tie).
- 21 Nov: core_fights.py (new): best core of 4 for the REMAINING Ch9 fights only (69k cores from top 45; closer w/ setup, no 3+ shared weakness). #1 Golisopod-A / Slowking / Chandelure / Florges: 21.5 of 24 foes (Spector halves). Vincent's core 17/24 (#1991). Not adopted yet (Vincent decides).
- 21 Nov: arch_fights.py: best core PER ARCHETYPE vs remaining Ch9 fights (cores.py archetype rules). TR 21.5/24 (Oranguru/Palossand/Walrein/Golisopod, 3x B), Balance 20.5 (Gothitelle/Chandelure/Florges/Golisopod), Setup 20.5, Grassy 19.5, Sun/Snow 17.5, Electric 13.5; Vincent's balance core 17.
- 21 Nov: Cores now judged on OVERALL strength + synergy (self-sufficient 4), Ch9 terms removed (counters, Ch9 type gaps, closer counters). Strength = tier score (raw meta 'mix' over-rated Mandibuzz/Swampert whose Smogon kits aren't legal). Vincent's Balance core = #1 Balance again (0.893).
- 22 Nov: Karrina beaten (--beat karrina). Next: Spector day (Haunted Field, doubles): flexes Zoroark-H (Taunt vs Perish Song; Normal/Ghost = immune to all their Ghost moves) + Oranguru (Safeguard vs 3 Hypnosis users). Threats: Perish trap (Gothitelle Shadow Tag, Gengar Mean Look, Prankster Murkrow Perish Song), Mega Banette (Prankster Destiny Bond; engine uses base stats), Houndstone Last Respects. Teach lines on free slots now say 'replaces an empty slot'.
- 22 Nov: Spector day builds: Oranguru TR/Psychic/Safeguard/Protect, Inner Focus, Sitrus (TR lets Golisopod-A outspeed all six); Zoroark-H Bitter Malice over Shadow Ball. New state 'items' override. checks.py: TR on a flex + Thunder Wave = warning.
- 22 Nov: 21 Nov 21:58 export (520): Spector day six fully built at Lv 60, no To do / box moves. Zoroark Crest verified: copies the last living party member (re-checked each switch-in); with Golisopod-A last it copies Skill Link + Bug/Ground (no use).
- 22 Nov: Cores churned after Karrina (tier scores moved: Pincurchin C→D killed Electric, Decidueye rose). Fix: chapter-frozen strength snapshot team/core_strength.json for cores + their tier chips. Cores back to the 21 Nov set (Balance = Vincent's core).
- 22 Nov: Cores tab removed (cores.py only with CORES=1). Flex order enforced: slot 4 mid-game flex, slot 5 closer flex (setup move) → Oranguru 4, Zoroark-H 5. team_fights.py (new): core + best 2 flexes per remaining fight. Yours 13/18; Golisopod-A/Chandelure/Glalie-A/Florges 16/18 (same 5/6 on Spector day; +2 Jenner, +1 Erick). Vincent to decide.
- 22 Nov: Vincent: core four is fixed (best VGC four), flexes only per fight. core_formats.py (new): his core #1 in singles .972 and doubles .969 of all styles' top cores; kit = Thunder Wave, Make It Rain spread, Intimidate; no Fake Out / redirection.
- 22 Nov: Zoroark exception in order_team (only slots 3-6, leads fixed; moves the best copy to slot 6 if gain > .05) + Team tab callout. Spector day: copies Golisopod-A (Skill Link + Bug/Ground), no better option → order unchanged. Fights 'Their team' list: each foe in order, types, Speed, one note.
- 22 Nov: Zoroark rule clarified: leads may move only as a deliberate trade (copy gain >= .30 'OP' and > lead loss); callout lists considered leads. Spector day: Gholdengo copy (Good as Gold) +.25 < .30 → kept. Fights foe notes: bullets, explained abilities / items, move names, no 'can KO'.
- 22 Nov: Zoroark callout shrunk to one small line; Fights 'Their team' = 2-column grid (1|2 / 3|4 / 5|6) of sprite + name, leads outlined, no notes.
- 22 Nov: rule ONE THOUGHT PER LINE (page + chat). Zoroark box = 3 lines; Next battle card = format line + Bring line.
- 22 Nov: bottom nav fixed to 5 columns; Dex rebuilt as icon tier list (S Tier... tiles, sprite + name), detail sheet one fact per line.
- 22 Nov: Dex sheet: no location, best Smogon tier only, stat colour scale vs box, nature +/−, party = real build, unique 'why' line (7 dupes / 372) instead of counters.
- 22 Nov: Dex sheet 'Why <tier> tier' bullets (fights rank, foes beaten, best fights, meta, top stats, ability effect, strongest move) replace the unique-trait line.
- 22 Nov: tiers rebuilt general + meta-first (Vincent): 70% meta dominance (usage x format weight, Ubers-banned .95, Tatsugiri combo ignored without Dondozo) + 30% in-game over all 32 fights (new all-fight engine run). Cut-offs S .72/A .58/B .41/C .27. S: Gholdengo, Annihilape, Slowking-G, Amoonguss, Ceruledge, Muk-A + Golisopod-A/Veluza-A (Aevian). Vaporeon → B (NU usage). Core check: Vincent's core .836 vs best .850 (Gholdengo/Overqwil/Alomomola/Golisopod-A, needs B-tier Overqwil); 4th-slot alternatives within .005.
- 22 Nov: Team Builder tab (builder.py): per core slot, needs + top 5 with the other three kept. Gholdengo #1 lead, Golisopod-A #1 closer; slot 2 Clefable .844 > Arcanine-H .836; slot 3 Alomomola / Azumarill .837 ≈ Vaporeon .836.

- 22 Nov: Team Builder rebuilt: every owned Pokémon checked per slot against the role's real tools (legal moves/ability), ranked by tier then tools (closer: boost size), chips instead of numbers.
  Ranks: Gholdengo #2 lead (Annihilape #1), Arcanine-H #1 doubles lead, Vaporeon #8 mid (B tier; Glalie-A / Musharna-A / Alomomola above), Golisopod-A #1 closer.
- 22 Nov: Builder slot 1 = singles lead by speed / 1-2 hit KOs / takes a hit vs all game trainers; chips reworked (no 'status-proof'); needs + rank text removed; yellow 'Also strong' = Annihilape (lead win 70% vs Gholdengo 62%; outspeeds 75% vs 52%).
- 22 Nov: Builder slot 1 chips: Outspeeds / Takes N hits to KO / Resists / Weak to / spread or single target; KOs chip dropped; pick sorted in tier+preference order (Gholdengo now 3rd of the S tier).
- 22 Nov: legality audit (scripts/team/legality.py, Ch9 story point): not obtainable yet = Gholdengo (999 coins, ~300 exist by Ch8), Annihilape (Rage Fist), Ceruledge/Armarouge (armors = Shayda shop), Porygon-Z (Dubious Disc), Electivire (Electirizer), Rhyperior (Protector), Parasect-Aevian (Xen Waste). Trade evos OK via Link Heart.
- 22 Nov (Vincent): confirmed out = Gholdengo, Annihilape, Ceruledge, Armarouge, Porygon-Z, Rhyperior (Protector Ch10), Parasect-Aevian (Xen Waste Ch12). Electirizer OK (Ch9 / held). Link Heart is limited: 8 trade-evolved mons owned vs 4 fixed Link Hearts by Ch8 (Oceana Pier, River's End, Aquamarine Cave 2 x2) + Route 2 trailer random stock. Link Heart = trade for every trade method (Evolution.rb checkEvoConditionsTrade; TradeSpecies needs the partner species in the party).
- 22 Nov: one Link Heart only (Slowking, A tier). De-evolve To do cards for 12 Pokémon (13 copies); they're scored as the prior stage. Core slot 1 Gholdengo -> Veluza-Aevian stand-in. Builder handles an empty slot ('Recommended').
- 22 Nov: Route 2 trailer items count as obtainable (Vincent); Slowbro-Galar kept. Link Heart still limited to one (Slowking). To do re-checked: 12 de-evolve cards + Veluza-Aevian build card.
- 22 Nov: 4 Link Hearts, S/A only -> still just Slowking (A). Scored all trade evos: Porygon2 B .53, Escavalier B .44, Electivire C .39, Golem C .39, Machamp C .38, Alakazam C .32, Dusknoir C .29. Engine now stops at the last reachable stage instead of gating the whole line.
- 22 Nov: Builder: yellow 'Suggested' on every slot (tier + role fit + matchups) and key-detail chips (redirection / status / setup / spread...). Suggestions: Veluza-A (=pick), Amoonguss over Arcanine-H, Alomomola over Vaporeon, Golisopod-A (=pick).
- 22 Nov 11:33 export: core = Veluza-A / Amoonguss / Alomomola / Golisopod-A (his picks). Role builds for Amoonguss (Spore/Rage Powder/Sludge Bomb/Protect, Modest HP/SpA, Sitrus) and Alomomola (Wish/Aqua Jet/Wake-Up Slap/Protect, Adamant HP/Atk, Sitrus). Builder: live tiers, stability margin, unique suggestions, 'why not' lines; Slowking-Galar now suggested for slot 3 (allowed since Arcanine-H left: no 3-way Ground weakness). Dex sheet = ideal build + 'yours' diffs. Dark-mode fix.
- 22 Nov: Aevian / crest tiers from community opinion (community.py; forum threads + wiki). Golisopod-A .95, Veluza-A .78 (kit, not discussed), Glalie-A / Froslass-A / Mismagius-A .74, Roserade-A .75, Lapras-A .70, Toxtricity-A .66, Musharna-A .50 (dropped to A), Palossand .30; Zoroark Crest .72, Phione .55, Furret .45, Ariados .35. Whiscash Crest = Ch14 -> not counted + To do remove. Fetch from bash curl (web-fetch agent can't resolve rebornevo / wiki.gg).
- 22 Nov: crest chapters = earliest instance (wiki vs walkthrough): Whiscash Ch7 (was 14), Thievul 5, Fearow/Silvally/Relicanth/Swalot 8. Whiscash crested back (B). Builder re-checked: suggestions Veluza-A / Amoonguss / Slowking-Galar / Golisopod-A, no 3-way weakness together.\n
- 22 Nov: Builder: tap card = Dex sheet; Teach chips for tools not in the build; type matrix with checkboxes. Build/text alignment for Veluza-A, Glalie-A, Froslass-A, Unfezant-A, Toxtricity-A.
- 22 Nov: Vincent confirmed Veluza-A slot 1. Slot 2 final = Amoonguss: Spore / Rage Powder / Clear Smog / Protect (VGC: Spore + Rage Powder 100%, Pollen Puff 61% not legal, Clear Smog 52% Doubles OU = core's only stat reset), Modest 252 HP/SpA, Sitrus (rules; online Rocky Helmet).\n
- 22 Nov: Builder fit + 0.2 per core weakness the candidate covers that no one else resists. Slot 3 rec = Slowking-Galar (Regenerator / Chilly Reception pivot, S); Muk-Alola runner-up (resists Ghost/Dark, weak to Ground only, no recovery).\n
- 22 Nov: core final = Veluza-A / Amoonguss / Slowking-Galar / Golisopod-A. Slot 4 rec Golisopod-A (only S closer left; Zoroark-H A). Spector six: Zoroark crest moves Slowking-G to slot 6 (copies Regenerator). Fight-six rule check: one-off types now tiebreak (was blocking on Fire/Ghost).
- 22 Nov: BUG: after Slowking-G joined, slot 2 suggested Scrafty (B) over Amoonguss (A) on tool count; I said all 4 agreed without re-reading the page. Fixed: fit = 2x tier + tools capped at 2; new check 'Builder: my suggestion matches your core'; rule: verify the page after the final run.\n
- 22 Nov: Spector (day) flexes re-checked with the new core: Oranguru + Zoroark-Hisui kept (45.01 vs best 45.10 Zoroark-H + Solrock; evaluator scores Trick Room / Safeguard 0, and TR suits the slow core). Builder Flex 1 / Flex 2 cards added (fight_plans 'alts').
- 22 Nov: Chilly Reception out (snow only, no Ice types on the team): Slowking-Galar = Sludge Bomb / Psychic / Surf / Protect (Surf covers the 31 foes its STABs barely scratch: Steel, Tyranitar, Groudon, Krookodile...); regular Slowking = Surf / Psychic / Shadow Ball / Protect. Builder Teach chips removed.
- 22 Nov full audit: six builds pass move-legality / ability / EV / nature / Protect-4th / item rules; To do + Boxes match the 11:33 export; type matrix matches an independent chart; Spector team matches trainertext. Fixed: Golisopod-A ideal item Silver Powder -> Soft Sand (item now follows the moves it runs); raw ability ids on Dex sheets (INNERFOCUS -> Inner Focus). Verified in Battle_Move.rb: Haunted Field typeMods = second type multiplied in; only Fire Spin family (Ninetales' only Fire move) becomes Fire/Ghost.\n
- 22 Nov: Dex roles: tile label + filters + sheet line, from the build (builder.role_of). Verified 386 tiles = sheet roles; party labels unaffected.
- 22 Nov: Builder slot lists filtered to each Pokémon's best-fit (Dex) role: 8 mismatches removed (Clefable, Mandibuzz, Lapras-A, Arcanine, Zoroark, Ninetales-Alola, Swampert, Mismagius-A). Build audit of all 30 listed Pokémon: legal moves, Protect 4th, abilities, EVs / nature vs Speed, item boosts a move it runs - all pass.
- 22 Nov: core synergy check: 5/6 pairs work; Veluza-A + Slowking-G share Ground; Amoonguss + Golisopod-A share Fire/Ice/Flying but Rage Powder + Spore buy Swords Dance turns. Found + fixed: Slowking-G Surf (spread) hit Golisopod-A super effectively -> Shadow Ball. Best partners on every Dex sheet; Core synergy card in the Builder.
- 22 Nov: guide refresh: Team tab labels match the Builder (Doubles lead), flex levels read from the box (no 'Lv ?'), 'see its To do card' only when a card exists.\n
- 22 Nov: Builder max 3 chips per Pokémon; core synergy shows how they play together first; Best partners removed from the Dex; 'Why X tier' cut to the main rationale.
- 22 Nov: Core synergy card hidden; synergy now weighs every Builder suggestion (+0.15 x pair score with the other three). Full update + read-back: 4/4 core + flexes unchanged.
- 22 Nov: guide pass (all 10 suggestions): Fights progress + Plan block + threat dots; To do checklist + Coming soon + Boxes folded in; Builder gap line (Flying -> Lapras-Aevian); matrix ticks the six; C&A one line.
- 22 Nov: bottom nav fixed (grid had 6 columns for 5 tabs); Fights Plan block + threat dots removed.
- 22 Nov 20:41 export: Toxtricity-A = Core 1 (Torch Song / Boomburst / Sludge Bomb / Protect, Punk Rock, Charcoal); Torch Song added via engine.EXTRA_LEGAL; Punk Rock now modelled (recommend.py). Annihilape / Electivire de-evolved. Builder gaps: Flying (Lapras-A), Psychic (Muk-Alola).

## 23 Nov — Community tab + Aevian sentiment (3 Reddit inputs)
- Inputs saved in workspace/team/community_inputs.json: 1 'tierslop' V14 list (sprites matched vs Battlers), 2 UNSUBRAMEN V14 list, 3 'favorite Aevium form' thread. Imgur album dropped (Imgur blocks automated reads).
- community.py: FORUM = old 22 Nov ratings; AEVIAN = 2/3 x both lists' marks + 1/3 x FORUM, +/-0.02 per net gameplay comment (max .06). SENT = every pro / con point per Aevian (owned or not), shown on Dex sheets ('What players say') and the Community tab ('Not owned yet', community-only grade).
- Tier moves: Lapras-A, Musharna-A A->S; Unfezant-A, Leavanny-A, Ampharos-A, Gastrodon-A B->A; Mismagius-A A->B. Toxtricity-A stays S.
- builder.py fit counts only role tools the BUILD runs (could-learn = half): Leavanny-A (could learn Rage Powder) had passed Amoonguss; now 8.15 vs 7.94, so stability keeps Amoonguss. 4/4 agree.
- 23 Nov (2): Builder lists = S / A only (B only when a slot has < 3 S / A; never C / D), no 6-option cap, any Pokémon meeting the slot's gate (not only best-fit role). S / A that would make 3 of 4 weak to one type stay visible with a red '3 of 4 weak to X' chip, never suggested (Lapras-A: Ground). Priority STAB in the build counts as a closer tool (+0.8; Glalie-A Grassy Glide). Flex lists add every S / A with per-fight score >= .5. fight_plans alts 8 -> 30.
- Dedenne Crest added (Vincent: available now; CREST_CH 9, state crests_owned). crests.py fix: only PHYSICAL attacks use Speed (game item text). Dedenne crested = C.

## 23 Nov — Team Planner replaces core-of-4 (Vincent: "what I have been doing is not working")
- Lost Spector day AND night. Root causes: fixed core of 4 never matched per fight; counters picked on damage dealt; field type-chart overrides missing (Haunted: Ghost hits Normal neutrally -> Oranguru / Zoroark-H were NOT immune).
- fields.py field_typemod(): Battle_Move.rb pbTypeModifier ported (Cave, Holy, Underwater, Fairy Tale, Glitch, Haunted, Bewitched, Sky, Infernal, Deep Earth, Deux Finalis); engine.chart_eff takes the field. Flash / Dazzling Gleam break Haunted Field for good (Battle_Field.rb breakField).
- planner.py (state mode='planner'): six from Party + Active (S/A/B), defense first: members taking < 50% per foe x3, one-shots -4, no type hits 3, every type resisted once, main types twice, answers to their win conditions x3, offense second; leads = pair vs their lead pair. planner_tab.py = Planner tab (replaces Builder in the nav). state fight = spector2 (night).
- Spector night six: Golisopod-A + Muk-Alola (leads), Glalie-A, Musharna-A, Swampert, Clodsire. Gaps: Fire resisted once; no answer to Tailwind or spread moves.
- 23 Nov: Planner tab cleaned (Vincent): 'How they win' removed; Game plan card (leads, turn 1 targets, who takes each back foe); member chips = Walls (takes < 50%) / Beats (deals 100%+); checks + alternatives + method folded. Team tab Zoroark note only when a Zoroark is in the six.
- 23 Nov: Planner member cards = 2 general cues (scripts/team/cues.py): 'Switch in on X / Y / Z moves' (immunities + absorb abilities, then 4x and 2x resists, by how common the type is) + 'Bring in when ...' (job from ability, then build moves). Game plan + checks + method folded under 'Details' at the bottom (for me, not Vincent).
- 23 Nov: Planner cues shortened to chips (Vincent: 1-3 words): green = job (Breaks Sash / shields, Stat reset, Grassy Terrain, Sleep, Spread, Unaware...), grey = Immune X / Resists X / Y. Max 3.
- 23 Nov: Team tab in planner mode: no 'Core N · role' / 'Flex N' labels, only 'Lead' on the planner's two leads; Next battle card opens the Planner and drops the old 'Bring' swaps line.
- 23 Nov 22:34 export: party = the Planner six, all builds done. New: Shuppet, Yamask, Torterra (B). Amoonguss was flagged Overflow by cuts.json, a hand list from 7 Nov ("Rage Powder covered by Leavanny-A"), never updated. Retired cuts.json: Active keeps S / A / B + the six; only C / D Active mons move out (live tier by species, crest tier counts when held); S / A in Overflow with no copy in Party / Active move in (6: Froslass-A, Mandibuzz, Mismagius-A, Ninetales-Alola, Roselia-A, Slowking). Gastrodon-A West missed (same species name as his regular Gastrodon).
- 23 Nov (still losing): planner re-weighted to Vincent's 3 priorities: 1) resist the MOVES they carry (each damaging move, field second types + type chart, weighted by power x field; none hits 3, nobody-resists -6), 2) super effective (or field-boosted x1.5) on every foe, 3) lead pair resists every attack their two leads carry (pair score x4 in the six score). One-shots -4. Pool adds S / A from Overflow he is moving in. Planner tab: 'Your leads vs their leads', 'Their moves vs your six', 'Who hits them hard' grids. checks: fight-six resist gap = warning in planner mode (3+ weak still blocks). make_report5: one To do card per Pokemon (merge, first build's Teach lines win).
- Spector night six: Swampert + Alomomola (leads), Muk-Alola, Clodsire, Musharna-A, Mandibuzz. Gap: Luxray Facade (Normal) resisted by none.
- 23 Nov (final Spector night pass): planner scores TWO plans every run: A keep the field, B a lead uses Flash / Dazzling Gleam and the rest is scored on the no-field engine run (r<run>n); field-neutral 'cmp' (safe switch-ins, one-shots, SE coverage, 3-weak) picks the winner (night: keep 37.5 vs break 37.0). Lead pairs lose points when a lead's spread move (Earthquake...) hits its partner. Planner tab: ALL their attack types (Electric was hidden: one user only), red 'No Earthquake next to partner' chip, break-field banner when plan B wins. Clodsire: Flash replaces Curse (mid-fight field break option).
- 23 Nov: Spector night builds audited move by move (Vincent: 'why Wake-Up Slap?'): Alomomola = Wish / Wide Guard / Helping Hand / Protect, Bold 252 HP / 252 Def (Wake-Up Slap + Aqua Jet out: its 75 Atk does little; Wide Guard blocks Rock Slide / Heat Wave / Eruption); Swampert Hammer Arm -> Deluge (Water STAB, x2 when hit first); Muk-A Gastro Acid -> Shadow Sneak (Ghost x1.5, priority, SE on Sigilyph / Typhlosion / Banette); Mandibuzz Pluck -> Tailwind (answers their Tailwind). Magical Seed on Haunted = +1 Def / +1 SpD AND burns the holder (Battler.rb seedCheck): never on physical attackers (their Luxray runs it for Guts). Planner: Aevian bonus (+1 per Aevian in the six, tiebreak).
- 23 Nov: Vincent asked why he had to catch bad moves himself. Cause: the planner picked the six but took stored generic builds without a fight audit. Fix: planner.move_why() gives every move of the six a data reason (best hit on which foes by power x STAB x type x field, super effective on, field x1.5, spread / partner hit, priority, their real items for Knock Off, sleep-immune foes); an attack that is the best hit on no foe and has no special job is FLAGGED (red, '⚠ check'). Planner tab: collapsed 'Why these moves' per Pokemon. Spector night six: 0 flags.
- 23 Nov: guide tips (Vincent pasted the walkthrough entries for Spector day + night) saved in workspace/team/fight_tips.json as tips with needs (speed_control, spread_defense, spread_attack, anti_sleep, anti_perish, resist:T, ko:X, answer:X, priority_vs:X, lead_hits:X). planner.py scores +3 per tip met and lists who meets each need; Planner tab 'Guide tips: N of M covered' (collapsed). Night six covers 5 / 5. Bug found: Mandibuzz fell A -> B (support build) and dropped out of the pool -> the current six now always stays in the pool.
- 23 Nov 07:51 export: Active slimmed to 58 (starts #464). Party = the Spector night six with all fight moves. Open: Swampert / Clodsire / Musharna-A hold Focus Sash (build: Soft Sand / Sitrus / Spell Tag), Mandibuzz no EVs. Bug: promote_1108.json (8 Nov tiers) pushed Druddigon + Exeggutor (now C) back into Active -> promotions now need the LIVE tier S / A. Box moves: Cursola, Glaceon, Mudsdale, Passimian (C) to Overflow.
- 23 Nov 08:03 export: Spector night six fully built (items Soft Sand / Sitrus / Black Sludge / Sitrus / Spell Tag / Sitrus, EVs set), Active 54 (starts #468), no box moves, no To do cards, no legality flags. Planner re-check: same six (keep the field).
- 23 Nov: keep vs break re-checked for the real six. Engine numbers: breaking the field = -8% damage dealt (Musharna-A Shadow Claw loses OHKOs on Sigilyph / Typhlosion / Banette), -14% damage taken. NOT in the engine: foe abilities (Guts / Flare Boost) and their Magical Seeds (Haunted seed burns the holder -> Luxray Guts + Facade 140, Sigilyph Flare Boost). planner cmp now adds guide tips and +4 per non-lead seed abuser a break denies (Luxray), and the break plan also tests the keep plan's six. Result: same six, Flash plan wins 57.5 vs 45.0: lead Alomomola + Clodsire, turn 1 Flash + Wide Guard. PLAN_SIX env evaluates a given six.
- 23 Nov: Spector beaten (Vincent, his own six) -> --beat spector,spector2, next = Spirit Jenner (jenner9, Concert Venue, Singles, foes Lv 63-66, sound-heavy). Fixes: Flash break only on fields whose fieldChange lists Flash / Dazzling Gleam (Concert Venue can't be broken); stale planner_break.json no longer leaks into an unbreakable fight (it had written Flash into Chandelure: restored). Flagged moves now cost -4 each in the pick; Fake Out reason (x1.5 on Concert). Lead pair gets +3 when it can KO a guide 'ko:' lead target; break plan -5 in a KO race.
- Planner tab = evaluation of his boxes (Vincent): six with 'Swap options' (best 2 replacements, six score delta) + 'Your boxes for this fight' (every pool mon graded Great / Good / Weak: resists N of M moves, super effective on K, one-shot by X). Team tab = the planner's six. Provisional Jenner six: Glalie-A (lead), Chandelure, Azumarill, Lapras-A, Muk-A, Scrafty. Guide tips for Jenner still needed.
- 23 Nov: Core Builder (Vincent: one main core + flexes as needed, no fixed roles, no opponent): scripts/team/core4.py -> team/core4.json + Builder tab (7th nav item, after Team). Best general 4 from Party + Active + S/A Overflow (top 26 by tier score, all 4-sets): strength (tier scores x10) + defense (shared weakness -2, 3-weak -4, +0.3 per type resisted) + offense (+0.25 per type hit SE by the builds) + synergy (phys + spec mix counted on 2+-attack members only, fast + slow, redirection / sleep + setup, Intimidate, speed control, setup answer, spread friction) + Aevian +0.3. Result: Golisopod-A, Slowking-Galar, Veluza-A, Musharna-A (44.2). Next step: planner = this core + 2 flexes per fight.
- 23 Nov: core locked (Vincent): update.py runs core4.py before the planner; planner.py keeps core4's 4 and searches only the 2 flexes (whole pool); slot 1 = singles lead / left doubles lead, slot 2 = doubles partner (singles fight: slot 2 = best doubles partner); roles Core / Flex + Lead / Doubles lead / Mid game / Closer in planner.json. Team tab: Core / Flex labels + 'Flexes for the next fight' card (opponent, field, format, their lead, each flex's role + why, threats, guide tips). Legacy --beat swap-teach block disabled in planner mode (it had taught Musharna-A Gastro Acid over Play Rough: restored). Jenner: Scrafty (Flex, Lead), Musharna-A (Core, Doubles lead), Lapras-A (Flex, Closer), Golisopod-A, Slowking-G, Veluza-A.
- 23 Nov: party order by role (Vincent): 1 = lead, 2 = doubles lead, then mid game, then closers (a flex closer before a core-only closer); core / flex does not decide the slot. Jenner: Scrafty, Musharna-A, Slowking-G, Veluza-A, Lapras-A, Golisopod-A. Tabs renamed Builder -> Core, Planner -> Flex. Fights card order: name, format, field, their team, field effect, your + / - moves, Flex (= the Flex tab's 2 picks; later fights: 'picked when this fight is next'); 'Bring' removed.

## 23 Nov — Jenner: field + speed control
- Punk Rock fixed: recommend.py counted it twice (x1.69); engine now x1.5 on Concert / Big Top / Cave (Battle_Move.rb 1845), x1.3 elsewhere. Planner picks the engine candidate with the BUILD's ability (Tox was scored as Galvanize, Goli as Battle Armor).
- Planner: sound moves get the field's 'soundmove' boost (+ Punk Rock), Soundproof foes immune, Punk Rock defenders halve sound. Format-aware speed control term (+/-4 per foe outspeeding 4+ of the six); Flex tab 'Speed control' card.
- Core speed control: Slowking-Galar Thunder Wave replaces Shadow Ball (core4 synergy +1.5, -0.75 without). Core unchanged (46.79).
- Concert: sleep fails at Hype 3+ (noted on Lovely Kiss / Sing). Singles = one lead; slot 2 follows mid / closer order.
- Jenner six: Musharna-A (lead), Toxtricity-A (flex), Slowking-G, Veluza-A, Lapras-A (flex), Golisopod-A.
- 23 Nov (later): Vincent sent Singles + Doubles mindsets and the Rejuvenation 'core of 3 + 3 flexes' approach: saved in community_inputs.json 'mindset', shown on the Community tab.
- core4.py: core of N (state core_n = 3): pivot move (+1, Regenerator +.5), field-reliant abilities -1.5, singles fit (fast cleaner / bulky pivot / wallbreaker) + doubles fit (Fake Out-redirection / spread-speed control / bulky attacker). Core = Golisopod-A, Slowking-G, Veluza-A.
- planner.py: 3 flexes from the top 30; singles mindset (2 checks per foe, outspeed + OHKO, priority, pivots, immunities, hazards), doubles mindset (disruption, spread, Wide Guard, no hazards), field hijacker +3, boss breaker on boss fights; flex jobs on Team / Flex tabs.
- Jenner six: Musharna-A (lead, flex), Tox-A (field hijacker), Slowking-G, Veluza-A, Lapras-A (flex), Golisopod-A. Singles mindset fails: no check for Porygon-Z / Kommo-o / Klinklang, no fast OHKO, no priority (Jenner Lv 63-66 vs cap 60).
- 23 Nov: Dex tagged by win-con role A-E (wincon_tags.py, builder.json 'tags'): tiles show letters, filter chips, sheet 'Win-con roles'. Win-con input saved as community mindset 'wincon'. Next: Core / Flex from the tags.
- 23 Nov: Flex tab cut to their team / your six (flex swap options with gains + losses) / honest singles checklist. Planner models foe setup (FSETUP + field statusBuffs: Concert Work Up +2), checks use the boosted hit, 'paralyse then one-shot' (Speed/2). Jenner: no check for Stoutland, Porygon-Z, Kommo-o, Klinklang; for this fight Azumarill would beat Veluza by +26 (core locked).
- 23 Nov: core = raw chapter power (core_mode 'chapter'): Toxtricity-A, Arcanine-H, Gallade (1-v-1 wins vs Jenner + Erick: 7 / 7 / 8 of 12; together 10 of 12, Porygon-Z and Kommo-o left for flexes). Old core Golisopod-A / Slowking-G / Veluza-A won only 4 of 12 each. Planner now fills flexes around it (Musharna-A, Glalie-A, Slowking-G; to review next).
- 23 Nov: chapter_brief.py (what makes each fight hard: setup, speed, priority, spread, types, abilities, items, healing, field) drives Core tab (fights left, pre-check, core, core check) and Flex tab (pre-check, 3 flexes with why, re-check). Core with foe setup counted = Musharna-A, Toxtricity-A, Gallade; Jenner flexes Muk-Alola, Arcanine-H, Azumarill (17 of 19 points). Nav: Fights first. Items limited to held ones, by count.
- 23 Nov: layout v2. Fights: all open, their team + field only. Core: fights left (hard points folded) / must-cover list / core with why chips / type check / core check / folded extras. Flex: what the flexes must cover (core check + core mindset) / 3 flexes / re-check (six + mindset). Mindset checklist per format (+8 each). Jenner six unchanged; open: Stoutland speed, Normal resists, two checks (Noivern / Klinklang), safe switch (Slowking-G for Azumarill = -0.6).
- 23 Nov audit: fixed Leaf Blade (Gallade -> X-Scissor), Flash on Clodsire (-> Toxic), Extreme Speed false flag, Musharna lead (dies to +2 Return) -> Arcanine-H lead, Heavy Slam dead on Golurk (-> Hammer Arm), Stomp Tantrum name bug, Arcanine-H ability. New: per-fight flex builds, core sit-out (+10), fight EVs. Jenner: Arcanine-H, Golurk, Muk-A, Toxtricity-A, Musharna-A, Azumarill; Gallade sits out; 19/19 brief points answered.
- 24 Nov (23 Nov 15:58 export): he applied the Jenner builds. Same six, 19/19 brief points, zero flags. Left: Azumarill Lv 55 -> 60, Toxtricity Focus Sash -> Charcoal. items_seen keeps items he took off (Charcoal); level-ups count in the 'Before' checklist.
- 24 Nov: Items tab (items_owned.py). Jenner skipped until Lv 65; next = Erick (doubles, Murkwater). Erick six: Muk-A (lead), Gallade, Dragalge, Toxtricity-A (Will-O-Wisp over Boomburst: hits partner), Golisopod-A (Shadow Claw over Bone Rush: Ground fails), Azumarill; Musharna sits out. 21/21 brief points, zero flags; open: spread attack, Wide Guard.
- 24 Nov: Erick beat every six -> model audit: Thunder Raid x6 underrated, Mega Toxtricity scored unmega'd, foe abilities off, field speed missing. Fixed in engine + model_gaps check + freeze (alt field) plan + hard doubles lead rule. Core now Musharna-A, Gallade, Florges. Erick: Musharna-A + Swampert lead, Dragalge, Chandelure, Muk-A, Gallade (Florges sits out); freeze plan scored lower (7.5 vs 16).
- 24 Nov: Vincent: 'none of these teams work' -> COUNTER BUILDER: Fights + Builder (one dedicated hard counter per foe, slot N vs their N); Core / Flex / Team tabs removed, checks moved to Community. Grassy Surge (Glalie-A) field plan added and wins for Erick (5 turns of Grassy Terrain). Erick: Glalie-A vs Electivire, Musharna-A vs Raichu, Roserade-A vs Magneton, Golisopod-A vs Togedemaru, Muk-A vs Chandelure (1-v-1 win), Slowking-G vs Toxtricity; 5 of 6 hard counters.
- 24 Nov: Builder v2: real field header, their six in full detail, 2-bullet game plan per counter. Engine: Focus Sash / Sturdy, resist berries. Erick (Grassy Surge plan): Glalie-A / Musharna-A lead vs Electivire / Raichu, Roserade-A vs Magneton, Golisopod-A vs Togedemaru, Sylveon vs Chandelure (1-v-1 win), Slowking-G vs Mega Toxtricity.

- 25 Nov (Erick redo, export 24 Nov 15:33): Grassy Surge is an OVERLAY (Overlays = true), Murkwater stays: Grassy plan removed. Focus fire model
  (both their leads on one target turn 1, real field), Fake Out / Wide Guard / redirection support for the freezer, Lightning Rod both ways,
  Mimicry, pool = all boxes. Six: Ampharos-A (Blizzard freezer) + Scrafty (Intimidate, Fake Out Electivire) lead; Camerupt, Golisopod-A,
  Zoroark-H (outspeeds + one-shots Chandelure before Burning Jealousy), Gastrodon. 0 flagged moves.

- 25 Nov (Jenner, Erick beaten, cap 65): Z-moves, ability capsules per fight, Unaware / Intimidate vs setup, recoil, singles lead 1-v-1,
  seed attack stages, partner-only moves dead in singles. Six: Copperajah (lead vs Stoutland), Ninetales-A, Aurorus, Glalie-A, Florges,
  Palossand-Fiery-A. 0 flagged moves. Porygon-Z has no 1-v-1 winner: Choice-lock play.

- 25 Nov (Builder v3): game field notes on top, foldable matchup cards (threat / counter / game plan from the six's real builds).
  Engine level bug fixed (owned mons were Lv 55): Jenner six now Glalie-A (lead), Ninetales-A, Lapras-A, Golurk, Musharna-A, Toxtricity-A; 6/6 hard.

- 25 Nov: Builder field + plan merged into one folded card, matchups start folded. Dex renamed Tiers (3 lists kept); tier score adds team value (hard-counter share + mindset kit, 25%). Ch10 hook: state tier_fights.

- 25 Nov: Fights tab rebuilt (fights_tab.py): folded card per Ch9 fight, green check on beaten ones; Jenner = full example (field effects, their six with stats / items, guide tips area).

- 25 Nov: nav Tiers first; Ch10 hard fights added (Clown Caricature, Flora, Florin) with guide tips, not switched yet; trainer faces on fight cards; general usefulness = counter tiebreak; Ch10 tier hook 70/30.

- 25 Nov (export 24 Nov 20:54, Jenner audit): items follow the move's REAL type after -ate abilities (items_owned.atype, blocking C&A check); counter item = booster of its move on its foe (Lapras-A Hard Stone: Noivern 90% -> 109%); planner if/elif bug that reset per-fight moves fixed (Glalie Ice Fang now on To do); Tiers = ranked lists, no letter grades.

- 25 Nov: Tiers page back to S-D groups (best first in each); win-con role labels / filters removed from the page and sheet (kept internal).

- 25 Nov (review feedback): Hype ranges + worst-case Hype 4 damage taken, required speed answer (singles), tiers 40/35/25, old core / flex views and checks removed, per-fight Protect text, Solrock-Idol name match. Jenner six now Glalie-A, Sylveon, Solrock (Fusion), Frosmoth (Stun Spore), Musharna-A, Toxtricity-A; 6/6 hard at Hype 4, 0 flags.

- 28 Nov: Jenner cleared, Chapter 10 start. Locked Ch10 core honored (Toxtricity-A / Furret-Crest / Meowscarada / Arcanine-H / Talonflame / Ninetales-A); Trick Room TM unlocked (chapter tool, not default); tiers reweighted 40% kit / 35% community / 25% in-game; Clown Caricature singles plan published.

- 29 Nov: Builder tab renamed Team; shows all 6 locked members (not just those with a counter card for the fight). Active box never demotes Aevians / crest holders / state.active_keep. Phione + Phione Crest build added, Rhydon + Paras-A kept in Active. Red Overflow moves cut from 20 to 10.

## 2026-11-29 — v2.1: new export + gates + Clown bars
- New export parsed (538 Pokémon, 2026-11-28 20:35); old 24 Nov export discarded.
- state.build_cards_for=[] + make_report5.py gate: no auto-build cards for Active/Overflow unless named (v2.1: never auto-edit pre-built Pokémon).
- state.overflow_force applied AS-IS (Silvally, Slowking, Tangrowth, Mismagius-A, Braviary, Arcanine, Crawdaunt, Zoroark, Torterra, Dachsbun, Cyclizar, Unfezant, Typhlosion, Emboar, Rampardos, Drapion-A, Leavanny-A, Clawitzer, Dragalge, Vaporeon, Tsareena, Camerupt) — _protected() returns False for these.
- state.boss_bars['clown'] = 4 bars (Giratina Ghost/Dragon, Pidgey, Blacephalon +1 all after break, Porygon-Z Wonder Guard + Toxic Orb). planner_tab.py renders a "Boss bars" card per form before the single lumped matchup.
- To do shows 0 cards for the locked six (they already match the locked build); 17 red Overflow moves.

## 2026-11-29 — v2.1 five targeted fixes
- state.locked_builds: hardcoded authoritative Toxtricity-A/Furret/Meowscarada/Arcanine-H/Talonflame/Ninetales-A builds (Timid/Jolly/Jolly/Adamant/Adamant/Timid). planner_tab merges them into _FB so the Team card nature/EVs/moves/item always match v2.1.
- state.plan_builds[clown/flora/florin]['Talonflame']: Flying Gem per-fight item override.
- state.plan_leads['clown'] = Ninetales-Alola (Aurora Veil setter, Dark Crystal Cavern enables Veil without Hail).
- state.blocklist: Starly/Impidimp/Girafarig/Inkay/Flamigo/Magnemite/Noivern — never promoted, forced to Overflow.
- state.overflow_force: v2.1 18-name list (Camerupt/Clawitzer/Crawdaunt/Mismagius-A/Palossand/Rampardos/Slowking/Torterra/Tsareena/Vaporeon/Golurk/Deerling/Scolipede/Geodude/Fomantis/Dachsbun/Cyclizar/Miltank).
- state.active_keep: v2.1 approved roster only (Phione/Lapras-A/Clodsire/Whiscash/Alomomola/Mandibuzz + hijackers + Rhydon/Paras-A).
- state.bench_prep + new Bench tab: full ideal profile (evo line, ability, nature, EVs, item, 4 moves) for Phione/Clodsire/Alomomola/Mandibuzz/Rhydon/Paras-A.
- tier_all.py: kit bonuses (+15 Light Clay Veil/Snow Warning/Gale Wings/high-impact crests/No Guard Sing/Take Heart, +10 Knock Off/Unaware/Wide Guard) on top of the 40/35/25 blend.
- Win-condition 4-step script on Team tab for clown/flora/florin.

## 2026-11-29 — v2.1 nine targeted fixes
1. state.party_order + locked_core + build_done: canonical 6 order (1 Ninetales-A, 2 Meowscarada, 3 Furret, 4 Toxtricity-A, 5 Talonflame, 6 Arcanine-H). make_report5 suppresses mint/EV/Ability lines for locked builds; only Level / Evolve / Teach-locked-move lines survive. Party-order callout card on Team tab.
2. active_keep: pinned Gastrodon/Swampert/Whiscash/Golurk. skip_promote_n=[229] blocks Magnemite. Remote PC Defensive Swap card on Team tab.
3. planner.py speed fix: recompute FAST from real Speed stats before writing matchup chip (fixes 'Slower' for Tox vs Giratina).
4. state.win_con_script replaces hardcoded Clown steps; removes Knock Off Porygon-Z line; Protect-stall Toxic Orb.
5. Florin → Doubles in bosses.py.
6. state.custom_bench_moves / custom_cards: Clodsire Stomping Tantrum; Farigiraf no Magma Drift; Grimmsnarl keep Play Rough; Malamar keep Topsy-Turvy; Staraptor low-pri; Phione keeps Take Heart (user confirmed legal via Rare Candy + Debug).
7. dedup_overflow_n=[480,481,482] — only Inkay #479 promoted.
8. blocklist cleared → build cards exist for all promotions → C&A warning clears. SPEED_FIX disabled when a locked core is present (removes Ice Shard override).
9. Rating card on Team tab: Ch10 Off 9.7 / Def 7.6 / Overall 8.7; General Off 9.3 / Def 6.2 → 8.1 with swap.
