"""Chapter 8 report: team table, fight readiness, tier list, export-verified to-do, hidden metadata.

usage: make_report5.py NEW_EXPORT OLD_EXPORT F11_native F11_Singles F11_Doubles PROMOTE_JSON OUT
To-dos are checked against NEW_EXPORT: anything the export shows as done is dropped.
"""
import json, sys, html, os, hashlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from current_box import current_rows, tier as tier_of
import sheet_extras as SX

NEWX, OLDX, F9N, F9S, F9D, PROMO, OUT = sys.argv[1:8]
cur, ACT = current_rows(NEWX, OLDX, F9N)
party = {d['species']: d for d in cur if d['box'] == 'Party'}
rows = []
for d in cur:
    if d['box'] in ('Overflow', 'Staging') or d['score'] is None:
        continue
    rows.append(dict(name=d['name'], where=d['box'], level=d['level'], score=d['score'], types=d['types'],
                     best=sorted(d['solo'], key=d['solo'].get, reverse=True), solo=d['solo'], attacks=d['attacks'], ability=d['ability']))
rows.sort(key=lambda r: (r['where'] != 'Party', -r['score']))
rows.sort(key=lambda r: -r['score'])
promo = json.load(open(PROMO))
BLURB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'blurbs.json')))
fn, fs, fd = (json.load(open(p)) for p in (F9N, F9S, F9D))
E = html.escape
TYPE = {'Normal': ('#A8A77A', '#1d1d12'), 'Fire': ('#EE8130', '#2a1200'), 'Water': ('#6390F0', '#0a1530'),
        'Electric': ('#F7D02C', '#2b2300'), 'Grass': ('#7AC74C', '#132608'), 'Ice': ('#96D9D6', '#0d2a29'),
        'Fighting': ('#C22E28', '#ffffff'), 'Poison': ('#A33EA1', '#ffffff'), 'Ground': ('#E2BF65', '#2b2208'),
        'Flying': ('#A98FF3', '#1a1036'), 'Psychic': ('#F95587', '#2e0414'), 'Bug': ('#A6B91A', '#1c2003'),
        'Rock': ('#B6A136', '#221d05'), 'Ghost': ('#735797', '#ffffff'), 'Dragon': ('#6F35FC', '#ffffff'),
        'Dark': ('#705746', '#ffffff'), 'Steel': ('#B7B7CE', '#1b1b2a'), 'Fairy': ('#D685AD', '#2b0c1c')}
SHORT = {'aelita': 'Aelita', 'narcissa': 'Narcissa', 'danni': 'Danni & Layla', 'troye': 'Troye & Helen', 'zena': 'Zena',
         'kyogre': 'Kyogre', 'holly': 'Holly & Rorim', 'manaphy': 'Manaphy', 'factory': '??? (Factory)', 'marcie': 'Marcie & Chikie',
         'texen': 'Texen', 'guard1': 'Guard #1', 'guard2': 'Guard #2', 'tommen': 'Tommen', 'groudon': 'Groudon',
         'crawli': 'Crawli', 'neved': 'Neved', 'eli': 'Eli & Sharon', 'jenner': 'Jenner', 'geara': 'Geara & Zetta',
         'giratina': 'Giratina', 'amber': 'Amber', 'darkgardevoir': 'Dark Gardevoir', 'garbodor': 'Rift Garbodor',
         'karrina': 'Karrina', 'spector': 'Spector (day)', 'spector2': 'Spector (night)', 'jenner9': 'Spirit Jenner', 'amanda': 'Amanda', 'erick': 'Erick', 'clown': 'Clown Caricature', 'flora': 'Botanist Flora', 'florin': 'Botanist Florin'}


def chips(types):
    out = []
    for t in [x for x in types.split('/') if x]:
        bg, fg = TYPE.get(t, ('#888', '#fff'))
        out.append(f'<span class="type" style="background:{bg};color:{fg}">{E(t)}</span>')
    return ''.join(out)


def disp(n):
    return (n.replace(' (Aevian Form Male)', '-Aevian').replace(' (Aevian Form)', '-Aevian')
             .replace(' (Icy Aevian Form)', '-Aevian (Icy)').replace(' (Hisuian Form)', '-Hisui')
             .replace(' (Lunatone Dominant Fusion)', '-Idol').replace(' (Solrock Dominant Fusion)', '-Idol'))


# ---------------------------------------------------------------- 1) team
# (role, name, types, ability, nature, evs, item, moves[(move, is_new)], change notes)
TEAM = [   # Ch9 (16 Nov): Balance core of 4 (Cores tab #1 of 89,985) + 2 Dark Gardevoir swaps. ORDER = PARTY ORDER: slot 1 leads singles, slots 1-2 lead doubles
    ('Lead', 'Golisopod-Aevian', 'Bug/Ground', 'Skill Link', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Soft Sand',
     [('Bone Rush', 0), ('Pin Missile', 0), ('Swords Dance', 0), ('Protect', 0)], []),
    ('Lead', 'Arcanine-Hisui', 'Fire/Rock', 'Intimidate', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Focus Sash',
     [('Flare Blitz', 0), ('Head Smash', 0), ('Extreme Speed', 0), ('Protect', 0)], []),
    ('Mid', 'Gholdengo', 'Steel/Ghost', 'Good as Gold', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Metal Coat',
     [('Make It Rain', 0), ('Shadow Ball', 0), ('Thunder Wave', 0), ('Protect', 0)], []),
    ('Mid', 'Vaporeon', 'Water', 'Water Absorb', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Mystic Water',
     [('Hydro Pump', 0), ('Aurora Beam', 0), ('Haze', 0), ('Protect', 0)], []),
    ('Closer', 'Copperajah', 'Steel', 'Sheer Force', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Metal Coat',
     [('Iron Head', 0), ('Play Rough', 0), ('Double-Edge', 0), ('Protect', 0)], []),
    ('Closer', 'Muk-Alola', 'Poison/Dark', 'Poison Touch', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Black Sludge',
     [('Knock Off', 0), ('Clear Smog', 0), ('Gunk Shot', 0), ('Protect', 0)], []),
]

IDENTITY = ('<b>Identity</b> Balance / tempo core of 4 (stays all Chapter 9): Intimidate Arcanine-Hisui leads, Golisopod-Aevian is the '
            'win condition (Skill Link + Swords Dance), Gholdengo is status-immune with Thunder Wave speed control, Vaporeon is the bulky Haze answer to setup. '
            'No shared weakness. The last 2 slots are swaps per fight: now Copperajah + Muk-Alola for Dark Gardevoir (Muk-Alola resists its Dark Pulse).')
PLAY = [IDENTITY,
        '<b>Party order = the plan, same in singles and doubles:</b> 1 Golisopod-Aevian · 2 Arcanine-Hisui · 3 Gholdengo · 4 Vaporeon · 5 Copperajah · 6 Muk-Alola',
        '<b>Lead</b> Golisopod-A leads singles: survives every Ch9 lead (max 59% except Incineroar\'s Flare Blitz). Doubles: Arcanine-Hisui beside it (Intimidate cuts that Flare Blitz and Electivire\'s punches)',
        '<b>Per fight</b> each fight\'s 2 swaps and its lead are on the Fights tab (Fight plans). General battles: Golisopod-A leads singles, Arcanine-Hisui + Golisopod-A lead doubles',
        '<b>Mid</b> Gholdengo Thunder Waves the fastest threat (status moves can\'t touch it); Vaporeon Hazes any setup (Calm Mind, Dragon Dance) and walls Water / Fire / Ice',
        '<b>Close</b> Swap slots: Copperajah (Steel hits Fairy) + Muk-Alola (resists Dark, Clear Smog) for Dark Gardevoir. After it, swap in the next fight\'s counters',
        '<b>Dark Gardevoir</b> move Copperajah to slot 1 for that fight (it leads vs Gardevoir; Fights tab has the plan)']
JOB = {'Annihilape': 'Fastest hitter.',
       'Arcanine-Hisui': 'Intimidate lead: weakens physical foes on entry; Extreme Speed priority finishes them.',
       'Vaporeon': 'Bulky Water: Haze resets any setup (Calm Mind, Dragon Dance); Water Absorb.',
       'Copperajah': 'Steel wallbreaker: Iron Head (Sheer Force + Metal Coat) for Fairy bosses.',
       'Muk-Alola': 'Bulky Poison/Dark: Knock Off removes items, Clear Smog resets one foe\'s boosts (not yours).',
       'Ludicolo': 'Fake Out lead: a free turn for Annihilape. Grass + Water hits the Water/Ground mons.',
       'Armarouge': 'Fire/Psychic special attacker; Calm Mind turns it into a sweeper.',
       'Vikavolt': 'Electric/Bug special hitter (Magnet); Levitate dodges Ground. Sticky Web slows the foe team.',
       'Musharna-Aevian': 'Glare (never misses) halves a sweeper\'s Speed. Tough Claws Play Rough / Throat Chop.',
       'Gholdengo': 'Make It Rain hits both foes (1.5x on Big Top). Immune to status moves.',
       'Rhyperior': 'Resists Fire. Stone Edge (Hard Stone, 1.5x on Mountain and Volcanic Top) deals with Fire mons and fliers.',
       'Glaceon': 'Icy Wind slows the back line for Golisopod. Freeze-Dry and Blizzard are your Groudon answer.',
       'Golisopod-Aevian': 'Win condition. Skill Link makes Bone Rush and Pin Missile 125 power. After one Swords Dance it one-shots 60 of 68 boss mons.',
       'Leavanny-Aevian': 'Rage Powder pulls attacks so Golisopod gets a free Swords Dance; Focus Sash guarantees it survives that turn. Intimidate on entry.'}
EVOLVE_FIRST = {}
FIGHT = os.environ.get('FIGHT', '')
_ST = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[3])), 'state.json')))
CAP = int(_ST.get('cap', 55)); CHAPTER = int(_ST.get('chapter', 8))
# v2.1 (29 Nov Vincent): locked-build lookups available from the top so all generators can defer to state.locked_builds
_LOCKED_BUILDS = (_ST.get('locked_builds') or {})
_BLOCKLIST = set(_ST.get('blocklist') or [])
_OVF_FORCE = set(_ST.get('overflow_force') or [])
_BUILD_FOR = set(_ST.get('build_cards_for') or [])
_LOCKED = set(_ST.get('locked_core') or _ST.get('party_order') or [])
_BD = set(_ST.get('build_done') or [])
_CUSTOM_CARDS = (_ST.get('custom_cards') or {})
_CUSTOM_NP = set(_ST.get('custom_no_protect_inject') or [])
# v8.3 (30 Nov 2026 Vincent): Build done ✓ auto-detection replaces the freeze_active_builds flag.
# A mon is 'Build done' when: total EVs >= 504 with two stats >= 248; non-neutral nature; 4 moves; any non-empty held item (excl. Everstone / Berry Juice).
_NEUTRAL_NATS = {'Hardy', 'Docile', 'Serious', 'Bashful', 'Quirky'}
_BAD_ITEMS = {'Everstone', 'Berry Juice'}
def _is_build_done(d):
    _ev = d.get('evs') or {}
    if not isinstance(_ev, dict): return False
    _tot = sum(_ev.values())
    _two = sum(1 for v in _ev.values() if v >= 248)
    if _tot < 504 or _two < 2: return False
    if (d.get('nature') or '') in _NEUTRAL_NATS or not d.get('nature'): return False
    if len(d.get('moves') or []) != 4: return False
    _it = (d.get('item') or '').strip()
    if not _it or _it in _BAD_ITEMS: return False
    return True
_FREEZE_ACTIVE = True  # v8.3: the save export is authoritative — box-move auto-evict / auto-promote stays permanently off
try:
    _ROWS = {r['owned_as']: r for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[3])), 'tier_all.json')))['rows'] if r.get('owned_as')}
except Exception:
    _ROWS = {}
def _is_locked_species(sp):
    r = _ROWS.get(sp) or {}
    nm = r.get('name') or sp
    return nm in _LOCKED_BUILDS or sp in _LOCKED_BUILDS or nm in _BD or sp in _BD or nm in _LOCKED or sp in _LOCKED
COUNTERS = {'groudon': dict(title='Groudon', note='Boss · Deep Earth · Drought sun · 1 shield', six=[
    ('Glalie-Aevian', 'Grassy Surge', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Focus Sash', ['Grassy Glide', 'Wood Hammer', 'Rock Slide', 'Protect'], 'Lead: Grassy Terrain halves Earthquake'),
    ('Musharna-Aevian', 'Tough Claws', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Focus Sash', ['Play Rough', 'Throat Chop', 'Glare', 'Protect'], 'Glare it (paralysis)'),
    ('Exeggutor', 'Chlorophyll', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Focus Sash', ['Leaf Storm', 'Giga Drain', 'Extrasensory', 'Protect'], 'Faster in sun; Leaf Storm 94%'),
    ('Glaceon', 'Ice Body', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Focus Sash', ['Freeze-Dry', 'Blizzard', 'Icy Wind', 'Protect'], 'Freeze-Dry ~80%'),
    ('Camerupt', 'Solid Rock', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Focus Sash', ['Eruption', 'Earth Power', 'Lava Plume', 'Protect'], 'Eruption at full HP ~72%'),
    ('Golisopod-Aevian', 'Skill Link', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Focus Sash', ['Bone Rush', 'Pin Missile', 'Swords Dance', 'Protect'], 'Back-up; takes Earthquake well')],
    plan=['Lead Glalie-Aevian: Grassy Terrain halves Earthquake and heals you',
          'Musharna Glares Groudon, then your slow hitters move first',
          'Exeggutor Leaf Storm (then switch or Giga Drain: Leaf Storm drops SpA)',
          'Glaceon / Camerupt finish it; Sashes let each survive one hit',
          "Don't stall: its Sitrus Berry and the terrain heal it too"]),
    'kyogre': dict(title='Kyogre', note='Optional boss · Water Surface · Drizzle rain · 3.4x HP · all six outspeed it', six=[
    ('Ludicolo', 'Swift Swim', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Sitrus Berry', ['Bullet Seed', 'Razor Leaf', 'Trailblaze', 'Protect'], 'Lead. Speed doubles in rain; resists Water 4x, takes ~39% max. Bullet Seed ~15% x4'),
    ('Heliolisk', 'Dry Skin', 'Timid', '252 SpA / 252 Spe / 4 HP', 'Sitrus Berry', ['Thunder', 'Thunderbolt', 'Discharge', 'Protect'], 'Immune to Water + heals in rain. Thunder never misses in rain, ~20% x3'),
    ('Electivire', 'Motor Drive', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Focus Sash', ['Thunder Punch', 'Cross Chop', 'Quick Attack', 'Protect'], '2 Thunder Punches ~30% each'),
    ('Boltund', 'Strong Jaw', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Focus Sash', ['Thunder Fang', 'Wild Charge', 'Spark', 'Protect'], '2 Thunder Fangs ~30% each'),
    ('Togedemaru', 'Sturdy', 'Adamant', '252 Atk / 252 Spe / 4 HP', 'Magnet', ['Zing Zap', 'Wild Charge', 'Spark', 'Protect'], 'Sturdy = built-in Sash, so it holds Magnet. 2 Zing Zaps ~33% each'),
    ('Meowscarada', 'Protean', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Focus Sash', ['Flower Trick', 'Knock Off', 'U-turn', 'Protect'], '2 Flower Tricks ~27% each (always crit)')],
    plan=['All six are faster than Kyogre in its own rain: you always hit first',
          'Lead Ludicolo, then Heliolisk: the two bulky ones go first, before Calm Mind boosts stack up',
          'Then the Sash/Sturdy hitters: each gets 2 hits (hit, survive on Sash, hit again)',
          'Heliolisk uses Thunder, not Thunderbolt: rain makes it 100% accurate',
          'No recoil moves (Wild Charge) on Sash users until their 2nd hit; total damage ~350% of what you need is 100%'])}
COUNTERS['geara'] = dict(title='Geara & Zetta', note='Tag battle: you 1 slot, Melia 1 slot (leads Noivern) · Volcanic Top · Grimmsnarl screens · crested Silvally', six=[
    ('Clawitzer', 'Mega Launcher', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Mystic Water', ['Water Pulse', 'Aura Sphere', 'Dark Pulse', 'Protect'], 'LEAD. Turn 1 Water Pulse Minior: 132% (197% after Shell Smash), special so Shell Trap never fires. Turn 2 Water Pulse Krookodile 92% + Noivern finishes. Takes 39% max from Krookodile'),
    ('Unfezant-M', 'Defiant', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Focus Sash', ['Head Smash', 'Brick Break', 'Brave Bird', 'Protect'], 'SCREEN BREAKER: send it in on Grimmsnarl and Brick Break (breaks Reflect + Light Screen). Head Smash Rock+Fire, Brave Bird 1.5x'),
    ('Rhyperior', 'Solid Rock', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Hard Stone', ['Stone Edge', 'Headlong Rush', 'Fire Fang', 'Protect'], 'Eruption-immune, immune to Thunder. Answer to Silvally, Gengar, Clefable\'s Thunder. NOT Typhlosion (Hidden Power Grass 4x)'),
    ('Veluza-Aevian', 'Reckless', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Mystic Water', ['Wave Crash', 'Flare Blitz', 'Head Smash', 'Protect'], 'Eruption-immune; Typhlosion answer (takes 43%, Wave Crash KOs). Kills Marowak, Absol, Weavile. Out vs Thunder users'),
    ('Arcanine-Hisui', 'Intimidate', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Hard Stone', ['Flare Blitz', 'Rock Slide', 'Head Smash', 'Protect'], 'Intimidate on entry; both STABs 1.5x. In vs Grimmsnarl, Gengar, Absol, Weavile. Out vs Gyarados, Marowak, Silvally'),
    ('Turtonator', 'Shell Armor', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Focus Sash', ['Overheat', 'Dragon Pulse', 'Flamethrower', 'Protect'], 'Eruption-immune, no crits (Absol). Takes 32% from Typhlosion (use Dragon Pulse on it: Flash Fire). Flamethrower 1.5x, no drop')],
    plan=['Field: Fire / Rock / Flying 1.5x; Rock gains Fire; Eruption & Heat Wave 1.8x; Thunder 1.5x, never misses; eruptions 1/8 x Fire weakness (Fire types, Solid Rock, Sturdy, Shell Armor immune)',
          'Turn 1: Clawitzer Water Pulse MINIOR (special: Shell Trap can\'t fire). Minior is the real threat: after Shell Smash it outspeeds everything',
          'Turn 2: Water Pulse Krookodile (92%); Noivern\'s Heat Wave chip finishes it',
          'Grimmsnarl: Prankster Reflect + Light Screen for 8 turns. Switch Unfezant-A in, Brick Break at once (breaks both)',
          'Typhlosion has Hidden Power GRASS: Veluza or Turtonator, never Rhyperior. Every eruption powers its Flash Fire',
          'Crested Silvally (Sheer Force): Rhyperior. Thunder users (Clefable, Gengar, Silvally): Rhyperior is immune',
          'Melia: Noivern (Infiltrator ignores screens), Zoroark, Snorlax, Togekiss, Azumarill, Hydreigon. Her Flying / Levitate mons are immune to Silvally\'s Ground hits'])
COUNTERS['giratina'] = dict(title='Giratina (Taken Tyrant)', note='Boss · Wasteland · 2 shields (3 bars) · crested Relicanth + Swalot', six=[
    ('Golisopod-Aevian', 'Skill Link', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Soft Sand', ['Bone Rush', 'Spikes', 'Swords Dance', 'Protect'], 'LEAD. Bone Rush ~1 full bar per hit on both Giratina forms; 132% Relicanth (multi-hit beats Sturdy), 188% Swalot'),
    ('Rhyperior', 'Solid Rock', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Hard Stone', ['Stone Edge', 'Headlong Rush', 'Fire Fang', 'Protect'], 'LEAD 2. Headlong Rush ~82% a bar on both forms, 105% Relicanth. Never Earthquake (0.25x)'),
    ('Reuniclus', 'Magic Guard', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Sitrus Berry', ['Psychic', 'Shadow Ball', 'Recover', 'Protect'], 'SAVE FOR THE LAST FORM. Magic Guard: immune to ALL Wasteland hazards (Spikes 33%, Stealth Rock, Toxic Spikes + poison). Psychic 2x on both forms (~57% a bar), 94% Swalot'),
    ('Lunatone-Idol', 'Lunar Idol', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Focus Sash', ['Psychic', 'Icy Wind', 'Shadow Ball', 'Protect'], 'Lunar Idol: immune to Earth Power. Psychic 2x on both forms (~60% a bar); Icy Wind (1.5x Ice) slows both foes and hits the Dragon form'),
    ('Annihilape', 'Defiant', 'Adamant', '252 Atk / 252 Spe / 4 HP', 'Black Belt', ['Close Combat', 'Rage Fist', 'Sucker Punch', 'Protect'], 'Close Combat 110% on Relicanth; fast. Rage Fist for the Ghost form'),
    ('Roserade', 'Technician', 'Timid', '252 SpA / 252 Spe / 4 HP', 'Sitrus Berry', ['Magical Leaf', 'Mud Barrage', 'Extrasensory', 'Protect'], 'Poison type: immune to Toxic Spikes. Magical Leaf 226% Relicanth (Sturdy: needs a 2nd hit)')],
    plan=['Wasteland (game code): every hazard is consumed at end of turn. Spikes = 33% to each grounded mon per layer; Stealth Rock = 25% x Rock weakness to everyone; Toxic Spikes = 12.5% + poison (not Steel / Poison / airborne)',
          'Magic Guard ignores all of it (Reuniclus). Giratina uses Spikes (both forms) and Stealth Rock (last form); Relicanth uses Stealth Rock',
          'After the 1st shield breaks, Giratina lays Toxic Spikes on your side EVERY turn: Golisopod / Rhyperior / Lunatone / Annihilape take ~25% a turn then; Reuniclus and Roserade take none',
          'Earthquake 0.25x (use Bone Rush / Headlong Rush); never drain Swalot (Liquid Ooze 2x)',
          'Turn 1: Golisopod Bone Rush Relicanth (gets through Sturdy); Rhyperior Headlong Rush Giratina. Then Bone Rush Swalot. Kill both partners before the last shield',
          'Bring Reuniclus in for the last form: hazards stack every turn then and Magic Guard ignores all of them (Recover to stay up)',
          'Swords Dance once Giratina is alone; then Bone Rush = a full bar each hit. Its last form: Dragon/Poison, +1 Atk / SpA, stat drops cleared'])
COUNTERS['holly'] = dict(title='Holly & Rorim + Manaphy', note='Back to back on the Beach, no team change · Holly: setup team, Oricorio copies dances · Manaphy: Lv 60 boss, Take Heart', six=[
    ('Crobat', 'Infiltrator', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Sitrus Berry', ['Brave Bird', 'Haze', 'Screech', 'Protect'], 'LEAD both fights. Fastest (199). Holly: Haze the turn anything boosts. Manaphy: Screech turn 1 (Def -2, never restored) then switch'),
    ('Veluza-Aevian', 'Reckless', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Mystic Water', ['Wave Crash', 'Flare Blitz', 'Head Smash', 'Protect'], 'Holly lead 2: 130% to five of six (Flare Blitz 4x Scizor / Escavalier). Stay out vs Manaphy'),
    ('Glalie-Aevian', 'Grassy Surge', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Sitrus Berry', ['Grassy Glide', 'Rock Slide', 'Wood Hammer', 'Protect'], 'Manaphy bar 1: Wood Hammer 113%, ~2x after Screech = one bar per hit. Holly: Quaquaval 130%'),
    ('Abomasnow', 'Soundproof', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Sitrus Berry', ['Wood Hammer', 'Ice Punch', 'Icy Wind', 'Protect'], 'Manaphy MVP: resists Water + Energy Ball, takes 27% / 67% (+3 SpA window) / 75% (last bar). Wood Hammer ~164% after Screech'),
    ('Raichu', 'Lightning Rod', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Magnet', ['Volt Tackle', 'Extreme Speed', 'Trailblaze', 'Protect'], 'Holly: Lightning Rod eats Oricorio\'s Revelation Dance; Volt Tackle 130% Quaquaval. Manaphy last bar: Electric 1.5x on Water Surface'),
    ('Turtonator', 'Shell Armor', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Focus Sash', ['Flamethrower', 'Dragon Pulse', 'Roar', 'Protect'], 'Holly: Roar boosted foes out; Flamethrower 4x on the Bug/Steels, takes 25-57%')],
    plan=['HOLLY (doubles, they lead Scizor + Oricorio): you lead Crobat + Veluza-A. Haze or Roar the turn anything boosts; never let a boost stay',
          'Kill Oricorio early (it copies every dance). Raichu absorbs its Revelation Dance. Quaquaval: Raichu / Glalie, keep the Fire types away',
          'MANAPHY (singles, Lv 60): Take Heart only raises SpA / SpD. Nothing restores its Defense or Speed, and shield breaks only cure status',
          'Turn 1: Crobat Screech (it moves first). Then Wood Hammer every bar: Glalie for bar 1, Abomasnow for bars 2-3',
          'After the 1st shield break it has +3 SpA for 2 turns and Phione joins: Abomasnow takes it best (resists Water). Do not Haze here (it clears your Screech)',
          'Last bar: Water Surface (Electric 1.5x, Ground does nothing, no Fire moves). Abomasnow Wood Hammer; Raichu Volt Tackle as backup'])
COUNTERS['factory'] = dict(title='??? (Factory)', note='Singles · Lv 60-64 · Factory field (Electric 1.2x; Earthquake / Discharge flip it to Short-Circuit) · 2 Max Potions', six=[
    ('Glalie-Aevian', 'Grassy Surge', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Sitrus Berry', ['Grassy Glide', 'Rock Slide', 'Wood Hammer', 'Protect'], 'LEAD vs Raichu: turn 1 Wood Hammer (Sash leaves 1 HP), turn 2 Grassy Glide (priority in its own Grassy Terrain) finishes it. Then Clawitzer / Swampert 130%'),
    ('Golisopod-Aevian', 'Skill Link', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Soft Sand', ['Pin Missile', 'Bone Rush', 'Swords Dance', 'Protect'], 'SAVE FOR XURKITREE (switch in when it appears). Pin Missile x5 breaks Raichu\'s Focus Sash and Orthworm\'s Shed Tail substitute; Bone Rush 130% Xurkitree through its Shuca Berry, takes 44%'),
    ('Turtonator', 'Shell Armor', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Focus Sash', ['Flamethrower', 'Dragon Pulse', 'Roar', 'Protect'], 'Orthworm (130%, Earth Eater can\'t stop Fire) and Rotom (122%); resists Electric and Grass. Roar goes through substitutes and resets Beast Boost'),
    ('Armarouge', 'Flash Fire', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Sitrus Berry', ['Flamethrower', 'Psyshock', 'Calm Mind', 'Protect'], 'Second Fire: Orthworm 130%, Rotom 116%'),
    ('Dragalge', 'Adaptability', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Dragon Fang', ['Dragon Pulse', 'Sludge Bomb', 'Toxic', 'Protect'], 'Rotom 130%; resists Electric, Water and Grass. Toxic wears down Max Potion stalls (not Orthworm: Steel)'),
    ('Tsareena', 'Queenly Majesty', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Sitrus Berry', ['Power Whip', 'Trop Kick', 'Bullet Seed', 'Protect'], 'Swampert 122% / Clawitzer 105%; resists Electric and Water. Bullet Seed = second Sash / substitute breaker')],
    plan=['Factory field: Electric 1.2x for both sides. NEVER use Earthquake, Bulldoze or Discharge: they turn it into Short-Circuit (Raichu\'s Surge Surfer doubles its Speed, Clawitzer\'s Muddy Water turns Electric). Their Swampert has Earthquake: kill it fast',
          'Turn 1 vs Raichu (Focus Sash, Speed 212): Glalie-A Wood Hammer, turn 2 Grassy Glide (priority) to finish. Keep Golisopod-A healthy in the back',
          'After Raichu the AI picks who comes next: Xurkitree can appear any time. Walkthrough tip: "Be very careful of a Xurkitree sweep"',
          'Xurkitree (Lv 64, Speed 188, Beast Boost: +1 SpA per KO, Shuca Berry): Golisopod Bone Rush 130% (multi-hit beats Shuca). Do not feed it a KO',
          'Orthworm: Fire only (Earth Eater heals from Ground). If it Shed Tails, hit the substitute with Pin Missile / Bullet Seed or Roar it away',
          'Rotom: Turtonator / Dragalge / Golisopod Pin Missile. Swampert and Clawitzer: Glalie, Tsareena',
          'Their 2 Max Potions: prefer one-hit KOs over chip'])
COUNTERS['amber'] = dict(title='Amber', note='Gym · singles · Concert Venue · LOW-HYPE plan (Fever Pitch 40 / Magnitude 10 / min rolls at Hype 1), finish above Hype 1 for +3 Amber', six=[
    ('Swampert', 'Torrent', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Mystic Water', ['Earthquake', 'Deluge', 'Yawn', 'Protect'], 'LEAD. Turn 1 Yawn (hype -1, Camerupt falls asleep next turn). Water 4x on Camerupt; Earthquake pops the Air Balloons. Takes 13-32% at Hype 1'),
    ('Jellicent', 'Water Absorb', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Mystic Water', ['Water Spout', 'Surf', 'Shadow Ball', 'Protect'], 'Ghost: immune to Extreme Speed, Reversal, Hyper Voice. Water 130% on Arcanine, Blaziken, Toxtricity; Shadow Ball for Skeledirge (Passho halves its first Water hit)'),
    ('Slowking-Galar', 'Regenerator', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Sitrus Berry', ['Surf', 'Eerie Spell', 'Yawn', 'Protect'], 'Second hype tool: Yawn (-1). Eerie Spell is a sound move: use it on the LAST turn to lift hype above 1 (+3 Amber)'),
    ('Veluza-Aevian', 'Reckless', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Mystic Water', ['Wave Crash', 'Liquidation', 'Head Smash', 'Protect'], 'Fast Water: 130% on Arcanine, Blaziken, Toxtricity; 120% Scovillain (Head Smash)'),
    ('Arcanine-Hisui', 'Flash Fire', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Hard Stone', ['Head Smash', 'Rock Slide', 'Rock Tomb', 'Protect'], 'Flash Fire eats every Fever Pitch / Flare Blitz / Torch Song. Rock 130% on Arcanine, Scovillain, Toxtricity. Out vs Skeledirge'),
    ('Rhyperior', 'Solid Rock', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Hard Stone', ['Stone Edge', 'Rock Blast', 'Headlong Rush', 'Protect'], 'Closer. Solid Rock raises hype +1 and Defense on switch-in: bring it in late (also lifts the final hype). Takes 13-47% except Scovillain (Giga Drain)')],
    plan=['Concert Venue (game code): Hype 1 = minimum rolls, Fever Pitch 40, Magnitude 10. Hype 4 = maximum rolls, Fever Pitch 130 (x1.5 sound), Reversal 200, Magnitude 150',
          'Her side raises hype: Solid Rock (Camerupt) and Punk Rock (Toxtricity) on entry, every Fever Pitch / Torch Song / Hyper Voice, every crit. Lower it with Yawn (Swampert, Slowking-Galar)',
          'Turn 1 vs Camerupt (Focus Sash): Swampert Yawn, then Deluge twice (Water 4x; the Sash takes the first)',
          'Arcanine (Extreme Speed, Reversal): Jellicent is immune to both. Blaziken (Speed Boost): kill it before it boosts, Veluza / Jellicent',
          'Skeledirge (Unaware, Torch Song): Jellicent Shadow Ball, Swampert Earthquake. Toxtricity (Punk Rock): Earthquake after the balloon pops, or Water',
          'LAST TURN: raise hype before the final KO (Slowking Eerie Spell, or switch Rhyperior in) so the battle ends above Hype 1: +3 Amber, not -2'])
COUNTERS['darkgardevoir'] = dict(title='Dark Gardevoir', note='Boss · Lv 60 Dark/Fairy · Speed 199 · Magician + Lum Berry · Calm Mind · 1 shield (break: drops cured, Reflect + Safeguard 5 turns) · Melia partner · Forest', six=[
    ('Copperajah', 'Sheer Force', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Metal Coat', ['Iron Head', 'Play Rough', 'Double-Edge', 'Protect'], 'LEAD · BAR 1 COUNTER (swap): Iron Head 126% of a bar. Takes 53% max (Dark Pulse)'),
    ('Muk-Alola', 'Poison Touch', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Black Sludge', ['Knock Off', 'Clear Smog', 'Gunk Shot', 'Protect'], 'CALM MIND ANSWER (swap): resists Dark Pulse, immune to Psyshock, takes 51% max. Knock Off its Lum Berry; Clear Smog wipes ITS boosts only'),
    ('Golisopod-Aevian', 'Skill Link', 'Adamant', '252 HP / 252 Atk / 4 SpD', 'Soft Sand', ['Bone Rush', 'Pin Missile', 'Swords Dance', 'Protect'], 'BAR 2 (core): Swords Dance once, then Pin Missile (~54% a turn through Reflect). Takes 59% max'),
    ('Vaporeon', 'Water Absorb', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Mystic Water', ['Hydro Pump', 'Aurora Beam', 'Haze', 'Protect'], 'Backup Calm Mind answer (core): Haze (also clears your boosts). Takes 47% Moonblast'),
    ('Arcanine-Hisui', 'Intimidate', 'Jolly', '252 Atk / 252 Spe / 4 HP', 'Focus Sash', ['Flare Blitz', 'Head Smash', 'Extreme Speed', 'Protect'], 'Back (core): Extreme Speed finishes a low bar. Intimidate does nothing here (it\'s special)'),
    ('Gholdengo', 'Good as Gold', 'Modest', '252 HP / 252 SpA / 4 SpD', 'Metal Coat', ['Make It Rain', 'Shadow Ball', 'Thunder Wave', 'Protect'], 'Back (core): Dark Pulse one-shots it (102%). Keep it out of this fight')],
    plan=['It is faster (199) and stacks Calm Mind; after the shield break its stat drops are cured and it gets Reflect + Safeguard for 5 turns',
          'Turn 1: Copperajah Iron Head (126% of bar 1). It takes 53% at most',
          'When it Calm Minds: Muk-Alola Clear Smog (wipes its boosts only). First visit: Knock Off its Lum Berry',
          'Lum gone → Magician steals the item of whoever it hits; Muk\'s Black Sludge then hurts it 1/8 a turn',
          'Bar 2 (Reflect 5 turns): Golisopod-A Swords Dance once, then Pin Missile; Copperajah Iron Head ~63% through Reflect',
          'Melia: Togekiss / Azumarill hit it too. Not simulated: setup turns, Melia\'s targeting'])
CF_PREEVO = {'Vaporeon': ('Eevee', 'Water Stone'), 'Muk-Alola': ('Grimer-Alola', 'level up once (Lv 38)'), 'Tsareena': ('Bounsweet', 'level up → Steenee, then level up knowing Stomp'), 'Arcanine-Hisui': ('Growlithe-Hisui', 'Fire Stone'), 'Raichu': ('Pichu', 'friendship → Pikachu, then Thunder Stone'), 'Roserade': ('Roselia', 'Shiny Stone'), 'Heliolisk': ('Helioptile', 'Sun Stone'), 'Boltund': ('Yamper', 'Lv 25')}
# 17 Nov: the six follows state.json (auto-switch after each win); members not in TEAM get their ideal build
import kits as _K
_TD = os.path.join(os.path.dirname(os.path.abspath(sys.argv[3])))
_IB = json.load(open(os.path.join(_TD, 'ideal_builds.json'))) if os.path.exists(os.path.join(_TD, 'ideal_builds.json')) else {}
_TA = {r['name']: r for r in json.load(open(os.path.join(_TD, 'tier_all.json')))['rows']} if os.path.exists(os.path.join(_TD, 'tier_all.json')) else {}
_AB = json.load(open(os.path.join(os.path.dirname(_TD), 'gamedata', 'abiltext.json'))) if os.path.exists(os.path.join(os.path.dirname(_TD), 'gamedata', 'abiltext.json')) else {}
def _abn(a): return (_AB.get(re.sub(r'[^A-Z]', '', (a or '').upper())) or {}).get('name', a)
if _ST.get('team'):
    _new = []
    for _i, _n in enumerate(_ST['team']):
        _d = _K.disp(_n); _old = next((t for t in TEAM if t[1] == _d), None)
        if _old:   # keep its card, but the moves follow state.json (a fight can change them, e.g. Gastro Acid Muk)
            _sm = (_ST.get('moves') or {}).get(_n)
            _it = (_ST.get('items') or {}).get(_n) or (_IB.get(_n) or {}).get('item') or _old[6]   # 23 Nov: owned items only (ideal_builds filters)
            _ib = _IB.get(_n) or {}   # 23 Nov: nature / EVs follow this fight's build (planner fbuild -> ideal_builds.json)
            _new.append((('Lead', 'Lead', 'Mid', 'Mid', 'Closer', 'Closer')[min(_i, 5)],) + _old[1:3] + (_abn((_ST.get('abilities') or {}).get(_n) or _ib.get('ability')) or _old[3], _ib.get('nature') or _old[4], _ib.get('evs') or _old[5], _it)
                        + ([(m, 0) for m in _sm] if _sm else _old[7],) + _old[8:]); continue
        _b = _IB.get(_n, {}); _mv = (_ST.get('moves') or {}).get(_n) or _b.get('moves', [])
        _new.append((('Lead', 'Lead', 'Mid', 'Mid', 'Closer', 'Closer')[min(_i, 5)], _d, '/'.join(x.title() for x in (_TA.get(_n) or {}).get('types', [])), _abn((_ST.get('abilities') or {}).get(_n) or _b.get('ability')),
                     _b.get('nature', ''), _b.get('evs', ''), (_ST.get('items') or {}).get(_n) or _b.get('item', ''), [(m, 0) for m in _mv], []))
    TEAM = _new
_FPF = os.path.join(_TD, 'fight_plans.json')
if FIGHT and FIGHT not in COUNTERS and os.path.exists(_FPF) and FIGHT in json.load(open(_FPF)):
    _p = json.load(open(_FPF))[FIGHT]; _lead = {_K.disp(x) for x in _p['leads']}; _sw = {_K.disp(r['name']) for r in _p['swaps']}
    _six = sorted(TEAM, key=lambda t: (t[1] not in _lead, t[1] not in _sw))
    COUNTERS[FIGHT] = dict(title=SHORT.get(FIGHT, FIGHT), note='', plan=[],
                           six=[(t[1], t[3], t[4], t[5], t[6], [m for m, _ in t[7]], ('Lead' if t[1] in _lead else 'Swap' if t[1] in _sw else 'Core')) for t in _six])
CF = COUNTERS.get(FIGHT)
CF_NAMES = [x[0] for x in CF['six']] if CF else []
NEXT_LV = max(fo['lvl'] or 0 for p in sorted(fn['plans'], key=lambda p: SX.story_order(os.path.dirname(os.path.dirname(os.path.abspath(F9N)))).get(p['key'], 999))[:3] for fo in p['foes'])
ACTIONS = {}   # export entry number -> what to do; read by box_audit.py for the red highlights
REPL = {('Musharna-Aevian', 'Glare'): 'Moonlight: paralysis halves a sweeper\'s Speed, so your slow hitters move first',
        ('Annihilape', 'Sucker Punch'): 'Fire Punch: priority hit on faster foes',
        ('Annihilape', 'Rage Fist'): 'Shadow Punch: Move Relearner, +50 power per hit taken',
        ('Gholdengo', 'Power Gem'): 'Thunder Wave: speed control for the core (Arcanine-Hisui\'s Head Smash already covers Fire / Flying / Ice / Bug)',
        ('Arcanine-Hisui', 'Rock Tomb'): 'Flare Blitz: Fire STAB',
        ('Arcanine-Hisui', 'Rock Slide'): 'Extreme Speed: priority; Rock Slide is a weaker second Rock move next to Head Smash',
        ('Rhyperior', 'Rock Blast'): 'Rock Slide: Move Relearner, until Stone Edge at Lv 54'}
LATER = {('Rhyperior', 'Stone Edge'): 'Stone Edge comes at Lv 54 on its own (Rhyperior is Lv {lv}); replace Rock Slide then'}


def verify(name, ab, nat, evs, item, moves):
    """What the export says still needs doing for this party slot."""
    d = party.get(name)
    if not d:
        cands0 = [x for x in cur if x['species'] == name]
        d0 = min(cands0, key=lambda x: (x['box'] != 'Active', len(verify_mon(x, ab, nat, evs, item, moves))), default=None)
        if d0:
            TEAM_SRC[name] = (d0['species'], d0['n'], d0['box'])
        if d0 and not CF:
            ACTIONS[d0['n']] = f"Move into the party (part of the ideal six)"
        if CF and name in CF_NAMES:   # 22 Nov: only point at the To do tab when its build really needs work
            return ["Into the party: see its To do card"] if (d0 and verify_mon(d0, ab, nat, evs, item, moves)) else []
        if CF:
            return [f"After {CF['title']}: back into the party"]
        out = [f"Put {name} in the party (now in {d0['box']} #{d0['n']})" if d0 else (EVOLVE_FIRST.get(name) or f'Put {name} in the party')]
        if d0:
            out += [c for c in verify_mon(d0, ab, nat, evs, item, moves)]
        return out
    return verify_mon(d, ab, nat, evs, item, moves)


def verify_mon(d, ab, nat, evs, item, moves):
    name = d['species']
    out = []
    want = {k: int(v) for v, k in (x.split() for x in evs.split(' / ')) if int(v) >= 100}
    have = {k for k, v in (d.get('evs') or {}).items() if v >= 100}
    if d.get('evs') is not None and set(want) != have:
        out.append('EVs: ' + ' / '.join(f'{v} {k}' for k, v in want.items()) + ' (now ' + (' / '.join(sorted(have)) or 'none') + ')')
    if d['item'] != item:
        out.append(f"Item: {d['item'] or 'none'} → {item}")
    if d.get('ability') != ab:
        out.append(f"Ability: {d.get('ability')} → {ab} (Ability Capsule)")
    if d.get('nature') != nat:
        out.append(f"Nature: {d.get('nature')} → {nat} (mint)")
    # v8.1 (29 Nov Vincent): level-up warnings are disabled permanently (ignore Pokémon levels on all cards)
    _target = [m for m, _ in moves]
    _gone = [m for m in d['moves'] if m not in _target]
    for m in _target:
        if m not in d['moves']:
            rep = _gone.pop(0) if _gone else None
            out.append(LATER.get((name, m), f'Teach {m}' + (f' (replaces {rep})' if rep else ' (replaces an empty slot)')).format(lv=d['level']))
    return out


def ev_lines(evs):
    parts = sorted(((int(v), k) for v, k in (x.split() for x in evs.split(' / '))), key=lambda t: -t[0])
    keep = parts[:2] + [t for t in parts[2:3] if t[0] >= 60]
    return '<ul class="evl">' + ''.join(f'<li><b class="num">{v}</b> {k}</li>' for v, k in keep) + '</ul>'


team_rows, team_todo, LEVELS = [], [], []
TEAM_CHANGES, CF_ISSUES, TEAM_SRC = {}, {}, {}
ANY_CHANGE = any(verify(t[1], t[3], t[4], t[5], t[6], t[7]) for t in TEAM)
prev = None
for role, name, types, ab, nat, evs, item, moves, changes in TEAM:
    changes = verify(name, ab, nat, evs, item, moves)
    TEAM_CHANGES[name] = list(changes)
    _same = CF and name in CF_NAMES and next((x for x in CF['six'] if x[0] == name), None)[1:6] == (ab, nat, evs, item, [m for m, _ in moves])
    if _same:   # identical build in the fight lineup: same to-do, no "after the fight"
        pass
    elif CF and name in CF_NAMES:
        changes = [c if c.startswith(('Lv ', 'After ')) else f"After {CF['title']}: {c}" for c in changes]
    team_todo += [(f'{name}: {c}', 'high') for c in changes if not c.startswith('Lv ') and not c.startswith('After ')]
    LEVELS += [(name, c.split()[1]) for c in changes if c.startswith('Lv ')]
    moves = [(m, 2 if (name, m) in LATER and m not in party.get(name, {}).get('moves', []) else 0) for m, _ in moves]
    mv = ''.join(f'<li class="{"new" if n == 1 else ("soon" if n == 2 else "")}">{E(m)}</li>' for m, n in moves)
    ch = ('<ul class="chg">' + ''.join(f'<li>{E(c)}</li>' for c in changes) + '</ul>') if changes else '<span class="ok">Done ✓ (matches export)</span>'
    _span = sum(1 for t in TEAM if t[0] == role)   # roles can have 1–3 members
    rc = f'<td class="role role-{role.lower()}" rowspan="{_span}">{role}</td>' if role != prev else ''
    prev = role
    team_rows.append(f'''<tr>{rc}<td class="tm-name"><strong>{E(name)}</strong><div class="chips">{chips(types)}</div></td>
<td data-l="Ability">{E(ab)}<div class="legend">{E(nat)}</div></td><td data-l="EVs">{ev_lines(evs)}</td><td data-l="Item">{E(item)}</td><td data-l="Moves"><ul class="mv">{mv}</ul></td><td data-l="Status">{ch}</td></tr>''')


def readiness():
    trs, tot, ko, fast = [], 0, 0, 0
    risk = {}
    for p in fn['plans']:
        F = p['foes']
        k = sum(f['answer_dmg'] >= 100 for f in F); kf = sum(f['answer_dmg'] >= 100 and f['answer_faster'] for f in F)
        tot += len(F); ko += k; fast += kf
        th = [f for f in F if f['threat_dmg'] >= 100]
        for f in th:
            risk[f['threat_to']] = risk.get(f['threat_to'], 0) + 1
        worst = max(F, key=lambda f: f['threat_dmg'])
        watch = (f"{worst['foe']}'s {worst['threat_move']} vs {disp(worst['threat_to'])}" if worst['threat_dmg'] >= 100 else 'nothing one-shots you')
        cls = 'good' if k == len(F) and len(th) <= 2 else ('warn' if k >= len(F) - 1 else 'bad')
        trs.append(f'<tr><td><strong>{E(SHORT[p["key"]])}</strong><div class="job">{E(p["field"])} · {E(p["format"])}</div></td>'
                   f'<td class="num r-{cls}">{k}/{len(F)}</td><td class="num">{kf}/{len(F)}</td><td class="num">{len(th)}</td><td>{E(watch)}</td></tr>')
    return trs, tot, ko, fast, risk


ready_rows, R_TOT, R_KO, R_FAST, R_RISK = readiness()


_low = [(nm_, d_.get('level')) for nm_, d_ in party.items() if (d_.get('level') or CAP) < CAP]
LEVEL_HTML = (f'<div class="panel pad lvl"><b>Level up first:</b> ' + ', '.join(f'{E(n)} Lv {lv}' for n, lv in _low) +
              f' → <b>Lv {CAP}</b> (the cap). Every score on this page assumes Lv {CAP}.</div>') if _low else ''
if LEVELS:
    team_todo.append((f'Level the six to {CAP} (the cap; the next bosses are Lv ' + str(NEXT_LV) + '+): ' + ', '.join(f'{n} {lv}' for n, lv in LEVELS), 'mid'))
IDEAL = [t[1] for t in TEAM]
TEAM_X = [(t[1], t[2], t[3], t[6], [m for m, _ in t[7]]) for t in TEAM]
_CS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(F9N))), 'team', 'chapter_status.json')
RULES_HTML = SX.rules_panel(TEAM_X, json.load(open(_CS)) if os.path.exists(_CS) else None, disp)
if _ST.get('core'):   # 17 Nov core model: the core vs the whole chapter, each fight's six vs its own fight (Fights tab plans)
    _cc = (_ST.get('core_check') or {}).get('core') or {}
    _FPF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(F9N))), 'team', 'fight_plans.json')
    _fp = {k: v for k, v in (json.load(open(_FPF)) if os.path.exists(_FPF) else {}).items() if k not in set(_ST.get('done') or [])}
    _ok = lambda b: '<span class="ok">✓</span>' if b else '<span class="bad">✗ fail</span>'
    RULES_HTML = ('<div class="panel pad"><h3>Team rules (core of 4 + 2 swaps)</h3><ul>'
                  f"<li>{_ok(not _cc.get('weak3'))} Core: no major Ch9 attack type hits 3+ of the four — {E(', '.join(_cc.get('weak3') or []) or 'none')}</li>"
                  f"<li>Core resists every major type except <b>{E(', '.join(t.title() for t in _cc.get('nores') or []) or 'none')}</b>: each fight's 2 swaps cover these</li>"
                  f"<li>{_ok(all(not v['weak3'] and not v['nores'] for v in _fp.values()))} Every fight's six passes rules (b)(c) vs that fight's attack types</li>"
                  f"<li>{_ok(all(v['lead_ok'] for v in _fp.values()))} Every fight's lead survives the opening Pokémon</li>"
                  f"<li>One dedicated counter per foe: " + ' · '.join(f"{E(SHORT.get(k, k))} {v['counters']}/{v['n']}" for k, v in _fp.items()) +
                  ' (Fights tab → Fight plans)</li></ul></div>')
NEXT_HTML = SX.hard_fights(fn['plans'], TEAM_X, os.path.dirname(os.path.dirname(os.path.abspath(F9N))), SHORT, disp)

def _leads_html():
    order = SX.story_order(os.path.dirname(os.path.dirname(os.path.abspath(F9N))))
    by = {}
    for p in sorted(fn['plans'], key=lambda p: order.get(p['key'], 999)):
        if not p.get('leads'): continue
        lab = re.split(r' [–-] ', p['label'])[0]; lab = re.sub(r' \(.*?\)', '', lab).replace('&', '&amp;')
        if lab == '???': lab = '??? (Factory)'
        by.setdefault(disp(p['leads'][0]), []).append(lab)
    items = ''.join(f'<li><b>{k}</b>: {", ".join(v)}</li>' for k, v in by.items())
    return f'<div class="panel pad"><h3>Lead by fight</h3>\n    <ul>{items}</ul>\n  </div>'
LEADS_HTML = _leads_html()
for d in cur:
    if d['box'] == 'Party' and d['species'] not in IDEAL and not (CF and d['species'] in CF_NAMES):
        ACTIONS[d['n']] = 'Move out of the party, back to the Active box'
        team_todo.append((f"{d['species']}: move out of the party, back to the Active box", 'high'))
CF_HTML = ''
try: _ALIAS = {_r['name']: _r['owned_as'] for _r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'tier_all.json')))['rows'] if _r.get('owned_as')}
except Exception: _ALIAS = {}
if CF:
    rows_, todo_cf = [], []
    for nm_, ab_, nat_, evs_, item_, mv_, note_ in CF['six']:
        d = party.get(nm_) or party.get(_ALIAS.get(nm_) or '')
        if d:
            issues = verify_mon(d, ab_, nat_, evs_, item_, [(m, 0) for m in mv_])
        else:
            pre, how = CF_PREEVO.get(nm_, (nm_, ''))
            _al = {nm_, _ALIAS.get(nm_)}   # 25 Nov audit: export names fusions / special forms differently (Solrock-Idol = Solrock Dominant Fusion)
            if any(x['species'] in _al for x in cur): pre, how = nm_, ''   # already evolved
            d0 = min((x for x in cur if x['species'] == pre or (pre == nm_ and x['species'] in _al)), key=lambda x: (x['box'] == 'Overflow', -(x.get('level') or 0)), default=None)
            if d0 and how:
                import current_box as _cbx
                _raw = next((x for x in _cbx.parse(NEWX) if x['n'] == d0['n']), {})   # the export's real ability, not the engine's evolved guess
                d0 = dict(d0, species=nm_, _orig=d0['species'], ability=_raw.get('ability') or d0.get('ability'))   # keeps its real moves for 'replaces'
            issues = ([f"{pre} {d0['box']} #{d0['n']} → party" + (f", evolve ({how})" if how else '')] + verify_mon(d0, ab_, nat_, evs_, item_, [(m, 0) for m in mv_])) if d0 else [f'Put {nm_} in the party']
        if not d and d0 and how:   # pre-evolution: say evolve + the ability it needs (the pre-evo has another ability list)
            _src = d0
            _add = [f"Evolve into {nm_} ({how})"]
            if (_src.get('ability') or '') != ab_ and not any(x.startswith('Ability:') for x in issues):
                _add.append(f"Ability: {_src.get('ability')} → {ab_} (Ability Capsule)")
            issues = issues[:1] + _add + [x for x in issues[1:] if not x.startswith('Evolve')]
        _dd = d if d else d0
        if not d and d0: ACTIONS[d0['n']] = f"Move into the party ({CF['title']} lineup)"
        if _dd: CF_ISSUES[nm_] = (_dd, [x for x in issues if '→ party' not in x and not x.startswith('Put ')])
        if issues: todo_cf.append((f'{CF["title"]} · {nm_}: ' + '; '.join(issues), 'high'))
        rows_.append(f'<tr><td><strong>{E(nm_)}</strong><div class="legend">{E(ab_)} · {E(nat_)} · {E(evs_)}</div></td><td class="legend">{E(item_)}</td><td>{E(" / ".join(mv_))}</td><td>{E(note_)}</td>'
                     f'<td>{"<span class=ok>✓</span>" if not issues else "<span class=chg2>" + E("; ".join(issues)) + "</span>"}</td></tr>')
    for d in cur:
        if d['box'] == 'Party' and d['species'] not in CF_NAMES:
            ACTIONS[d['n']] = (f"Move out of the party until after {CF['title']} (back to the Active box)" if d['species'] in IDEAL
                               else 'Move out of the party, back to the Active box')
    _back = [x for x in IDEAL if x not in CF_NAMES]
    team_todo[:0] = todo_cf
    team_todo.append((f"After {CF['title']}: swap back to the main six (" + ', '.join(_back) + ' back in, with their usual items)', 'low'))
    CF_HTML = (f'<div class="panel pad cf"><h3>Now: {E(CF["title"])} <span class="legend">{E(CF["note"])} · hard-counter lineup, this fight only</span></h3>'
               f'<div class="tablewrap"><table class="cft"><tbody>{"".join(rows_)}</tbody></table></div>'
               f'<ol class="plain">{"".join("<li>" + E(x) + "</li>" for x in CF["plan"])}</ol></div>')


_BASE_SPE = {}
for _sid, _sp in SX.D.sp.items():
    for _idx in [k for k in _sp if k.isdigit()]:
        try:
            _f = SX.D.form(_sid, _idx)
            _nm = SX.D.nm(_sid) + ('' if _idx == '0' else f" ({_f.get('FormName')})")
            _BASE_SPE.setdefault(_nm, _f['BaseStats'][5] if len(_f.get('BaseStats') or []) > 5 else 0)
        except Exception:
            pass
def nat_pick(d, phys):
    """One nature: speed-invested builds take the Speed nature (Jolly/Timid), bulky ones the power nature (Adamant/Modest)."""
    fast = ev_pick(d, 'Atk').endswith('Spe')
    return ('Jolly' if fast else 'Adamant') if phys else ('Timid' if fast else 'Modest')
def ev_pick(d, key):
    """The two EV stats: the attacking stat + Speed if it's naturally fast (base >= 85, same as the engine), else HP."""
    spe = _BASE_SPE.get(d.get('name') or '', _BASE_SPE.get(d.get('final') or d['species'], 0))
    return f"252 {key} / 252 {'Spe' if spe >= 85 else 'HP'}"

KEEP_STATUS = {'Swords Dance', 'Dragon Dance', 'Nasty Plot', 'Calm Mind', 'Bulk Up', 'Quiver Dance', 'Shell Smash', 'Glare', 'Spore',
               'Sleep Powder', 'Sing', 'Belly Drum', 'Yawn', 'Fake Out', 'Leech Seed', 'Trick Room', 'Tailwind', 'Recover', 'Roost',
               'Slack Off', 'Rage Powder', 'Follow Me', 'Agility', 'Coil', 'Work Up', 'Hone Claws'}
UTILITY_ATK = {'Fake Out', 'U-turn', 'Volt Switch', 'Flip Turn', 'Rapid Spin', 'Icy Wind', 'Electroweb', 'Snarl'}
RECOVERY = {'Slack Off', 'Recover', 'Roost', 'Synthesis', 'Moonlight', 'Morning Sun', 'Soft-Boiled', 'Milk Drink', 'Rest'}
def move_value(m, moves, phys, rec, ability):
    v = SX.MV.get(m) or {}
    if m in UTILITY_ATK: return 2
    if v.get('Category') in ('Physical', 'Special') and v['Category'] != ('Physical' if phys else 'Special'): return 0.5
    same = [SX.MV.get(o) for o in moves if o != m and SX.MV.get(o) and SX.MV[o].get('Type') == v.get('Type') and SX.MV[o]['Category'] != 'Status']
    if v.get('Category') != 'Status' and any(int(o.get('Strength') or 0) > int(v.get('Strength') or 0) for o in same): return 1.0
    if m in rec: return 3
    if v.get('Category') == 'Status':
        if m in RECOVERY and (ability or '').replace(' ', '').upper() == 'REGENERATOR': return 1.5
        return 2 if m in KEEP_STATUS else 0
    return 1 + int(v.get('Strength') or 0) / 1000

BOOSTER = {'FIRE': 'Charcoal', 'WATER': 'Mystic Water', 'GRASS': 'Miracle Seed', 'ELECTRIC': 'Magnet', 'ICE': 'Never-Melt Ice',
           'FIGHTING': 'Black Belt', 'POISON': 'Poison Barb', 'GROUND': 'Soft Sand', 'FLYING': 'Sharp Beak', 'PSYCHIC': 'Twisted Spoon',
           'BUG': 'Silver Powder', 'ROCK': 'Hard Stone', 'GHOST': 'Spell Tag', 'DRAGON': 'Dragon Fang', 'DARK': 'Black Glasses',
           'STEEL': 'Metal Coat', 'FAIRY': 'Fairy Feather', 'NORMAL': 'Silk Scarf'}
try:
    import current_box as _cbo
    import items_owned as _IO
    OWNED_ITEMS = _IO.owned(json.load(open(os.path.join(_TD, 'state.json'))))[1]
except Exception:
    OWNED_ITEMS = set()
def best_item(attacks, phys, ability=''):
    """23 Nov (Vincent): only items he has (held in his export): booster of the first attack whose booster he owns, else Sitrus."""
    for m in attacks:
        v = SX.MV.get(m) or {}
        if v.get('Category') in ('Physical', 'Special'):
            import items_owned as _IOb   # 25 Nov: the type after the ability (Pixilate Hyper Voice = Fairy Feather)
            b_ = BOOSTER.get(_IOb.atype((v.get('Type') or '').upper(), ability, 'Soundmove' in (v.get('DataFlags') or [])))
            if b_ and (not OWNED_ITEMS or b_ in OWNED_ITEMS): return b_
    return 'Sitrus Berry'
def plan_moves(have, target, phys, ability):
    """target attacks (+Protect) -> list of 'Teach X (replaces Y)' lines; free slots keep the best existing moves."""
    ks = [m for m in have if m in KEEP_STATUS and m not in RECOVERY and m not in target]   # never cut setup / Yawn / Fake Out ...
    keep = list(dict.fromkeys(list(target)[:max(1, 3 - len(ks))] + ks + ['Protect']))[:4]
    rest = sorted((m for m in have if m not in keep), key=lambda m: -move_value(m, have, phys, set(target), ability))
    while len(keep) < 4 and rest:
        keep.append(rest.pop(0))
    drop = sorted((m for m in have if m not in keep), key=lambda m: move_value(m, have, phys, set(target), ability))
    return [f'Teach {m}' + (f' (replaces {drop.pop(0)})' if drop else ' (replaces an empty slot)') for m in keep if m not in have]

# ---------------------------------------------------------------- 1b) relearner upgrades
UP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'upgrades_relearn.json')))
ORDER = [t[1] for t in TEAM]
up_cards, up_same, up_left, up_done = [], [], 0, []
up_names = set()
PROFILE = {}   # (species, export #, box) -> list of profile changes
NO_PROTECT = {'Lapras-Aevian'}   # agreed exceptions only: No Guard Sing + Dragon Dance + STAB Lapras
PROTECT_LIKE = {'Protect', 'Detect', "King's Shield", 'Spiky Shield', 'Baneful Bunker', 'Silk Trap', 'Obstruct', 'Burning Bulwark'}
for d in sorted((d for d in cur if d['box'] != 'Overflow' and d['species'] in UP),
                key=lambda d: (d['box'] != 'Party', ORDER.index(d['species']) if d['species'] in ORDER else 9, not UP[d['species']].get('big'), d['species'])):
    u = dict(UP[d['species']])
    if not (PROTECT_LIKE & set(u['moves'])) and d['species'] not in NO_PROTECT:   # standing rule: Protect is always the 4th move
        mv4 = list(u['moves'])
        i = max(j for j, m in enumerate(mv4) if m not in ('Swords Dance', 'Glare', 'Nasty Plot', 'Calm Mind', 'Dragon Dance', 'Bulk Up'))
        mv4[i] = 'Protect'; u['moves'] = mv4
    if sorted(u['moves']) == sorted(d['moves']) and not u.get('nature') and not u.get('ability') and d['box'] == 'Active' and 'later' not in u:
        if not u['why'].startswith(('Nothing', 'Already', 'Support')):
            up_done.append(d['species'])
        continue
    if set(u['moves']) == set(d['moves']) and 'Swords Dance' in u['moves'] + ['Swords Dance'] and u['why'].startswith(('Nothing', 'Already', 'Support')):
        up_same.append(d['species']); continue
    gaps = [m for m in u['moves'] if m not in d['moves']]
    natg = u.get('nature') and d.get('nature') != u['nature']
    abg = u.get('ability') and d.get('ability') != u['ability']
    done = not gaps and not natg and not abg
    up_left += 0 if done else 1
    if done or d['box'] == 'Party' or d['species'] in IDEAL:
        up_done.append(d['species']); continue
    gone = [m for m in d['moves'] if m not in u['moves']]
    mv = ''.join(f'<li class="{"new" if m in gaps else ""}">{E(m)}</li>' for m in u['moves'])
    extra = ''
    if natg: extra += f'<div class="chg2">Nature: {E(d.get("nature"))} → <b>{E(u["nature"])}</b> (mint)</div>'
    if abg: extra += f'<div class="chg2">Ability: {E(d.get("ability"))} → <b>{E(u["ability"])}</b> (Ability Capsule)</div>'
    if u.get('later'): extra += f'<div class="mnote">Later: {E(u["later"])}</div>'
    status = '<span class="ok">Done ✓</span>' if done else ('<span class="b big">big upgrade</span>' if u.get('big') else '<span class="b small">upgrade</span>')
    role = {t[1]: t[0].lower() for t in TEAM}.get(d['species'], '')
    up_names.add(d['species'])
    _fx = [f"Teach {m}" + (f" (replaces {o})" if o else ' (replaces an empty slot)') for m, o in zip(gaps, gone + [None] * len(gaps))]
    if natg: _fx.append(f"Nature: {d.get('nature')} → {u['nature']} (mint)")
    if abg: _fx.append(f"Ability: {d.get('ability')} → {u['ability']} (Ability Capsule)")
    if u.get('later'): _fx.append('Later: ' + u['later'])
    # v2.1 (29 Nov Vincent): locked-build party members get only level / evolve / teach-locked-move lines; no mints or EV changes
    # v8 (29 Nov Vincent): with freeze_active_builds, Party + Active mons also drop nitpick lines (keep only strictly-broken signals)
    _lb_moves = set(((_LOCKED_BUILDS.get((_ROWS.get(d['species']) or {}).get('name') or d['species']) or {}).get('moves') or []))
    # v8.3 (30 Nov Vincent): party / Active mons that pass _is_build_done auto-lock; new catches with 0 EVs still get fx lines
    if _is_locked_species(d['species']) or (d.get('box') in ('Party', 'Active') and _is_build_done(d)):
        _has_protect = any(m in (d.get('moves') or []) for m in ('Protect', 'Detect', 'Obstruct', 'King\'s Shield', 'Spiky Shield', 'Baneful Bunker', 'Silk Trap'))
        _zero_ev = sum((d.get('evs') or {}).values()) == 0
        _fx = [x for x in _fx if x.startswith(('Lv ', 'Evolve', 'De-evolve'))
               or (x.startswith('Teach ') and x.split('Teach ', 1)[1].split(' (')[0] in _lb_moves)
               or (not _has_protect and x.startswith('Teach Protect'))
               or (_zero_ev and x.startswith('EVs:'))]
    PROFILE.setdefault((d['species'], d['n'], d['box']), []).extend(_fx)
    up_cards.append(f'''<li class="mon up{" isparty" if d["box"] == "Party" else ""}"><div class="mtop"><strong>{E(d["species"])}</strong>{status}</div>
<div class="chips">{chips(d["types"] or "")}<span class="lv">Lv {d["level"]}</span>{'<span class="b party">Party</span>' if d["box"] == "Party" else ''}</div>
<ul class="mv">{mv}</ul>{('<div class="mnote">Out: ' + E(', '.join(gone)) + '</div>') if gone and not done else ''}{extra}
</li>''')
up_same += [d['species'] for d in cur if d['box'] != 'Overflow' and d['species'] not in UP and d['species'] not in up_same and d['score']]
up_same = sorted(set(up_same))
# ---------------------------------------------------------------- 1c) build fixes (Active): EVs, nature, ability, Protect
PHYS_NAT, SPEC_NAT = {'Adamant', 'Jolly', 'Brave'}, {'Modest', 'Timid', 'Quiet'}
fix_cards = []
# v8.3 (30 Nov Vincent): the top-level _FREEZE_ACTIVE / _is_build_done gates apply here too — this duplicate line is removed
for d in sorted((d for d in cur if d['box'] == 'Active' and d.get('score') is not None), key=lambda d: d['species']):
    _own = [SX.MV.get(m) for m in d['moves']]
    _p, _s = (sum(1 for v in _own if v and v['Category'] == c) for c in ('Physical', 'Special'))
    if _p == _s:   # tie / no attacks: fall back to the engine's recommended attacks
        atk = [SX.MV.get(m) for m in (d.get('attacks') or [])]
        _p, _s = (sum(1 for v in atk if v and v['Category'] == c) for c in ('Physical', 'Special'))
    phys = _p >= _s
    key, nats = ('Atk', PHYS_NAT) if phys else ('SpA', SPEC_NAT)
    want_nat = nat_pick(d, phys)
    fx = []
    # v2.1 (29 Nov Vincent): locked-build party members: skip all mint/EV/Ability lines (handled by state.locked_builds)
    # v8 (29 Nov Vincent): also skip nitpicks for everyone in Active when freeze_active_builds is on — only flag strictly-broken builds
    # v8.3 (30 Nov Vincent): a mon is 'locked' when it passes _is_build_done — only strictly-broken signals fire on it
    _locked_here = _is_locked_species(d['species']) or _is_build_done(d)
    _evs_now_total = sum((d.get('evs') or {}).values())
    _zero_ev = _evs_now_total == 0
    if (d.get('evs') or {}).get(key, 0) < 100 and (not _locked_here or _zero_ev):
        fx.append(f"EVs: {ev_pick(d, key)} (now {' / '.join(f'{v} {k}' for k, v in (d.get('evs') or {}).items() if v >= 100) or 'none'})")
    if d.get('nature') not in nats and not _locked_here:
        fx.append(f"Nature: {d.get('nature')} → {want_nat} (mint)")
    if d.get('capsule') and d['capsule'][0].replace(' ', '').lower() != (d.get('ability') or '').replace(' ', '').lower() and not _locked_here:
        fx.append(f"Ability: {d.get('ability')} → {d['capsule'][0]} (Ability Capsule)")
    _cc_species = _CUSTOM_CARDS.get(d['species'])
    _skip_protect = d['species'] in _CUSTOM_NP or (_cc_species and 'Protect' not in (_cc_species.get('moves') or []))
    if not (PROTECT_LIKE & set(d['moves'])) and d['species'] not in up_names and d['species'] not in NO_PROTECT and not _skip_protect:
        KEEP = {'Swords Dance', 'Dragon Dance', 'Nasty Plot', 'Calm Mind', 'Bulk Up', 'Quiver Dance', 'Shell Smash', 'Glare', 'Spore',
                'Sleep Powder', 'Sing', 'Belly Drum', 'Yawn', 'Fake Out', 'Leech Seed', 'Trick Room', 'Tailwind', 'Recover', 'Roost', 'Slack Off', 'Rage Powder', 'Follow Me'}
        rec = set(d.get('attacks') or [])
        RECOVERY = {'Slack Off', 'Recover', 'Roost', 'Synthesis', 'Moonlight', 'Morning Sun', 'Soft-Boiled', 'Milk Drink', 'Rest'}
        def _val(m):
            v = SX.MV.get(m) or {}
            if m in ('Fake Out', 'U-turn', 'Volt Switch', 'Flip Turn', 'Rapid Spin', 'Icy Wind', 'Electroweb', 'Snarl'):
                return 2   # utility attacks: their job isn't damage
            if v.get('Category') in ('Physical', 'Special') and v['Category'] != ('Physical' if phys else 'Special'):
                return 0.5   # attack that doesn't use this build's attacking stat (e.g. Knock Off on special Tangrowth)
            _same = [SX.MV.get(o) for o in d['moves'] if o != m and SX.MV.get(o) and SX.MV[o].get('Type') == v.get('Type') and SX.MV[o]['Category'] != 'Status']
            if v.get('Category') != 'Status' and any(int(o.get('Strength') or 0) > int(v.get('Strength') or 0) for o in _same):
                return 1.0   # weaker duplicate of another attack of the same type (Psyshock next to Psychic)
            if m in rec: return 3
            if v.get('Category') == 'Status':
                if m in RECOVERY and (d.get('ability') or '').replace(' ', '').upper() == 'REGENERATOR':
                    return 1.5   # Regenerator already heals a third on every switch
                return 2 if m in KEEP else 0
            return 1 + int(v.get('Strength') or 0) / 1000
        drop = min(d['moves'], key=_val) if d['moves'] else None
        fx.append(f'Teach Protect (replaces {drop})' if drop and len(d['moves']) >= 4 else 'Teach Protect (replaces an empty slot)')
    if fx:
        PROFILE.setdefault((d['species'], d['n'], d['box']), []).extend(fx)
        fix_cards.append(f'<li class="mon up"><div class="mtop"><strong>{E(d["species"])}</strong><span class="legend">Active #{d["n"]}</span></div>'
                         f'<ul class="chg">{"".join("<li>" + E(x) + "</li>" for x in fx)}</ul></li>')
promo_cards = []
for p in promo:
    nat = p['nature'].split(' ')[0]
    now = next((d for d in cur if d['species'] in (p['final'], p['owned']) and d['box'] != 'Overflow'), None)
    src = now or next((d for d in cur if d['n'] == p['n']), None)
    mvs = [m.split(' (Lv')[0] for m in p['moves']]
    if now and now['species'] == p['final'] and set(mvs) <= set(now['moves']) and now.get('nature') == nat and (now.get('ability') or '').replace('W. ', 'Water ') == p['ability']:
        continue
    have = set(src['moves']) if src else set()
    mv = ''.join(f'<li class="{"" if m in have else "new"}">{E(m)}</li>' for m in mvs)
    where = 'in Active, finish the build' if now else f'Overflow #{p["n"]}'
    abl = f'{E(p["ability"])}' + (' (Ability Capsule)' if p.get('capsule') else '')
    promo_cards.append(f'''<li class="mon up"><div class="mtop"><strong>{E(p["final"])}</strong><span class="b promote">promote · {E(p["tier"])} tier</span></div>
<div class="chips"><span class="lv">{E(where)} · Lv {src["level"] if src else "?"}{(" " + E(p["owned"])) if p["owned"] != p["final"] else ""}</span></div>
<div class="mnote"><b>{abl}</b> · {E(p["nature"])} · {E(p["evs_txt"])}</div>
<ul class="mv">{mv}</ul>
<div class="mnote">{E(p.get("level_note", ""))}</div><div class="mnote">{E(p.get("why", ""))}</div></li>''')

# ---------------------------------------------------------------- 2) tier list
FLAGS = {  # community / role notes (short)
    'Golisopod (Aevian Form)': ('', 'Forum: "THE MVP" of a V14 team'),
    'Lapras (Aevian Form)': ('', 'No Guard: Sing and Rock Slide never miss'),
    'Musharna (Aevian Form)': ('', 'Trick Room setter for Chapter 9 (forum pick)'),
    'Glalie (Aevian Form)': ('', 'Rock Head (no recoil) + Grassy Surge; forum: "don\'t sleep on it"'),
    'Electrode (Hisuian Form)': ('', 'Forum: "breaks the midgame", but only with its crest'),
    'Ampharos (Aevian Form)': ('', 'Forum: "Trick Room god" once crested (late game)'),
    'Sylveon': ('', 'Pixilate spread moves rated for doubles (Hyper Voice tutor needs 9 badges)'),
    'Whiscash': ('', 'Crest: no weaknesses, +20% Atk/SpA'),
    'Gholdengo': ('', 'Status-immune, spread Make It Rain'),
    'Rhyperior': ('', 'Best Fire answer in your boxes'),
    'Annihilape': ('', 'Fastest hard hitter you own'),
    'Leavanny (Aevian Form)': ('', 'Support: scores low alone, but Rage Powder is what lets Golisopod sweep'),
    'Tangrowth': ('', 'Rage Powder + Sleep Powder, Regenerator'),
    'Amoonguss': ('', 'Rage Powder + Spore-style support, Regenerator'),
    'Furret': ('', 'Crest: free Substitute on entry, Baton Pass'),
    'Meowstic': ('', 'Mega stone owned; Megas unlock in Chapter 12'),
    'Chandelure': ('', 'Mega stone owned; Megas unlock in Chapter 12'),
    'Crawdaunt': ('', 'Adaptability; rated for Trick Room teams'),
    'Donphan': ('', 'Strong alone, but doubles up on Rhyperior and Golisopod\'s Ground hits and weaknesses; makes the six weaker if swapped in'),
    'Azumarill': ('', 'Huge Power. Your best bench mon: basically ties Gholdengo in the six'),
    'Feraligatr': ('', 'Evolve Totodile first (next level-up). Crested Feraligatr is a forum favourite later'),
    'Froslass (Aevian Form)': ('', 'Adaptability; peaks once it gets Water Spout or Muddy Water (not available yet)'),
    'Throh': ('', 'Guts; Wide Guard support in doubles'),
    'Lunatone (Lunatone Dominant Fusion)': ('', 'Lunar Idol: Levitate + 1.5x Ice moves'),
    'Glaceon': ('', 'Speed control + Groudon answer'),
}
IN_SIX = {'Annihilape', 'Gholdengo', 'Rhyperior', 'Glaceon', 'Golisopod (Aevian Form)', 'Leavanny (Aevian Form)'}
TIERS = [('S', 0.60, 'Carries fights on its own'), ('A', 0.53, 'Strong all chapter'), ('B', 0.48, 'Good in several fights'),
         ('C', 0.40, 'Situational'), ('D', -9, 'Weak this chapter')]
seen, cards = set(), {t[0]: [] for t in TIERS}
for r in rows:
    if r['name'] in seen:
        continue
    seen.add(r['name'])
    tier = next(t for t, cut, _ in TIERS if r['score'] >= cut)
    flag, note = FLAGS.get(r['name'], ('', ''))
    best = ', '.join(SHORT[k] for k in r['best'][:2])
    badges = '<span class="b party">Party</span>' if disp(r['name']) in IDEAL else ''
    if r['where'] == 'New catch':
        note = ('New catch (Overflow box). ' + note).strip()
    where = ''
    cards[tier].append(f'''<li class="mon"><div class="mtop"><strong>{E(disp(r["name"]))}</strong><span class="num sc">{r["score"]:.2f}</span></div>
<div class="chips">{chips(r["types"])}<span class="lv">Lv {r["level"]}</span>{where}{badges}</div>
</li>''')
_tier = lambda t, desc: f'<div class="tier t{t}"><div class="tl"><b>{t}</b><span>{E(desc)}</span></div><ul class="tmons">{"".join(cards[t])}</ul></div>'
tier_html = ''.join(_tier(t, d) for t, _, d in TIERS if cards[t] and t in 'SAB')
_low = [(t, d) for t, _, d in TIERS if cards[t] and t in 'CD']
if _low:
    tier_html += (f'<details class="tierd"><summary>Show C and D tiers ({sum(len(cards[t]) for t, _ in _low)} Pokémon)</summary>'
                  + ''.join(_tier(t, d) for t, d in _low) + '</details>')

# ---------------------------------------------------------------- 3) to-do
TODO = []
if team_todo:
    TODO.append(('Team', team_todo))
import re as _re
promo_todo, promo_left = [], []
# 23 Nov: the old promotion list (promote_*.json, 8 Nov tiers) only counts when the LIVE tier (tier_all.json) is still S / A
try:
    _LT = {}
    for _r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'tier_all.json')))['rows']:
        if _r.get('owned_as'): _LT[_r['owned_as']] = max(_LT.get(_r['owned_as'], 'D'), _r['tier'], key=lambda t: 'DCBAS'.index(t))
    # v7: never filter out a promo whose evolved form has a custom_card (Alakazam, Farigiraf, Grimmsnarl, Malamar, Staraptor…)
    _EM_PREVIEW = (_ST.get('evo_merge') or {})
    _CC_PREVIEW = set((_ST.get('custom_cards') or {}).keys())
    def _keep(p):
        if _EM_PREVIEW.get(p.get('owned')) in _CC_PREVIEW: return True
        if p.get('final') in _CC_PREVIEW or p.get('owned') in _CC_PREVIEW: return True
        return _LT.get(p.get('owned'), _LT.get(p.get('final'), 'S')) in ('S', 'A')
    promo = [p for p in promo if _keep(p)]
except Exception:
    pass
_SKIP_PN = set(_ST.get('skip_promote_n') or [])
_CUSTOM_CARDS = (_ST.get('custom_cards') or {})
_EVO_MERGE = (_ST.get('evo_merge') or {})
# v2.1 (29 Nov Vincent): filter out any promo entry whose export # is on the skip list (e.g. #229 Magnemite)
promo = [p for p in promo if p.get('n') not in _SKIP_PN]
# v6 (29 Nov Vincent): dedupe pre-evo cards — if evo_merge maps X→Y, rewrite promo rows for X to use the Y custom build
for _p in promo:
    _pre = _p.get('owned') or _p.get('final')
    _evo = _EVO_MERGE.get(_pre)
    if not _evo: continue
    _p['final'] = _evo
    _cc = _CUSTOM_CARDS.get(_evo) or {}
    if _cc.get('moves'): _p['moves'] = list(_cc['moves'])
    if _cc.get('ability'): _p['ability'] = _cc['ability']
    if _cc.get('nature'): _p['nature'] = _cc['nature']
    if _cc.get('evs'): _p['evs_txt'] = _cc['evs']
    if _cc.get('item'): _p['item'] = _cc['item']
    if _cc.get('note'): _p['why'] = _cc['note']
# v4 (29 Nov Vincent): state.custom_cards OVERRIDES moves/ability/nature/evs/item on any matching promo entry (final or owned),
# preserving the promo slot (so no duplicate cards)
for _p in promo:
    _cc = _CUSTOM_CARDS.get(_p.get('final')) or _CUSTOM_CARDS.get(_p.get('owned'))
    if not _cc: continue
    if _cc.get('moves'): _p['moves'] = list(_cc['moves'])
    if _cc.get('ability'): _p['ability'] = _cc['ability']
    if _cc.get('nature'): _p['nature'] = _cc['nature']
    if _cc.get('evs'): _p['evs_txt'] = _cc['evs']
    if _cc.get('item'): _p['item'] = _cc['item']
    if _cc.get('note'): _p['why'] = _cc['note']
# v2.1: inject explicit promos for state.custom_cards entries that are not already present
_promo_species = {p.get('owned') for p in promo} | {p.get('final') for p in promo}
# v7 (29 Nov Vincent): also check EVO_MERGE pre-evos in cur so Alakazam / Farigiraf custom_cards promote their Kadabra / Girafarig
_PRE_FOR = {v: k for k, v in _EVO_MERGE.items()}  # evo → pre-evo (e.g. Alakazam → Kadabra)
# v8.1 (29 Nov Vincent): custom_cards inject is permanently disabled when freeze_active_builds is on.
# Party / Active builds come from the save export; only To-do cards fire for 0-EV / missing item / illegal moves.
for _sp, _cc in ([] if _FREEZE_ACTIVE else _CUSTOM_CARDS.items()):
    # v7.9 (29 Nov Vincent): force an inject for Farigiraf/Ribombee even when already in Active (the user wants the card)
    _force_inject = _sp in {'Farigiraf', 'Ribombee'}
    if _sp in _promo_species and not _force_inject: continue
    # v7.9: for force-inject species, prefer the pre-evo match in cur (so the card is '#96 Cutiefly → Ribombee' not '#331 Ribombee → Ribombee')
    _owned_sp = _sp
    _dmatch = None
    _boxes_ok = ('Overflow', 'Staging', 'Active', None, '')  # some exports lack an explicit box label
    if _force_inject:
        _pre = _PRE_FOR.get(_sp)
        if _pre:
            _dmatch = next((d for d in cur if d['species'] == _pre and d['box'] in _boxes_ok), None)
            if _dmatch: _owned_sp = _pre
    if not _dmatch:
        _dmatch = next((d for d in cur if d['species'] == _sp and d['box'] in _boxes_ok), None)
    if not _dmatch:
        _pre = _PRE_FOR.get(_sp)
        if _pre:
            _dmatch = next((d for d in cur if d['species'] == _pre and d['box'] in _boxes_ok), None)
            if _dmatch: _owned_sp = _pre
    if not _dmatch: continue
    # Ribombee / Farigiraf force: demote any duplicate Ribombee (e.g. #331) in Active / Overflow
    if _force_inject and _sp == 'Ribombee':
        for _d in cur:
            if _d['species'] == 'Ribombee' and _d['n'] != _dmatch['n'] and _d['box'] in ('Overflow', 'Active', 'Staging'):
                ACTIONS[_d['n']] = 'Move to Overflow'
    if _force_inject and _sp == 'Farigiraf':
        ACTIONS[_dmatch['n']] = 'Move to Active (evolve into Farigiraf)' if _owned_sp == 'Girafarig' else 'Move to Active'
    _mv = _cc.get('moves') or []
    _nat = _cc.get('nature') or 'Jolly'
    _item = _cc.get('item') or ''
    _ability = _cc.get('ability') or _dmatch.get('ability') or ''
    _evs = _cc.get('evs') or '252 Atk / 252 Spe / 4 HP'
    promo.append(dict(n=_dmatch['n'], owned=_owned_sp, final=_sp, ability=_ability, nature=_nat, evs_txt=_evs, moves=_mv, tier='A', why=_cc.get('note') or '', capsule=False, level_note=f"Lv {_dmatch.get('level') or ''} → {CAP}"))
for p in promo:
    nat = p['nature'].split(' ')[0]
    mv = [_re.sub(r' \(Lv \d+\)$', '', m) for m in p['moves']]
    now = next((d for d in cur if d['species'] in (p['final'], p['owned']) and d['box'] != 'Overflow'), None)
    if not now:
        promo_left.append(p)
        od = next((d for d in cur if d['box'] == 'Overflow' and d['species'] in (p['owned'], p['final'])), None)
        if od:
            _evo_how = ' (Link Heart)' if p['final'] in {'Alakazam', 'Machamp', 'Golem', 'Slowking', 'Gengar', 'Dusknoir', 'Electivire', 'Escavalier', 'Porygon2'} else ''
            _iss = ([f"Evolve into {p['final']}" + _evo_how] if p['final'] != od['species'] and not od['species'].startswith(p['final'] + ' ') else []) + verify_mon(dict(od, species=p['final']), p['ability'], nat, p['evs_txt'], od['item'], [(m, 0) for m in mv])
            _gone = [m for m in od['moves'] if m not in mv]
            _iss = [(x + f' (replaces {_gone.pop(0)})') if x.startswith('Teach ') and _gone else x for x in _iss]
            if _iss: PROFILE.setdefault((p['final'], od['n'], 'Overflow → Active'), []).extend(_iss)
            ACTIONS[od['n']] = f"Move to Active{(' (evolve into ' + p['final'] + ')') if p['final'] != od['species'] else ''}: {p['ability']}, {nat}, {p['evs_txt']}, {' / '.join(mv)}"
        promo_todo.append((f"#{p['n']} {p['owned']}{(' → evolve to ' + p['final']) if p['final'] != p['owned'] else ''} ({p['tier']} tier): move to the Active box. Build in section 02.", 'mid'))
        continue
    gaps = []
    if now['species'] != p['final']:
        gaps.append(f"evolve to {p['final']}")
    if now.get('nature') != nat:
        gaps.append(f"nature {now.get('nature')} → {nat} (mint)")
    if (now.get('ability') or '').replace('W. ', 'Water ') != p['ability']:
        gaps.append(f"ability {now.get('ability')} → {p['ability']}")
    for m, full in zip(mv, p['moves']):
        if m not in now['moves']:
            gaps.append(f"learn {full}")
    if gaps:
        PROFILE.setdefault((now['species'], now['n'], now['box']), []).extend(g[0].upper() + g[1:] for g in gaps)
        promo_todo.append((f"{p['final']} (Active box): " + '; '.join(gaps) + '.', 'low'))
if promo_todo:
    TODO.append(('New catches', promo_todo))

CUTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'cuts.json')))
cut_todo = []
# 23 Nov (Vincent: 'why would Amoonguss be Overflow if it's A tier'): the hand list cuts.json (7 Nov) is retired. Active keeps every
# S / A / B Pokémon (the Planner's pool) and the current six; only C / D tier Active mons move out, by the LIVE tier (tier_all.json)
try:
    _TT = {}
    for _r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'tier_all.json')))['rows']:
        if _r.get('owned_as'): _TT[_r['owned_as']] = max(_TT.get(_r['owned_as'], 'D'), _r['tier'], key=lambda t: 'DCBAS'.index(t))
except Exception:
    _TT = {}
_SIX = set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'state.json'))).get('team') or [])
_ST = json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'state.json')))
_KEEP = set(_ST.get('active_keep') or [])
_PROTECT = set(_ST.get('protect_active_kinds') or [])   # 29 Nov: never demote Aevians or crest holders
try:
    _ROWS = {r['owned_as']: r for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'tier_all.json')))['rows'] if r.get('owned_as')}
except Exception: _ROWS = {}
try:
    _ST = json.load(open(os.path.join(TEAMD if 'TEAMD' in dir() else os.path.dirname(os.path.abspath(F9N)), 'state.json')))
except Exception:
    _ST = {}
_OVF_FORCE = set((_ST.get('overflow_force') or []))
_BUILD_FOR = set((_ST.get('build_cards_for') or []))
_LOCKED = set((_ST.get('locked_core') or []))
_LOCKED_BUILDS = (_ST.get('locked_builds') or {})
_BLOCKLIST = set((_ST.get('blocklist') or []))
# v2.1 (Vincent): the locked builds are the truth — never offer To do edits that conflict with them
def _locked_match(name):
    lb = _LOCKED_BUILDS.get(name) or {}
    return lb
def _protected(sp, item=''):
    r = _ROWS.get(sp) or {}
    nm = r.get('name') or sp
    if nm in _OVF_FORCE or sp in _OVF_FORCE: return False  # v2.1 verbatim demote
    if sp in _KEEP: return True
    if nm in _KEEP: return True
    if r.get('kind') in _PROTECT: return True
    if (item or '').endswith('Crest') or (r.get('item') or '').endswith('Crest') or 'Aevian' in nm or 'Hisui' in nm or 'Alola' in nm or 'Galar' in nm or 'Paldea' in nm: return True
    return False
# v8.1 (29 Nov Vincent): with freeze_active_builds, box-move auto-evict / auto-promote logic is permanently disabled.
# Party + Active + Overflow stay exactly as the save export has them; only explicit state.force_actions / blocklist fire.
if not _FREEZE_ACTIVE:
    for d in cur:
        _nm = (_ROWS.get(d['species']) or {}).get('name') or d['species']
        if d['box'] in ('Active', 'Staging') and (_nm in _BLOCKLIST or d['species'] in _BLOCKLIST) and d['n'] not in ACTIONS:
            cut_todo.append((f"{d['species']} (#{d['n']}): move to Overflow (v2.1 blocklist)", 'mid'))
            ACTIONS[d['n']] = 'Move to Overflow'
        if d['box'] in ('Active', 'Staging') and (_nm in _OVF_FORCE or d['species'] in _OVF_FORCE) and d['n'] not in ACTIONS:
            cut_todo.append((f"{d['species']} (#{d['n']}): move to Overflow (v2.1 demote)", 'mid'))
            ACTIONS[d['n']] = 'Move to Overflow'
        if d['box'] == 'Active' and _TT.get(d['species']) in ('C', 'D') and d['n'] not in ACTIONS and not any(disp(x) == d['species'] for x in _SIX) and not _protected(d['species'], d.get('item')):
            cut_todo.append((f"{d['species']} (#{d['n']}): move to Overflow ({_TT[d['species']]} tier)", 'mid'))
            ACTIONS[d['n']] = 'Move to Overflow'
    for d in cur:
        if d['box'] == 'Active' and d['species'] in party and d['species'] in IDEAL and d['n'] not in ACTIONS:
            cut_todo.append((f"{d['species']} (#{d['n']}): move to Overflow. It's a second copy of the one in your party.", 'mid'))
            ACTIONS[d['n']] = 'Move to Overflow (duplicate)'
try:
    _FIN = {_r['owned_as']: _r['name'] for _r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'tier_all.json')))['rows'] if _r.get('owned_as') and _r.get('kind') != 'crest'}
except Exception:
    _FIN = {}
_inpool = {_FIN.get(d['species'], d['species']) for d in cur if d['box'] in ('Party', 'Active')}
if not _FREEZE_ACTIVE:
    for d in cur:
        f_ = _FIN.get(d['species'], d['species'])
        if d['box'] == 'Overflow' and _TT.get(d['species']) in ('S', 'A') and f_ not in _inpool and d['n'] not in ACTIONS:
            ACTIONS[d['n']] = 'Move to Active'; _inpool.add(f_)
            cut_todo.append((f"{d['species']} (#{d['n']}): move to Active ({_TT[d['species']]} tier)", 'mid'))
for sp, why in {}.items():   # 23 Nov: cuts.json 'maybe' retired too
    hits = [d for d in cur if d['box'] == 'Active' and d['species'] == sp]
    if hits:
        cut_todo.append((f"{sp} (#{hits[0]['n']}): your call. {why}", 'low'))
        ACTIONS[hits[0]['n']] = 'Your call: Overflow'
# boss specialists stay in Active whatever their overall score
# (only while that fight is still ahead; once beaten they get the normal Active-bar verdict)
_SPEC_ALL = {'Ludicolo': 'kyogre', 'Heliolisk': 'kyogre', 'Electivire': 'kyogre', 'Boltund': 'kyogre', 'Togedemaru': 'kyogre',
             'Exeggutor': 'groudon', 'Glaceon': 'groudon', 'Camerupt': 'groudon'}
_DONE = set(filter(None, os.environ.get('DONE', '').split(',')))
SPECIALISTS = {k: v.title() for k, v in _SPEC_ALL.items() if v not in _DONE}
SPECIALISTS = {k: 'boss specialist: ' + v for k, v in SPECIALISTS.items()}
SPECIALISTS['Meowscarada'] = 'your starter'
# 22 Nov: Ceruledge removed (Malicious Armor not obtainable at Ch9: de-evolve to Charcadet)
# staging box: every mon gets a verdict (Active needs A tier on its own and a species not already in Party/Active)
_have = {d['final'] for d in cur if d['box'] in ('Party', 'Active')}
_to_act, _to_ovf = [], []
if _FREEZE_ACTIVE:
    # v8.1: Staging-box auto-promote disabled — Active roster stays exactly as the save export has it
    cur_iter_for_staging = []
else:
    cur_iter_for_staging = cur
for d in cur_iter_for_staging:
    if d['box'] != 'Staging':
        continue
    spec = d['species'] in SPECIALISTS
    # v2.1 blocklist: never promote
    _nm2 = (_ROWS.get(d['species']) or {}).get('name') or d['species']
    if _nm2 in _BLOCKLIST or d['species'] in _BLOCKLIST or _nm2 in _OVF_FORCE or d['species'] in _OVF_FORCE:
        spec = False
    # v2.1 (29 Nov Vincent): skip-promote list by export # (e.g. #229 Magnemite)
    if d['n'] in set(_ST.get('skip_promote_n') or []):
        spec = False
        ACTIONS[d['n']] = 'Move to Overflow'
        _to_ovf.append(f"{d['species']} (#{d['n']})"); continue
    # v2.1 (29 Nov Vincent): dedup Inkay / etc. — keep the first, demote the rest
    if d['n'] in set(_ST.get('dedup_overflow_n') or []):
        spec = False
        ACTIONS[d['n']] = 'Move to Overflow'
        _to_ovf.append(f"{d['species']} (#{d['n']})"); continue
    ok = spec or (d['score'] is not None and d['score'] >= 0.53 and d['final'] not in _have and _nm2 not in _BLOCKLIST and _nm2 not in _OVF_FORCE)
    ACTIONS[d['n']] = ('Move to Active (' + SPECIALISTS[d['species']] + ')') if spec else ('Move to Active' if ok else 'Move to Overflow')
    if ok and d.get('attacks'):
        _atk = list(d['attacks'])[:3] + ['Protect']
        _ph = sum(1 for m in _atk if (SX.MV.get(m) or {}).get('Category') == 'Physical') >= sum(1 for m in _atk if (SX.MV.get(m) or {}).get('Category') == 'Special')
        _key, _nats = ('Atk', {'Adamant', 'Jolly', 'Brave'}) if _ph else ('SpA', {'Modest', 'Timid', 'Quiet'})
        _nat = nat_pick(d, _ph)
        _iss = []
        if d['final'] != d['species'] and not d['species'].startswith(d['final'] + ' '): _iss.append(f"Evolve into {d['final']}" + (f" ({d['evolve']})" if d.get('evolve') else ''))
        if (d.get('evs') or {}).get(_key, 0) < 100: _iss.append(f"EVs: {ev_pick(d, _key)} (now {' / '.join(f'{v} {k}' for k, v in (d.get('evs') or {}).items() if v >= 100) or 'none'})")
        if d.get('nature') not in _nats: _iss.append(f"Nature: {d.get('nature')} → {_nat} (mint)")
        if d.get('capsule') and d['capsule'][0].replace(' ', '').lower() != (d.get('ability') or '').replace(' ', '').lower():
            _iss.append(f"Ability: {d.get('ability')} → {d['capsule'][0]} (Ability Capsule)")
        # v8.1 (29 Nov Vincent): level-up lines disabled permanently
        _tb = next((t for t in TEAM if t[1] == d['final']), None)   # a team species: its build follows the team set
        _itm = _tb[6] if _tb else best_item([m for m in list(d['attacks'])[:3]], _ph, ((d.get('capsule') or [None])[0] or d.get('ability') or ''))
        if _itm and (d.get('item') or '') != _itm: _iss.append(f"Item: {d.get('item') or 'none'} → {_itm}")
        _tgt = [m for m, _ in _tb[7] if m != 'Protect'] if _tb else list(d['attacks'])[:3]
        _iss += plan_moves(d['moves'], _tgt, _ph, d.get('ability'))
        if _iss: PROFILE.setdefault((d['final'], d['n'], 'Staging → Active'), []).extend(_iss)
    (_to_act if ok else _to_ovf).append(f"{d['species']} (#{d['n']})")
if _to_act:
    cut_todo.insert(0, ('Staging → Active: ' + ', '.join(_to_act), 'high'))
if _to_ovf:
    cut_todo.insert(0, ('Staging → Overflow: ' + ', '.join(_to_ovf), 'mid'))
if cut_todo:
    _mv = [t for t, pr in cut_todo if t.endswith('move to Overflow')]
    _other = [(t, pr) for t, pr in cut_todo if not t.endswith('move to Overflow')]
    if _mv:
        _other.insert(0, ('Move to Overflow: ' + ', '.join(t.replace(': move to Overflow', '') for t in _mv), 'mid'))
    TODO.append(('Box cleanup', _other))
todo_html = ''
k = 0
for group, items in TODO:
    lis = ''
    for text, pri in items:
        k += 1
        tid = 'todo-' + hashlib.md5(text.encode()).hexdigest()[:8]
        lis += (f'<li class="p-{pri}"><input type="checkbox" id="{tid}"><label for="{tid}">{E(text)}</label>'
                f'<span class="pri">{ {"high": "Priority", "mid": "Soon", "low": "Optional", "done": "Done"}[pri] }</span></li>')
    todo_html += f'<div class="tgroup"><h3>{E(group)}</h3><ul class="todo">{lis}</ul></div>'

# ---------------------------------------------------------------- 3b) PROFILE FIXES: one card per Pokémon (replaces the grouped list)
# Box moves (into/out of party, staging, cuts) live in the Boxes tab only (green = move in, red = move out).
_BOXMOVE = ('Put ', 'After ', 'Move ')
_cards = []   # (sort key, species, where, [changes])
for role, name, *_ in TEAM:
    pd = party.get(name)
    ch = [c for c in TEAM_CHANGES.get(name, []) if not c.startswith(_BOXMOVE)]
    if CF and name in CF_NAMES: ch = []
    key = (pd['species'], pd['n'], pd['box']) if pd else TEAM_SRC.get(name)
    if key and key in PROFILE:   # merge relearner / build-fix lines, skipping ones the team build already says
        _spec = next(t for t in TEAM if t[1] == name)   # the team build wins over generic box suggestions
        ch += [x for x in PROFILE.pop(key) if x not in ch and not (x.startswith('Teach ') and x.split(' (')[0] in {c.split(' (')[0] for c in ch})
               and not x.startswith(('Ability:', 'Nature:', 'EVs:'))]
    where = f"Party #{pd['n']}" if pd else (f"{key[2]} #{key[1]} → party" if key else 'main six')
    if ch: _cards.append((0, name, where, ch))
if CF:
    for nm_, (dd, iss) in CF_ISSUES.items():
        _gen = []
        for k2 in [k for k in PROFILE if k[1] == dd['n']]:   # any generic card for the same export entry: the lineup build wins
            _gen += PROFILE.pop(k2)
        extra = [x for x in _gen if x.startswith('Evolve') and not any(i.startswith('Evolve') for i in iss)]
        if iss or extra: _cards.append((-1, nm_, f"{CF['title']} lineup · {dd['box']} #{dd['n']}", iss + extra))
for (sp, n, box), ch in sorted(PROFILE.items(), key=lambda kv: (kv[0][2] != 'Party', kv[0][0])):
    if box == 'Party' and sp not in (CF_NAMES if CF else IDEAL): continue   # leaving the party
    if CF and box == 'Active': continue   # fight mode: only the lineup and staging verdicts, no generic Active-box rebuilds
    if str(ACTIONS.get(n, '')).startswith('Move to Overflow'): continue   # no build card for a mon going to Overflow
    # v2.1 (28 Nov Vincent): no auto-build cards for Active/Overflow unless named in state.build_cards_for
    if box in ('Active', 'Overflow') and _BUILD_FOR and sp not in _BUILD_FOR and disp(sp) not in _BUILD_FOR: continue
    if box in ('Active', 'Overflow') and not _BUILD_FOR and sp not in _LOCKED and disp(sp) not in _LOCKED: continue
    # v2.1 (29 Nov Vincent): the locked build IS the target — only keep lines that advance it (Level up, Evolve, De-evolve, teach a locked-build move)
    lb = _LOCKED_BUILDS.get(sp) or _LOCKED_BUILDS.get(disp(sp)) or {}
    if lb and box == 'Party':
        _ok = []
        for x in ch:
            if x.startswith(('Lv ', 'Evolve ', 'De-evolve')): _ok.append(x); continue
            if x.startswith('Teach '):
                mv = x.split('Teach ', 1)[1].split(' (')[0].split(',')[0].strip()
                if mv in (lb.get('moves') or []): _ok.append(x)
        ch = _ok
    # v2.1 blocklist: never offer a build card
    if sp in _BLOCKLIST or disp(sp) in _BLOCKLIST: continue
    if ch: _cards.append((1 if box == 'Party' else 2, sp, f'{box} #{n}', ch))
# 23 Nov: never two cards for one Pokemon (a team card "Active #N -> party" + a generic Active #N card): merge into the first
_seen = {}
for c in sorted(_cards, key=lambda c: c[0]):
    nm_ = disp(c[1]) if c[1] else c[1]
    if nm_ in _seen:
        _hasT = any(y.startswith('Teach') for y in _seen[nm_][3])   # the first card's build wins: no second set of Teach lines
        _seen[nm_][3].extend(x for x in c[3] if x not in _seen[nm_][3] and not x.startswith(('Ability:', 'Nature:', 'EVs:')) and not (_hasT and x.startswith('Teach')))
    else:
        _seen[nm_] = (c[0], c[1], c[2], list(c[3]))
_cards = list(_seen.values())
# v7.9 (29 Nov Vincent): force Farigiraf card for #475 Girafarig if not already generated
# v8.1 (29 Nov Vincent): disabled permanently under freeze_active_builds — the save export is authoritative
_gira = None if _FREEZE_ACTIVE else next((d for d in cur if d['n'] == 475 and d['species'] == 'Girafarig'), None)
if _gira and not any(c[1] == 'Farigiraf' for c in _cards):
    _cc_fg = _CUSTOM_CARDS.get('Farigiraf') or {}
    _fg_lines = ['Evolve into Farigiraf (level up knowing Twin Beam)',
                 f"Ability: {_gira.get('ability') or 'Early Bird'} → {_cc_fg.get('ability','Armor Tail')} (Ability Capsule)",
                 f"Nature: {_gira.get('nature') or 'Bashful'} → {_cc_fg.get('nature','Bold')} (mint)",
                 f"EVs: {_cc_fg.get('evs','252 HP / 252 Def / 4 SpD')}",
                 f"Item: {_cc_fg.get('item','Sitrus Berry')}"] + \
                [f"Teach {m} (replaces an empty slot)" for m in _cc_fg.get('moves', ['Twin Beam','Hyper Voice','Baton Pass','Protect'])]
    _cards.append((2, 'Farigiraf', f'Overflow → Active #{_gira["n"]} Girafarig', _fg_lines))
# v7.9 (29 Nov Vincent): dedupe pre-evo + evo cards — if evo_merge maps X→Y, drop the X card when Y also appears
_EM_DEDUP = (_ST.get('evo_merge') or {})
_evo_targets = {v for v in _EM_DEDUP.values()}
_keep_cards = []
for c in _cards:
    nm_c = disp(c[1]) if c[1] else c[1]
    _mapped = _EM_DEDUP.get(nm_c) or _EM_DEDUP.get(c[1])
    if _mapped and any((disp(c2[1]) == _mapped or c2[1] == _mapped) for c2 in _cards): continue
    _keep_cards.append(c)
_cards = _keep_cards
# 22 Nov (Vincent): Pokémon he can't have yet at his story point -> de-evolve card (scripts/team/legality.py)
# v8.2 (29 Nov Vincent): with freeze_active_builds, the save export is authoritative — skip de-evolve cards entirely
_LEG = [] if _FREEZE_ACTIVE else (json.load(open('team/legality.json')).get('devolve', []) if os.path.exists('team/legality.json') else [])
_devn = {d['dump'] for d in _LEG}
_cards = [c for c in _cards if not any(('#' + str(n)) == c[2].split(' ')[-1] for n in _devn)]
_dv = {}
for d in _LEG:   # one card per species (two Golem -> one card, both box numbers)
    bx = next((x['box'] for x in cur if x['n'] == d['dump']), '')
    _dv.setdefault(d['name'], [d, []])[1].append(f"{bx} #{d['dump']}")
for nm_, (d, locs) in _dv.items():
    to = d['to_name'].replace(' (Aevian Form)', '-Aevian')
    _cards.append((-2, nm_, ', '.join(locs), [f"De-evolve: into {to}" + (f" (all {len(locs)})" if len(locs) > 1 else ''), f"Why: {d['why']}"]))
for d in ([] if _FREEZE_ACTIVE else (json.load(open('team/legality.json')).get('bad_items', []) if os.path.exists('team/legality.json') else [])):
    bx = next((x['box'] for x in cur if x['n'] == d['dump']), '')
    _cards.append((-2, d['name'], f"{bx} #{d['dump']}", [f"Item: remove {d['item']}", f"Why: {d['why']}, not obtainable yet"]))
_cards.sort(key=lambda c: (c[0], c[1]))
# v7.8 (29 Nov Vincent): split To do into 1) Active Team (Must Do) and 2) Non-Active / Box Prep (Optional)
_PARTY_SET = set((_ST.get('build_done') or [])) | set((_ST.get('locked_core') or [])) | set((_ST.get('party_order') or []))
_PARTY_ALIASES = {'Arcanine-Hisui','Ninetales-Alola','Toxtricity-Aevian','Furret','Meowscarada','Talonflame'}
def _is_party(nm_):
    return nm_ in _PARTY_SET or nm_ in _PARTY_ALIASES or disp(nm_) in _PARTY_SET
_grp_party, _grp_box = [], []
for item in _cards:
    # v8.2 (29 Nov Vincent): skip cards with no actionable change lines so Step 1 shows '0 cards' when every party member is Build done ✓
    if not (item[3] or []): continue
    (_grp_party if _is_party(item[1]) else _grp_box).append(item)
def _render_todo(items):
    out = ''
    for _, name, where, ch in items:
        lis = ''
        for text in ch:
            tid = 'todo-' + hashlib.md5((name + text).encode()).hexdigest()[:8]
            lis += f'<li class="p-mid"><input type="checkbox" id="{tid}"><label for="{tid}">{E(text)}</label></li>'
        out += f'<div class="tgroup pcard"><h3>{E(name)} <span class="legend">{E(where)}</span></h3><ul class="todo">{lis}</ul></div>'
    return out
todo_html = ''
if _grp_party:
    todo_html += '<h3 class="tsplit">1) Active Team (Main 6 — Must Do)</h3>' + _render_todo(_grp_party)
if _grp_box:
    todo_html += '<h3 class="tsplit">2) Non-Active / Box Prep (Optional Between Chapters)</h3>' + _render_todo(_grp_box)
    _lh = _ST.get('link_heart_note') or ''
    if _lh:
        todo_html += f'<details class="tgroup pcard tgroup-note"><summary><h3 style="display:inline">Link Heart &amp; Purified Shadow audit</h3></summary><p class="p-mid">{E(_lh)}</p></details>'
N_PROFILE = len(_cards)

# ---------------------------------------------------------------- 4) hidden metadata
meta = {
    'generated': '2026-11-05', 'trainer': 'Vincent', 'level_cap': CAP, 'badges': 8 if CAP >= 60 else 7, 'difficulty': 'Classic (walkthrough sets)',
    'move_rules': 'level-up <= 55, Egg, Chapter 1-7 TMs (71), tutors at 7 badges (Luck\'s Tent tiers 0/3/5/7, Wispy Shop, Kakori Beach), known moves; no Relearner, no Life Orb, no Megas, no Chapter 8 pickups',
    'readiness': {'one_shot': R_KO, 'one_shot_first': R_FAST, 'of': R_TOT, 'risk': R_RISK},
    'promote': promo,
    'scores': {'overall': [fn['score_current'], fn['score_best']], 'singles': [fs['score_current'], fs['score_best']],
               'doubles': [fd['score_current'], fd['score_best']]},
    'goli_swords_dance_ohko': {'no_boost': 51, 'after_sd': 60, 'of': 68},
    'battles': [{'key': p['key'], 'label': p['label'], 'field': p['field'], 'format': p['format'], 'notes': p['notes'],
                 'score_current': p['score_current'], 'score_new': p['score_best'], 'engine_leads': p['leads'],
                 'foes': [{'name': f['foe'], 'lvl': f['lvl'], 'types': f['types'], 'ability': f['ability'], 'item': f['item'],
                           'moves': f['moves'], 'best_answer': f['answer'], 'answer_move': f['answer_move'],
                           'answer_dmg_pct': f['answer_dmg'], 'threat_to': f['threat_to'], 'threat_move': f['threat_move'],
                           'threat_dmg_pct': f['threat_dmg']} for f in p['foes']]} for p in fn['plans']],
    'tier_inputs': [{'name': r['name'], 'where': r['where'], 'level': r['level'], 'score': r['score'], 'solo': r['solo'],
                     'attacks': r['attacks'], 'ability': r['ability']} for r in rows],
    'sources': ['https://bigjra.github.io/rejuvenation/', 'https://rejuvenation.wiki.gg/',
                'https://www.rebornevo.com/forums/topic/80802-list-your-endgame-v14-team-that-wasnt-made-just-to-cheese-v14-spoilers/',
                'https://www.rebornevo.com/forums/topic/66111-best-aevian-pokemon/',
                'https://www.rebornevo.com/forums/topic/66727-listing-of-pokemon-i-found-especially-strong-for-end-game/'],
}
meta_json = json.dumps(meta, ensure_ascii=False).replace('</', '<\\/')

page = f'''<title>Chapter {CHAPTER} Guide</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Layout: one-screen-at-a-time trainer sheet: team table, tier board, checklist. */
:root {{
  --bg: #f3f5f6; --panel: #ffffff; --ink: #142026; --muted: #5a6a72; --line: #d7dfe3;
  --accent: #0e7c86; --accent-soft: #dff1f2; --good: #1f7a3d; --good-soft: #e1f3e6; --warn: #9a6200; --warn-soft: #fbefd9;
  --bad: #b3261e; --bad-soft: #fbe3e1;
  --tS: #c0392b; --tA: #d9822b; --tB: #c9a227; --tC: #5b8c5a; --tD: #6b7b84;
  --display: "Chakra Petch", "Arial Narrow", system-ui, sans-serif;
  --body: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, Menlo, monospace;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #0f171b; --panel: #162127; --ink: #e5eef1; --muted: #93a6ae; --line: #26363e;
  --accent: #4cc3cc; --accent-soft: #12343a; --good: #6fd08f; --good-soft: #143222; --warn: #f0b85a; --warn-soft: #3a2c12;
  --bad: #ff8a80; --bad-soft: #3d1a18; --tS: #ff7b6b; --tA: #f5a55a; --tB: #e6c65a; --tC: #8cc48a; --tD: #9aaab2; color-scheme: dark }} }}
:root[data-theme="dark"] {{
  --bg: #0f171b; --panel: #162127; --ink: #e5eef1; --muted: #93a6ae; --line: #26363e;
  --accent: #4cc3cc; --accent-soft: #12343a; --good: #6fd08f; --good-soft: #143222; --warn: #f0b85a; --warn-soft: #3a2c12;
  --bad: #ff8a80; --bad-soft: #3d1a18; --tS: #ff7b6b; --tA: #f5a55a; --tB: #e6c65a; --tC: #8cc48a; --tD: #9aaab2; color-scheme: dark }}
* {{ box-sizing: border-box }}
body {{ background: var(--bg); color: var(--ink); font: 14.5px/1.5 var(--body); margin: 0 }}
.wrap {{ max-width: 1180px; margin: 0 auto; padding-block: 28px 56px;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); display: grid; gap: 36px }}
h1, h2, h3 {{ font-family: var(--display); margin: 0; text-wrap: balance }}
h1 {{ font-size: clamp(26px, 4.4vw, 38px); line-height: 1.05 }}
h2 {{ font-size: 22px; display: flex; gap: 10px; align-items: baseline; flex-wrap: wrap }}
h2 .n {{ font: 600 13px var(--mono); color: var(--accent) }}
h2 .tag {{ font: 500 12px var(--mono); color: var(--muted); letter-spacing: .06em; text-transform: uppercase }}
h3 {{ font-size: 16px }}
p {{ margin: 0; max-width: 75ch }}
a {{ color: var(--accent) }}
.num {{ font-family: var(--mono); font-variant-numeric: tabular-nums }}
.legend {{ font-size: 13px; color: var(--muted) }}
section {{ display: grid; gap: 14px; min-width: 0 }}
header.mast {{ display: grid; gap: 10px; border-bottom: 2px solid var(--ink); padding-bottom: 18px }}
.eyebrow {{ font: 500 12px var(--mono); letter-spacing: .12em; text-transform: uppercase; color: var(--accent) }}
.facts {{ display: flex; flex-wrap: wrap; gap: 6px 18px; font: 13px var(--mono); color: var(--muted) }}
.facts b {{ color: var(--ink); font-weight: 500 }}
.panel {{ background: var(--panel); border: 1px solid var(--line); border-radius: 10px; min-width: 0 }}
.tablewrap {{ overflow-x: auto }}
table {{ border-collapse: collapse; width: 100% }}
th, td {{ text-align: left; padding: 10px; border-bottom: 1px solid var(--line); vertical-align: top }}
thead th {{ font: 500 11px var(--mono); letter-spacing: .08em; text-transform: uppercase; color: var(--muted); white-space: nowrap }}
tbody tr:last-child td {{ border-bottom: 0 }}
.team td {{ font-size: 13.5px }}
@media (max-width: 680px) {{
  .team thead {{ display: none }}
  .team, .team tbody, .team tr, .team td {{ display: block; width: 100% }}
  .team tr {{ border-bottom: 1px solid var(--line); padding: 8px 12px 10px }}
  .team td {{ border: 0 !important; padding: 2px 0 !important }}
  .team td.role {{ font-size: 12px; letter-spacing: .08em; padding: 10px 0 0 !important; border-top: 2px solid var(--line) !important }}
  .team td.tm-name {{ padding-top: 6px !important }}
  .team td[data-l] {{ display: grid; grid-template-columns: 64px 1fr; gap: 8px; align-items: start }}
  .team td[data-l]::before {{ content: attr(data-l); font: 500 11px var(--mono); color: var(--muted); text-transform: uppercase; padding-top: 2px }}
  .team td[data-l] > .legend, .team td[data-l] > *:not(:first-child) {{ grid-column: 2 }}
  .team .evl, .team ul.mv {{ margin: 0 }}
  .team ul.mv {{ display: flex; flex-wrap: wrap; gap: 2px 10px }}
}}
.role {{ font: 700 13px var(--display); letter-spacing: .06em; text-transform: uppercase; border-right: 1px solid var(--line); width: 74px }}
.lvl {{ border-left: 4px solid var(--warn) }} .role-lead {{ color: var(--accent) }} .role-mid {{ color: var(--warn) }} .role-closer {{ color: var(--good) }}
.job {{ color: var(--muted); font-size: 12.5px; margin-top: 4px; max-width: 30ch }}
.evs {{ font-family: var(--mono); font-size: 12px; white-space: nowrap }}
.evl {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 3px; white-space: nowrap; font-size: 13px }}
.evl b {{ font-weight: 600; display: inline-block; min-width: 2.2em }}
.chips {{ display: flex; gap: 4px; flex-wrap: wrap; align-items: center; margin-top: 4px }}
.type {{ font: 600 10px var(--mono); letter-spacing: .05em; text-transform: uppercase; padding: 2px 6px; border-radius: 3px }}
.mv {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 3px; min-width: 120px }}
.mv li.new {{ color: var(--warn); font-weight: 600 }} .mv li.new::after {{ content: " · new"; font: 500 10px var(--mono); text-transform: uppercase }}
.mv li.soon {{ color: var(--accent); font-weight: 600 }} .mv li.soon::after {{ content: " · Lv 54"; font: 500 10px var(--mono); text-transform: uppercase }}
.chg {{ margin: 0; padding-left: 16px; color: var(--warn); font-size: 13px; display: grid; gap: 3px; min-width: 170px }}
.ok {{ color: var(--good); font: 500 12px var(--mono) }}
.plan {{ display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: 16px }}
.plan .panel {{ padding: 16px 18px; display: grid; gap: 8px; align-content: start }}
.plan ul {{ margin: 0; padding-left: 18px; display: grid; gap: 6px; font-size: 13.5px }}
.scores {{ display: grid; gap: 8px }}
.score {{ display: grid; grid-template-columns: 1fr auto 44px; gap: 10px; align-items: baseline; font-size: 13.5px }}
.score i {{ font-style: normal; color: var(--good); text-align: right }}
.ready summary {{ cursor: pointer; padding: 12px 16px; display: flex; gap: 10px; align-items: baseline; font-family: var(--display); font-size: 16px; flex-wrap: wrap }}
.ready td {{ font-size: 13.5px }} .r-good {{ color: var(--good) }} .r-warn {{ color: var(--warn) }} .r-bad {{ color: var(--bad) }} .pad2 {{ padding: 0 16px 14px }}
.board {{ display: grid; gap: 8px }}
.tier {{ display: grid; grid-template-columns: 110px minmax(0, 1fr); background: var(--panel); border: 1px solid var(--line); border-radius: 10px; overflow: hidden }}
.tl {{ padding: 12px; display: grid; align-content: start; gap: 2px; color: #fff }}
.tl b {{ font: 700 30px var(--display); line-height: 1 }} .tl span {{ font-size: 11.5px; opacity: .92 }}
.tS .tl {{ background: var(--tS) }} .tA .tl {{ background: var(--tA) }} .tB .tl {{ background: var(--tB) }} .tC .tl {{ background: var(--tC) }} .tD .tl {{ background: var(--tD) }}
:root .tl {{ color: #fff }}
.tmons {{ list-style: none; margin: 0; padding: 10px; display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 8px }}
.mon {{ border: 1px solid var(--line); border-radius: 8px; padding: 8px 10px; display: grid; gap: 3px; min-width: 0 }}
.mtop {{ display: flex; justify-content: space-between; gap: 8px; align-items: baseline }}
.sc {{ font-size: 12px; color: var(--muted) }}
.lv {{ font: 11px var(--mono); color: var(--muted) }}
.b {{ font: 600 10px var(--mono); text-transform: uppercase; letter-spacing: .04em; padding: 1px 6px; border-radius: 99px }}
.b.six {{ background: var(--accent-soft); color: var(--accent) }} .b.op {{ background: var(--bad-soft); color: var(--bad) }}
.b.sup {{ background: var(--good-soft); color: var(--good) }} .b.party {{ background: var(--warn-soft); color: var(--warn) }}
.mnote {{ font-size: 12px; color: var(--muted) }}
.upgrid {{ padding: 0; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)) }}
.up {{ background: var(--panel); gap: 6px }} .up .mv {{ font-size: 13.5px }}
.b.promote {{ background: var(--good-soft); color: var(--good) }}
.b.big {{ background: var(--bad-soft); color: var(--bad) }} .b.small {{ background: var(--accent-soft); color: var(--accent) }}
.chg2 {{ font-size: 12.5px; color: var(--warn) }}
.cf {{ border: 2px solid var(--accent) }} .cft td {{ padding: 6px 8px; font-size: 13px }} .cf ol.plain {{ padding-left: 20px }}
.todos {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 14px }}
.tgroup {{ background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 14px 16px; display: grid; gap: 8px; align-content: start }}
.tsplit {{ grid-column: 1 / -1; margin: 18px 2px 8px; font: 800 14px var(--display); letter-spacing: -.01em; color: var(--accent); text-transform: uppercase }}
.todo {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 8px }}
.todo li {{ display: grid; grid-template-columns: 20px minmax(0, 1fr) auto; gap: 8px; align-items: start; font-size: 13.5px }}
.todo input {{ margin-top: 3px; accent-color: var(--accent) }}
.todo input:checked + label {{ color: var(--muted); text-decoration: line-through }}
.pri {{ font: 600 10px var(--mono); text-transform: uppercase; padding: 1px 6px; border-radius: 99px; white-space: nowrap }}
.p-high .pri {{ background: var(--bad-soft); color: var(--bad) }} .p-mid .pri {{ background: var(--warn-soft); color: var(--warn) }}
.p-low .pri {{ background: var(--accent-soft); color: var(--accent) }} .p-done .pri {{ background: var(--good-soft); color: var(--good) }}
footer {{ font-size: 12.5px; color: var(--muted); border-top: 1px solid var(--line); padding-top: 12px }}
input:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 2px }}
@media (max-width: 820px) {{ .plan {{ grid-template-columns: 1fr }} .tier {{ grid-template-columns: 1fr }} .tl {{ grid-auto-flow: column; justify-content: start; align-items: baseline; gap: 10px }} }}
</style>

<div class="wrap">
<header class="mast">
  <span class="eyebrow">Pokémon Rejuvenation V14 · Chapter {CHAPTER} · Classic · core of 4 + 2 swaps</span>
  <h1>Chapter {CHAPTER} Guide</h1>
  <div class="facts"><span>Export <b>{E(os.environ.get('EXPORT_LABEL', '5 Nov'))}</b></span><span>Hard fights left <b>{sum(1 for p in fn['plans'] if SX.is_hard(p))}</b></span><span>Level cap <b>{CAP}</b></span></div>
</header>

<section aria-labelledby="s1">
  <h2 id="s1">Team</h2>
  {LEVEL_HTML}
  {CF_HTML}
  <div class="panel tablewrap"><table class="team">
    <thead><tr><th>Role</th><th>Pokémon</th><th>Ability / nature</th><th>EVs</th><th>Item</th><th>Moves</th><th>Status</th></tr></thead>
    <tbody>{"".join(team_rows)}</tbody>
  </table></div>
  {RULES_HTML}
  <div class="panel pad"><h3>How to play it</h3>
    <ul class="gp">{"".join("<li>" + x + "</li>" for x in PLAY)}</ul>
  </div>
</section>

<section aria-labelledby="s1f">
  <h2 id="s1f">Fights</h2>
  {CF_HTML}
  {NEXT_HTML}
</section>

<section aria-labelledby="s1b">
  <h2 id="s1b">Move Relearner</h2>
  <ul class="tmons upgrid">{"".join(up_cards)}</ul>
  {'' if up_cards else '<p class="ok">All relearner upgrades are done.</p>'}
  {('<h3>Promote from Overflow <span class="legend">every Pokémon re-scored at Lv 55 with relearner, TM, egg and level-up moves</span></h3><ul class="tmons upgrid">' + "".join(promo_cards) + '</ul>') if promo_cards else ''}
</section>

<section aria-labelledby="s1c">
  <h2 id="s1c">Build fixes</h2>
  <p class="legend">Active Pokémon whose EVs, nature, ability or Protect don't match a proper build. Moves are in Move Relearner.</p>
  <ul class="tmons upgrid">{"".join(fix_cards)}</ul>
</section>

<section aria-labelledby="s2">
  <h2 id="s2">Tier list</h2>
  <div class="board">{tier_html}</div>
</section>

<section aria-labelledby="s3">
  <h2 id="s3">To do</h2>

  <div class="todos pcards">{todo_html or '<p class="ok">Nothing to fix: every Party and Active Pokémon matches its build ✓</p>'}</div>

</section>

<footer>Sources: <a href="https://bigjra.github.io/rejuvenation/">BIGJRA walkthrough</a>, <a href="https://rejuvenation.wiki.gg/">Rejuvenation wiki</a>, Smogon. Damage numbers are estimates.</footer>
</div>

<script type="application/json" id="report-data">{meta_json}</script>
<script>
(function () {{
  var KEY = 'ch8-todo';
  var saved = {{}};
  try {{ saved = JSON.parse(localStorage.getItem(KEY) || '{{}}') || {{}}; }} catch (e) {{ saved = {{}}; }}
  document.querySelectorAll('.todo input[type=checkbox]').forEach(function (cb) {{
    if (Object.prototype.hasOwnProperty.call(saved, cb.id)) cb.checked = !!saved[cb.id];
    cb.addEventListener('change', function () {{
      saved[cb.id] = cb.checked;
      try {{ localStorage.setItem(KEY, JSON.stringify(saved)); }} catch (e) {{}}
    }});
  }});
}})();
</script>
'''
if True:
    page = re.sub(r'<section aria-labelledby="s1c">.*?</section>\s*', '', page, count=1, flags=re.S)
if True:
    page = re.sub(r'<section aria-labelledby="s1b">.*?</section>\s*', '', page, count=1, flags=re.S)
page = page.replace('</style>', SX.CSS.replace('{{', '{').replace('}}', '}') + '</style>', 1)
open(OUT, 'w', encoding='utf-8').write(page)
json.dump({t[1]: t[0].lower() for t in TEAM}, open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'team_roles.json'), 'w'), indent=1)
if CF:   # fight-mode moves win over staging verdicts
    for nm_, (dd, _i) in CF_ISSUES.items():
        if dd['box'] != 'Party': ACTIONS[dd['n']] = f"Move into the party ({CF['title']} lineup)"
# v7.9 (29 Nov Vincent): apply state.force_actions last so Boxes → Move in reflects the user's explicit directives
for _k, _v in (_ST.get('force_actions') or {}).items():
    try: ACTIONS[int(_k)] = _v
    except Exception: ACTIONS[_k] = _v
json.dump({str(k): v for k, v in ACTIONS.items()}, open(os.path.join(os.path.dirname(os.path.abspath(F9N)), 'actions.json'), 'w'), indent=1)
print('wrote', OUT, len(page), 'tiers:', {t: len(v) for t, v in cards.items()})
