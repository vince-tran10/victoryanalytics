"""Matchup engine: rate every owned Pokemon against the Chapter 8 hard-mode bosses at the level cap.

Rules mirrored from the user's workbook:
  * level cap 55; evaluate each mon fully evolved (if the evolution is reachable) with an optimised spread
  * legal moves = level-up at or below the cap (incl. evolution / Lv1 moves), Egg moves, TM17 Protect,
    TM54 False Swipe, plus anything the mon already knows
  * no Life Orb; Megas locked (Omni Ring is Chapter 12); no Trick Room yet
"""
import json, math, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from dataset import Data
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gamedata'))
from fields import field_typemod as _FTM, GUIDE_TO_FE as _G2FE
from recommend import (move_base_value, ability_move_mult, ability_stat_mult, EXCLUDE, TWO_TURN, type_eff as _te)
import crests
from bosses import load_battles, load_battles_walk, FIELD, HIGH_STRIKER

CAP = 55
try:   # 25 Nov audit: the level cap comes from state.json (was a fixed 55, so his Pokémon were scored at Lv 55 under a 60 / 65 cap)
    CAP = int(os.environ.get('CAP') or json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'workspace', 'team', 'state.json'))).get('cap') or CAP)
except Exception: pass
EXTRA_LEGAL = {'TOXTRICITY': ['TORCHSONG']}
# 28 Nov: Trick Room TM unlocked after Spirit Jenner; add it to every Pokémon the game lets learn it
try:
    import json as _j, os as _os
    _st = _j.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'workspace', 'team', 'state.json')))
    if _st.get('tr_tm_owned'):
        _mt = _j.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'workspace', 'gamedata', 'montext.json')))
        TR_LEARN_GROUPS = ('PSYCHIC', 'FAIRY')   # Psychic / Fairy TM groups in Gen9 learnsets
        for _sid, _forms in _mt.items():
            for _f in (_forms.values() if isinstance(_forms, dict) else []):
                if not isinstance(_f, dict): continue
                if 'PSYCHIC' in (_f.get('Type1') or '') or 'PSYCHIC' in (_f.get('Type2') or '') or 'FAIRY' in (_f.get('Type1') or '') or 'FAIRY' in (_f.get('Type2') or '') or 'GHOST' in (_f.get('Type1') or ''):
                    EXTRA_LEGAL.setdefault(_sid, []).append('TRICKROOM'); break
except Exception: pass
TRICKROOM_TM = True   # 22 Nov (Vincent, confirmed in-game): Toxtricity-Aevian learns Torch Song
def _legal_item(it):   # 22 Nov legality: a crest from a later chapter (wiki list in community.py) is ignored for his mons
    try:
        import community as _CM
        if it and it.endswith('Crest') and _CM.CREST_CH.get(it, 0) > int(os.environ.get('CHAPTER', '9')): return ''
    except Exception:
        pass
    return it
# tutors open to a 7-badge player who has finished chapters 1-7 (Luck's Tent tiers up to 7 badges, Wispy Shop, Kakori/Terajuma Beach)
# Tutors count only when the wiki lists a badge number and it is <= 7 (Vincent's rule, 11-05).
# Tutors with no badge number (plain Luck's Tent, Wispy Path Shop, Akuwa Town, ...) are skipped.
# 16 Nov: rule is now <= 8 badges, but the game has no 8-badge tutor tier (3/5/7/9/11...), so the set is unchanged.
ALLOWED_TUTORS = {"Luck's Tent, 3 Badges", "Luck's Tent, 5 Badges", "Luck's Tent, 7 Badges", "Terajuma Beach, 5 Badges",
                  "Luck's Tent, 3 Badges, Hiyoshi City", "Luck's Tent, 5 Badges, Hiyoshi City", "Luck's Tent, 7 Badges, Hiyoshi City"}
# evolution items obtainable in Chapters 1-7 (BIGJRA walkthrough). Not: Peat Block, Razor Claw/Fang, King's Rock,
# Prism Scale, Protector, Electirizer, Magmarizer, Dubious Disc, Oval Stone, Linking Cord.
ITEMS_CH1_7 = {'SUNSTONE', 'SHINYSTONE', 'MOONSTONE', 'LEAFSTONE', 'WATERSTONE', 'FIRESTONE', 'THUNDERSTONE', 'ICESTONE',
               'DUSKSTONE', 'DAWNSTONE', 'UPGRADE', 'REAPERCLOTH', 'SACHET', 'WHIPPEDDREAM', 'GALARICACUFF',
               'GALARICAWREATH', 'SWEETAPPLE', 'TARTAPPLE', 'METALCOAT',
               # Chapter 8 pickups (unlocked 16 Nov, Ch 9 / 8 badges): Razor Claw, Prism Scale, King's Rock, Dragon Scale
               'RAZORCLAW', 'PRISMSCALE', 'KINGSROCK', 'DRAGONSCALE'}
STATS = ['HP', 'Atk', 'Def', 'SpA', 'SpD', 'Spe']
NATURES = {
    'Hardy': (None, None), 'Docile': (None, None), 'Serious': (None, None), 'Bashful': (None, None), 'Quirky': (None, None),
    'Lonely': ('Atk', 'Def'), 'Brave': ('Atk', 'Spe'), 'Adamant': ('Atk', 'SpA'), 'Naughty': ('Atk', 'SpD'),
    'Bold': ('Def', 'Atk'), 'Relaxed': ('Def', 'Spe'), 'Impish': ('Def', 'SpA'), 'Lax': ('Def', 'SpD'),
    'Timid': ('Spe', 'Atk'), 'Hasty': ('Spe', 'Def'), 'Jolly': ('Spe', 'SpA'), 'Naive': ('Spe', 'SpD'),
    'Modest': ('SpA', 'Atk'), 'Mild': ('SpA', 'Def'), 'Quiet': ('SpA', 'Spe'), 'Rash': ('SpA', 'SpD'),
    'Calm': ('SpD', 'Atk'), 'Gentle': ('SpD', 'Def'), 'Sassy': ('SpD', 'Spe'), 'Careful': ('SpD', 'SpA')}
TYPE_ITEMS = {'Metal Coat': 'STEEL', 'Black Belt': 'FIGHTING', 'Hard Stone': 'ROCK', 'Soft Sand': 'GROUND',
              'Dragon Fang': 'DRAGON', 'Black Glasses': 'DARK', 'Magnet': 'ELECTRIC', 'Mystic Water': 'WATER',
              'Never-Melt Ice': 'ICE', 'Poison Barb': 'POISON', 'Fairy Feather': 'FAIRY', 'Charcoal': 'FIRE',
              'Miracle Seed': 'GRASS', 'Sharp Beak': 'FLYING', 'Silver Powder': 'BUG', 'Spell Tag': 'GHOST',
              'Twisted Spoon': 'PSYCHIC', 'Silk Scarf': 'NORMAL', 'Spooky Plate': 'GHOST'}
SPREAD_TARGETS = ('AllOpposing', 'AllNonUsers')
RESIST_BERRY = {'Occa Berry': 'FIRE', 'Passho Berry': 'WATER', 'Wacan Berry': 'ELECTRIC', 'Rindo Berry': 'GRASS', 'Yache Berry': 'ICE',
                'Chople Berry': 'FIGHTING', 'Kebia Berry': 'POISON', 'Shuca Berry': 'GROUND', 'Coba Berry': 'FLYING', 'Payapa Berry': 'PSYCHIC',
                'Tanga Berry': 'BUG', 'Charti Berry': 'ROCK', 'Kasib Berry': 'GHOST', 'Haban Berry': 'DRAGON', 'Colbur Berry': 'DARK',
                'Babiri Berry': 'STEEL', 'Roseli Berry': 'FAIRY'}
FOE_ABIL_IMMUNE = {'LEVITATE': 'GROUND', 'FLASHFIRE': 'FIRE', 'LIGHTNINGROD': 'ELECTRIC', 'LIGHTININGROD': 'ELECTRIC',
                   'VOLTABSORB': 'ELECTRIC', 'MOTORDRIVE': 'ELECTRIC', 'WATERABSORB': 'WATER', 'STORMDRAIN': 'WATER',
                   'DRYSKIN': 'WATER', 'SAPSIPPER': 'GRASS', 'EARTHEATER': 'GROUND', 'WELLBAKEDBODY': 'FIRE'}
SOUND = None


def norm_ab(a):
    return re.sub(r'[^A-Z]', '', (a or '').upper())


def stat(base, ev, nat_mult, level=None, iv=31, hp=False):
    level = level or CAP   # read at call time (engine.CAP can be changed after import)
    if hp:
        if base == 1:
            return 1
        return math.floor((2 * base + iv + ev // 4) * level / 100) + level + 10
    return math.floor((math.floor((2 * base + iv + ev // 4) * level / 100) + 5) * nat_mult)


def calc_stats(bs, evs, nature, level=None, iv=31):
    level = level or CAP
    up, down = NATURES.get(nature, (None, None))
    out = {}
    for s in STATS:
        nm = 1.1 if s == up else 0.9 if s == down else 1.0
        if up == down:
            nm = 1.0
        out[s] = stat(bs[s], evs.get(s, 0), nm, level, iv=iv, hp=(s == 'HP'))
    return out


try:   # 24 Nov: (species id, mega stone id) -> Mega form name, from his game's montext
    _MT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'workspace', 'gamedata', 'montext.json')))
    _MEGA = {(sp, st_): fn for sp, forms in _MT.items() if isinstance(forms, dict) for f_ in forms.values() if isinstance(f_, dict)
             for st_, fn in (f_.get('MegaEvolutions') or {}).items()}
except Exception:
    _MEGA = {}

try: _MVT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'workspace', 'gamedata', 'movetext.json')))
except Exception: _MVT = {}
try: _FTX = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'workspace', 'gamedata', 'fieldtext.json')))
except Exception: _FTX = {}
def field_speed(mon, battle):   # 24 Nov audit: field speed rules (fieldnotetext): Murkwater x0.75 grounded non-Water, Swift Swim / Surge Surfer x2
    if os.environ.get('NOFIELD'): return 1.0
    f_ = battle.get('field') or ''; ab = (mon.get('ability') or '').upper().replace(' ', '')
    air = 'FLYING' in (mon.get('types') or []) or ab == 'LEVITATE' or mon.get('item') == 'Air Balloon'
    _m0 = field_speed_seed(mon, f_)
    if f_ == 'Murkwater Surface' and not air:
        if ab in ('SWIFTSWIM', 'SURGESURFER'): return 2.0 * _m0
        if 'WATER' not in (mon.get('types') or []): return 0.75 * _m0
    if f_ in ('Electric Terrain', 'Electric Field') and ab == 'SURGESURFER': return 2.0
    return _m0
def field_speed_seed(mon, f_):
    mult = 1.0
    it = re.sub(r'[^A-Z]', '', (mon.get('item') or '').upper())
    if it.endswith('SEED'):   # its field seed's Speed stages (fieldtext seed.stats '5')
        sd = (_FTX.get(_G2FE.get(f_) or '', {}) or {}).get('seed') or {}
        if sd.get('seedtype') == it and (sd.get('stats') or {}).get('5'):
            k = int(sd['stats']['5']); mult *= (2 + k) / 2
    return mult

class Engine:
    def __init__(self, base):
        self.D = Data(base)
        self.byname = {}
        for k, v in self.D.moves.items():
            self.byname.setdefault(v['MoveName'].lower(), k)
        self.byname.update({'stomp tantrum': 'STOMPINGTANTRUM', 'lightiningrod': 'LIGHTNINGROD'})
        self.rev = {v: k for k, v in self.D.names.items() if isinstance(v, str) and k in self.D.sp}
        self.move_rules = os.environ.get('MOVE_RULES', 'strict')
        try:
            self.allowed_tms = set(json.load(open(f'{base}/team/allowed_tms.json'))['tms'])
            self.allowed_tms |= set(x for x in os.environ.get('EXTRA_TMS', '').split(',') if x)
        except OSError:
            self.allowed_tms = set()
        self.battles = load_battles_walk(base) if os.environ.get('WALK', '1') == '1' else load_battles(base)
        done = set(filter(None, os.environ.get('DONE', '').split(',')))      # fights already beaten
        self.battles = [b for b in self.battles if b['key'] not in done]
        sw = float(os.environ.get('SINGLES_W', '1'))                         # weight singles fights more
        for b in self.battles:
            if b['format'] == 'Singles':
                b['weight'] *= sw
        for b in self.battles:
            b['foes'] = [self.build_foe(m, b) for m in b['mons']]
            b['foe_intimidate'] = any(f['ability'] == 'INTIMIDATE' for f in b['foes'])
            if os.environ.get('FORCE_FORMAT') in ('Singles', 'Doubles'):
                b['format'] = os.environ['FORCE_FORMAT']

    # ------------------------------------------------------------ helpers
    def chart_eff(self, atk_type, def_types, fe=None, move=None):
        e = 1.0
        for t in def_types:
            m_ = _te(atk_type, t.capitalize(), self.D.chart)
            if fe: m_ = _FTM(fe, atk_type, t.upper(), m_, move)   # 23 Nov: field type-chart overrides (Battle_Move.rb pbTypeModifier)
            e *= m_
        return e

    def move_id(self, name):
        return self.byname.get((name or '').strip().lower())

    def build_foe(self, m, battle):   # noqa (Mega table below)
        name = m['specie']
        sid = self.rev.get(name) or self.rev.get(name.split(' ')[0])
        types = [t.upper() for t in re.split(r'[/ ]', m.get('types') or '') if t]
        form = '0'
        if sid:
            for k in [k for k in self.D.sp[sid] if k.isdigit()]:
                f = self.D.form(sid, k)
                ft = [x for x in [f.get('Type1'), f.get('Type2')] if x]
                if types and set(ft) == set(types) and not re.search(r'Mega|Giga', f.get('FormName', '')):
                    form = k; break
            f = self.D.form(sid, form)
            bs = dict(zip(STATS, f['BaseStats']))
            if not types:
                types = [x for x in [f.get('Type1'), f.get('Type2')] if x]
        else:
            bs = {s: 90 for s in STATS}
        if m.get('base_override'):
            bs = dict(zip(STATS, m['base_override']))
        reg = next((r for r in ('Alolan', 'Galarian', 'Hisuian', 'Paldean', 'Aevian') if r in (m.get('form_text') or '')), None)
        if reg and sid and not m.get('base_override'):
            for k in [k for k in self.D.sp[sid] if k.isdigit()]:
                f = self.D.form(sid, k)
                if reg in (f.get('FormName') or ''):
                    form = k; bs = dict(zip(STATS, f['BaseStats']))
                    types = [x for x in [f.get('Type1'), f.get('Type2')] if x]
        # 24 Nov audit: a foe holding its Mega Stone fights as the Mega (stats, types, ability) from montext MegaEvolutions
        _it = re.sub(r'[^A-Z]', '', (m.get('heldItem') or '').upper())
        _mega_ab = None
        if sid and _it and _MEGA.get((sid, _it)):
            for k in [k for k in self.D.sp[sid] if k.isdigit()]:
                f = self.D.form(sid, k)
                if f.get('FormName') == _MEGA[(sid, _it)]:
                    form = k; bs = dict(zip(STATS, f['BaseStats'])); types = [x for x in [f.get('Type1'), f.get('Type2')] if x]
                    _mega_ab = (f.get('Abilities') or [None])[0]
        if name == 'Silvally' and 'Memory' in (m.get('heldItem') or ''):
            types = [m['heldItem'].split()[0].upper()]
        if name == 'Minior':
            bs = {'HP': 60, 'Atk': 60, 'Def': 100, 'SpA': 60, 'SpD': 100, 'Spe': 60}  # Meteor form until 50% HP
        evs_raw = m.get('evs') or ''
        try:
            ev = [int(x) for x in evs_raw.split(';')] if evs_raw else [85] * 6
        except ValueError:
            ev = [85] * 6
        evs = dict(zip(STATS, ev + [0] * (6 - len(ev))))
        nat = (m.get('nature') or 'Hardy').capitalize()
        lvl = int(re.sub(r'\D', '', str(m.get('level') or '50')) or 50)
        st = calc_stats(bs, evs, nat, lvl, iv=int(m.get('iv', 31)))
        for _s, _c in (m.get('stages') or {}).items():   # boss phase stat stages (+1 = x1.5 ...)
            if _s in st:
                st[_s] = math.floor(st[_s] * (max(2, 2 + _c) / max(2, 2 - _c)))
        moves = []
        for i in range(1, 5):
            raw = m.get(f'move{i}', '')
            if not raw:
                continue
            parts = raw.split(';')
            mid = self.move_id(parts[0])
            if not mid:
                continue
            mv = dict(self.D.moves[mid])
            if mid == 'HIDDENPOWER' and len(parts) > 1 and parts[1]:
                mv['Type'] = parts[1].upper(); mv['Strength'] = '60'
            if mid == 'FEVERPITCH':
                mv['Strength'] = '80'
            if mid == 'MULTIATTACK':
                mv['Type'] = types[0]
            moves.append((mid, mv))
        # 25 Nov audit (Jenner): a species Z-Crystal (Kommonium Z...) gives the AI its Z-move (Battle_AI checkZMoves): movetext zmovedata
        if _it.endswith('IUMZ') or _it.endswith('INIUMZ'):
            for zid, zd in (_MVT or {}).items():
                zm = zd.get('zmovedata') or {}
                if zm.get('basemove') in [x for x, _ in moves] and (not zm.get('species') or sid in zm['species']) and zid in self.D.moves:
                    moves.append((zid, dict(self.D.moves[zid])))
        ability = norm_ab(_mega_ab or m.get('ability'))
        # N shields = N+1 full HP bars (game: Battler.rb pbReduceHP heals to full on a shield break; overflow is lost)
        hp_mult = (int(m['bars']) if m.get('bars') else 1 + (int(m['shields']) if str(m.get('shields') or '').isdigit() else 0)) if m.get('boss') else 1
        disp_name = name + (m.get('phase_label') or '')
        return dict(name=disp_name, sid=sid, types=types, stats=st, level=lvl, moves=moves, ability=ability,
                    item=m.get('heldItem', ''), hp_mult=hp_mult, raw=m, field_override=m.get('field_override'),
                    form=str(m.get('form') if m.get('form') not in (None, '') else form))

    # ------------------------------------------------------------ damage
    def damage_pct(self, att, dfn, mid, mv, battle, att_is_me):
        """Expected % of defender max HP for one use (average roll)."""
        cat = mv['Category']
        if cat == 'Status':
            return 0.0
        _fo = (dfn if att_is_me else att).get('field_override')   # a boss phase can change the field (Manaphy -> Water Surface)
        field = {} if os.environ.get('NOFIELD') else FIELD.get(_fo or battle['field'], {})
        ctx = {'weight': att.get('weight', 50), 'spe': att['stats']['Spe'], 'setup': False}
        p, _ = move_base_value(mid, mv, ctx)
        if p <= 0:
            return 0.0
        # accuracy: move_base_value folds accuracy into p; correct it for No Guard and Gravity (Deep Earth, 1.67x in Rejuv)
        acc = int(mv.get('Accuracy') or 0)
        if 0 < acc < 100:
            accf = acc / 100
            if att.get('ability') == 'NOGUARD' or dfn.get('ability') == 'NOGUARD' or (mid == 'BLIZZARD' and att.get('ability') == 'SNOWWARNING'):   # snow: Blizzard can't miss
                p = p / accf
            elif not os.environ.get('NOFIELD') and FIELD.get(battle['field'], {}).get('gravity'):
                p = p / accf * min(1.0, accf * 1.67)
        mtype = mv['Type']
        mult = 1.0
        ab = att['ability']
        if True:   # 24 Nov audit: THEIR abilities count too (Punk Rock, Adaptability, Huge Power...)
            t2, am, stab_o = ability_move_mult(ab, (mid, dict(mv, _power=p, _drawback=1.0)), mtype, att['types'])
            mtype = t2; mult *= am
            if ab in ('PUNKROCK', 'JUNGLEBEAT') and 'Soundmove' in (mv.get('DataFlags') or []) and not os.environ.get('NOFIELD') \
                    and (_fo or battle['field']) in ('Big Top Arena', 'Cave', 'Concert Venue'):
                mult *= 1.5 / 1.3   # Battle_Move.rb 1845: x1.5 (not x1.3) on Big Top / Cave / Concert
            if att.get('crest'):
                mtype = crests.move_type(att, mid, mv, mtype)
                mult *= crests.atk_mult(att, dfn, mid, mv, mtype, int(mv.get('Strength') or 0))
        else:
            stab_o = 2.0 if ab == 'ADAPTABILITY' and mtype in att['types'] else None
        if mid == 'SKILLLINK':
            pass
        # field
        flags = set(mv.get('DataFlags') or [])
        fm = field.get('types', {}).get(mtype, 1.0) * field.get('moves', {}).get(mid, 1.0)
        if 'Soundmove' in flags:
            fm *= field.get('sound', 1.0)
        if field.get('noncontact_flying') and mtype == 'FLYING' and 'Contact' not in flags:
            fm *= field['noncontact_flying']
        if field.get('striker') and ((mtype == 'FIGHTING' and cat == 'Physical') or mid in HIGH_STRIKER):
            fm *= 2.47 if ab in ('GUTS', 'HUGEPOWER', 'PUREPOWER', 'SHEERFORCE') else 1.33
        if battle['field'] == 'Corrupted Cave' and battle.get('sun'):
            pass
        if field.get('ground_vs_nonground') and mtype == 'GROUND':
            fm *= field['ground_vs_nonground'] if 'GROUND' not in dfn['types'] else 0.5
        if field.get('priority') and int(mv.get('Priority') or 0) > 0:
            fm *= field['priority']
        if battle['key'] == 'groudon':  # Drought sun
            fm *= 1.5 if mtype == 'FIRE' else 0.5 if mtype == 'WATER' else 1.0
        if battle['key'] == 'kyogre':   # Drizzle rain
            fm *= 1.5 if mtype == 'WATER' else 0.5 if mtype == 'FIRE' else 1.0
        if mid in ('FLOWERTRICK', 'FROSTBREATH', 'STORMTHROW', 'ZIPPYZAP'):
            fm *= 1.5   # always a critical hit
        if att_is_me and ab == 'GRASSYSURGE' and mtype == 'GRASS' and (_fo or battle['field']) != 'Grassy Terrain':
            fm *= 1.3   # Grassy Terrain on entry
        if not att_is_me:   # foe gems: 1.3x on the matching type; Acrobatics doubles once the gem is used
            it = (att.get('item') or '')
            if it.endswith(' Gem') and it.split()[0].upper() == mtype:
                fm *= 1.3 * (2 if mid == 'ACROBATICS' else 1)
            elif mid == 'ACROBATICS' and not it:
                fm *= 2
        mult *= fm
        # stats
        am_stat = ability_stat_mult(ab)   # 24 Nov: for both sides
        if mv['MoveName'] == 'Body Press':
            A = att['stats']['Def']
        elif cat == 'Physical':
            A = att['stats']['Atk'] * am_stat[0]
        else:
            A = att['stats']['SpA'] * am_stat[1]
        mult *= am_stat[2]
        if att_is_me and ab in ('GUTS', 'TOXICBOOST', 'FLAREBOOST') and att.get('item') not in ('Flame Orb', 'Toxic Orb') \
                and battle['field'] not in ('Corrupted Cave',):
            A /= 1.5   # needs a status orb to switch on (Corrupted Cave poisons you anyway)
        if mid == 'FOULPLAY':
            A = dfn['stats']['Atk']
        Dv = dfn['stats']['Def'] if cat == 'Physical' or mid in ('PSYSHOCK', 'PSYSTRIKE', 'SECRETSWORD') else dfn['stats']['SpD']
        # items
        item = att.get('item', '') or ''
        if TYPE_ITEMS.get(item) == mtype:
            mult *= 1.2
        if item == 'Whiscash Crest':
            mult *= 1.2
        if item == 'Life Orb':
            mult *= 1.3
        if item in ('Wise Glasses',) and cat == 'Special':
            mult *= 1.1
        if item in ('Muscle Band',) and cat == 'Physical':
            mult *= 1.1
        if item == 'Thick Club':
            A *= 2
        if item in ('Choice Band',) and cat == 'Physical':
            A *= 1.5
        if item in ('Choice Specs',) and cat == 'Special':
            A *= 1.5
        if dfn.get('item') == 'Assault Vest' and cat == 'Special':
            Dv *= 1.5
        if dfn.get('item') == 'Eviolite':
            Dv *= 1.5
        # type effectiveness + immunities
        gravity = field.get('gravity')
        _fe = None if os.environ.get('NOFIELD') else _G2FE.get(_fo or battle['field'])
        eff = self.chart_eff(mtype, [t for t in dfn['types'] if not (gravity and mtype == 'GROUND' and t == 'FLYING')], _fe, mid)
        dab = dfn['ability']
        if gravity and mtype == 'GROUND' and dab == 'LEVITATE':
            dab = ''
        if eff > 1 and RESIST_BERRY.get(dfn.get('item') or '') == mtype:   # 24 Nov: resist berry halves the first super-effective hit
            mult *= 0.5
        if FOE_ABIL_IMMUNE.get(dab) == mtype or (mtype == 'GROUND' and dfn.get('item') == 'Air Balloon' and not gravity):
            eff = 0
        if dfn.get('item') == 'Whiscash Crest' and mtype == 'GRASS':
            eff = 0
        if dfn.get('item') == 'Skuntank Crest' and mtype == 'GROUND':
            eff = 0
        if dab == 'GOODASGOLD' and cat == 'Status':
            eff = 0
        if dab == 'WONDERGUARD' and eff <= 1:
            eff = 0
        if dfn.get('crest'):
            eff = crests.def_typemod(dfn, mtype, eff, lambda a, t: self.chart_eff(a, [t], _fe, mid))
            mult *= crests.def_final(att, dfn, eff)
        # field second type (game: Battle_Move.rb fieldTypeChangeModifier multiplies a 2nd type in, like Flying Press)
        _t2 = (field.get('mtype2') or {}).get(mid) or (field.get('add') or {}).get(mtype)
        if _t2 and eff:
            eff *= self.chart_eff(_t2, dfn['types'], _fe, mid)
        if eff == 0:
            return 0.0
        if dab in ('FILTER', 'SOLIDROCK', 'PRISMARMOR') and eff > 1:
            mult *= 0.75
        if dab == 'MULTISCALE' or dab == 'SHADOWSHIELD':
            mult *= 0.75  # full-HP halving, averaged over the fight
        if dab == 'THICKFAT' and mtype in ('FIRE', 'ICE'):
            mult *= 0.5
        if dab == 'HEATPROOF' and mtype == 'FIRE':
            mult *= 0.5
        if dab == 'WATERBUBBLE' and mtype == 'FIRE':
            mult *= 0.5
        if dab == 'FURCOAT' and cat == 'Physical':
            mult *= 0.5
        if dab == 'ICESCALES' and cat == 'Special':
            mult *= 0.5
        if dab == 'FLUFFY' and 'Contact' in flags:
            mult *= 0.5
        if dab == 'PUNKROCK' and 'Soundmove' in flags:
            mult *= 0.5
        if dab == 'DRYSKIN' and mtype == 'FIRE':
            mult *= 1.25
        if dab == 'BULLETPROOF' and ('BALL' in mid or 'BOMB' in mid or mid in ('FOCUSBLAST', 'AURASPHERE')):
            return 0.0
        if dab == 'SOUNDPROOF' and 'Soundmove' in flags:
            return 0.0
        if dab == 'INTIMIDATE' and cat == 'Physical' and not att_is_me:
            pass
        if dfn.get('my_intimidate_vs') and cat == 'Physical':
            mult *= 0.8
        if att_is_me and battle.get('foe_intimidate') and cat == 'Physical' and ab not in ('DEFIANT', 'CLEARBODY', 'INNERFOCUS', 'OWNTEMPO', 'OBLIVIOUS', 'SCRAPPY'):
            mult *= 0.85
        if att_is_me and ab == 'DEFIANT' and battle.get('foe_intimidate') and cat == 'Physical':
            mult *= 1.25
        # stab
        stab = stab_o if stab_o else (1.5 if mtype in att['types'] else 1.0)
        if att.get('crest') and crests.extra_stab(att, mtype):
            stab = max(stab, 1.5)
        if item == 'Expert Belt' and eff > 1:
            mult *= 1.2
        # spread in doubles
        if battle['format'] == 'Doubles' and mv.get('Target') in SPREAD_TARGETS:
            mult *= 0.75
        if ab in ('TRUANT', 'SLOWSTART'):
            mult *= 0.5
        if ab == 'DEFEATIST':
            mult *= 0.8
        L = att['level']
        base = math.floor(math.floor(math.floor(2 * L / 5 + 2) * p * A / max(1, Dv)) / 50) + 2
        dmg = base * stab * eff * mult * field.get('roll', 0.925)   # average roll; fields can force min/max
        hp = dfn['stats']['HP'] * dfn.get('hp_mult', 1)
        return 100.0 * dmg / max(1, hp)

    # ------------------------------------------------------------ my mons
    def legal_moves(self, sid, form, known):
        """Level-up <= cap, Egg moves, Protect, False Swipe, known moves."""
        legal = set()
        for mid, method, detail in self.D.learnset(sid, form):
            if method == 'Level-up' and (detail == 'Evo' or (detail.isdigit() and int(detail) <= CAP)):
                legal.add(mid)
            elif method == 'Egg':
                legal.add(mid)
            elif self.move_rules in ('ch7', 'ch7_notutor', 'relearn') and method == 'TM' and detail in self.allowed_tms:
                legal.add(mid)
            elif self.move_rules in ('ch7', 'relearn') and method in ('Tutor', 'TM/Tutor') and detail in ALLOWED_TUTORS:
                legal.add(mid)
            elif self.move_rules == 'relearn' and method == 'Move Relearner':
                legal.add(mid)   # Move Relearner unlocked (11-05): relearner-only moves + any level-up move <= cap
        legal |= {'PROTECT', 'FALSESWIPE'}
        legal |= set(EXTRA_LEGAL.get(sid, []))   # 22 Nov (Vincent): moves he confirmed in his game that the data lacks (Toxtricity-A Torch Song)
        for k in known:
            mid = self.move_id(k)
            if mid:
                legal.add(mid)
        return legal

    def evo_paths(self, sid, form, gender=''):
        """Every evolution route this mon can take (5-field entries: target, form, method, param, condition).
        Entries with a special condition (Alolan/Galarian map switches, cold maps...) are skipped; gender-locked
        entries need the right gender. Returns a list of paths; each path is a list of (sid, form, method, param)."""
        def usable(cur, cf):
            f = self.D.form(cur, cf)
            ev = f.get('Evolutions') or []
            if not ev and str(cf) != '0':
                # regional/Aevian forms often leave Evolutions blank: inherit the base form's route if the target has this form
                base_ev = self.D.form(cur, '0').get('Evolutions') or []
                fn0 = (self.D.sp[cur][str(cf)].get('FormName') or '').split()[:1]
                if isinstance(base_ev, list) and base_ev and fn0 and any(
                        (self.D.sp.get(base_ev[i], {}).get(k, {}).get('FormName') or '').split()[:1] == fn0
                        for i in range(0, len(base_ev), 5) for k in self.D.sp.get(base_ev[i], {}) if str(k).isdigit()):
                    ev = base_ev
            out = []
            if not isinstance(ev, list):
                return out
            for i in range(0, len(ev), 5):
                e = ev[i:i + 5] + [''] * (5 - len(ev[i:i + 5]))
                nxt, nform, method, param, cond = e[0], str(e[1] or '0'), str(e[2] or ''), str(e[3] or ''), str(e[4] or '')
                if nxt not in self.D.sp or cond:
                    continue
                if method.endswith('Female') and gender != 'F': continue
                if method.endswith('Male') and gender != 'M': continue
                if str(nform) not in self.D.sp[nxt]:
                    nform = '0'
                fn = self.D.sp[cur][str(cf)].get('FormName', '')
                if cf != '0':   # regional/Aevian forms evolve into the matching form (exact name first, then first word)
                    ks = [k for k in self.D.sp[nxt] if k.isdigit()]
                    exact = [k for k in ks if self.D.sp[nxt][k].get('FormName', '') == fn]
                    loose = [k for k in ks if (self.D.sp[nxt][k].get('FormName', '').split() or [''])[0] == (fn.split() or [''])[0]]
                    if exact or loose:
                        nform = (exact or loose)[0]
                out.append((nxt, nform, method, param))
            # one route per distinct target form
            seen, uniq = set(), []
            for o in out:
                if (o[0], o[1]) not in seen:
                    seen.add((o[0], o[1])); uniq.append(o)
            return uniq
        paths = []
        def dfs(cur, cf, path, depth):
            opts = usable(cur, cf) if depth < 3 else []
            opts = [o for o in opts if not (o[2].startswith('Level') and o[3].isdigit() and int(o[3]) > CAP)]
            if not opts:
                paths.append(path); return
            for o in opts:
                dfs(o[0], o[1], path + [o], depth + 1)
        dfs(sid, str(form), [], 0)
        return paths

    def final_form(self, sid, form, level, branch=0, gender=''):
        """Follow one evolution route (branch index into evo_paths). Returns (sid, form, path_text)."""
        self._gate = ''
        paths = self.evo_paths(sid, form, gender)
        path = paths[min(branch, len(paths) - 1)] if paths else []
        cur, cf, txt = sid, form, []
        _ok_items = ITEMS_CH1_7 | {'NIGHTMAREFUEL', 'ELECTIRIZER', 'GALARICACUFF', 'GALARICAWREATH', 'DUSKSTONE', 'DAWNSTONE', 'SHINYSTONE', 'ICESTONE'}
        _lh = set(json.loads(os.environ.get('LINK_HEARTS', '[]')))   # 22 Nov: Link Heart (= trade) only for these evolved species
        for nxt, nform, method, param in path:
            # 22 Nov legality: stop at the last stage he can reach now (score it there) instead of gating the whole line
            if method.startswith('Trade'):
                ok = self.D.nm(nxt) in _lh and (method != 'TradeItem' or str(param).upper() in _ok_items)
            elif 'Item' in method:
                ok = str(param).upper() in _ok_items
            elif method == 'CollectItem' or (method == 'UseMove' and 'RAGEFIST' in str(param).upper()):
                ok = False
            else:
                ok = True
            if not ok:
                break
            txt.append(f'{self.D.nm(nxt)} ({method} {self.D.nm(param) if param and not param.isdigit() else param})'.replace(' )', ')'))
            cur, cf = nxt, nform
        return cur, cf, '; '.join(txt)

    def build_me(self, mon, evolve=True, ability_override=None, branch=0):
        sid, form = mon['sid'], mon['form']
        evo_text = ''
        if evolve:
            sid2, form2, evo_text = self.final_form(sid, form, mon.get('level', 1), branch, mon.get('gender') or '')
            if 'past cap' in evo_text and sid2 == sid:
                pass
            sid, form = sid2, form2
        gate = getattr(self, '_gate', '') if evolve else ''
        f = self.D.form(sid, form)
        bs = dict(zip(STATS, f['BaseStats']))
        types = [x for x in [f.get('Type1'), f.get('Type2')] if x]
        abil_list = list(f.get('Abilities') or []) + ([f['HiddenAbility']] if f.get('HiddenAbility') else [])
        ab = norm_ab(mon.get('ability'))
        if ability_override:
            ab = ability_override
        if ab not in abil_list:
            # evolved: keep the same ability slot
            prev = self.D.form(mon['sid'], mon['form'])
            plist = list(prev.get('Abilities') or []) + ([prev['HiddenAbility']] if prev.get('HiddenAbility') else [])
            idx = plist.index(ab) if ab in plist else 0
            ab = abil_list[min(idx, len(abil_list) - 1)] if abil_list else ''
        legal = self.legal_moves(sid, form, mon.get('moves', []))
        try:
            weight = float(f.get('Weight') or 50)
        except ValueError:
            weight = 50
        final_name = self.D.nm(sid) + ('' if form == '0' else f" ({f.get('FormName')})")
        _crest = sid if crests.enabled(sid, form, f.get('FormName')) else None
        return dict(name=final_name, owned_as=mon['name'], sid=sid, form=form, formname=f.get('FormName'), types=types, base=bs, crest=_crest,
                    abilities=abil_list, ability=ab, legal=legal, item=_legal_item(mon.get('item', '')), weight=weight,
                    evo=evo_text, gate=gate, level=CAP, src=mon)

    def spread_for(self, me):
        if me.get('_spread'): return me['_spread']   # 25 Nov: the planner re-scores the six with their REAL builds (EVs / nature)
        bs = me['base']
        # decide category by best damage potential later; default by base stats
        phys = bs['Atk'] * (2 if me['ability'] in ('HUGEPOWER', 'PUREPOWER') else 1)
        cat = 'Physical' if phys >= bs['SpA'] else 'Special'
        key = 'Atk' if cat == 'Physical' else 'SpA'
        fast = bs['Spe'] >= 85
        evs = {key: 252, ('Spe' if fast else 'HP'): 252, 'Def' if fast else 'SpD': 4}
        if bs['HP'] == 1:
            evs = {key: 252, 'Spe': 252}
        nature = {'Atk': 'Adamant', 'SpA': 'Modest'}[key]
        return cat, evs, nature

    def damaging_moves(self, me):
        return [(mid, self.D.moves[mid]) for mid in me['legal']
                if mid in self.D.moves and self.D.moves[mid]['Category'] != 'Status'
                and mid not in EXCLUDE and self.D.moves[mid]['Type'] not in ('SHADOW', 'QMARKS')]

    def pick_moves(self, me, n=3, threshold=0.04):
        """Greedy: choose n attacks maximising capped damage summed over every Chapter 8 foe."""
        cand = self.damaging_moves(me)
        known = {self.move_id(x) for x in me['src'].get('moves', [])}
        table = {}
        for mid, mv in cand:
            vals = []
            for b in self.battles:
                for foe in b['foes']:
                    d = self.damage_pct(me, foe, mid, mv, b, True)
                    if mid in TWO_TURN and not (b['key'] == 'groudon' and mid in ('SOLARBEAM', 'SOLARBLADE')):
                        d *= 0.5
                    if 'Cooldown' in (mv.get('DataFlags') or []):
                        d *= 0.6
                    _, draw = move_base_value(mid, mv, {'weight': me.get('weight', 50), 'spe': me['stats']['Spe'], 'setup': False})
                    d *= min(draw, 1.15)
                    if b['format'] == 'Doubles' and mid in ('OUTRAGE', 'PETALDANCE', 'THRASH', 'RAGINGFURY'):
                        d *= 0.8   # locked + confused while the AI retargets
                    if mid in known:
                        d *= 1.1   # already learned: keep unless clearly worse
                    vals.append(min(d, 100) * b['weight'])
            table[mid] = vals
        chosen = []
        while len(chosen) < n and table:
            def total(sel):
                if not sel:
                    return 0
                return sum(max(table[m][i] for m in sel) for i in range(len(next(iter(table.values())))))
            base = total(chosen)
            locking = {'OUTRAGE', 'PETALDANCE', 'THRASH', 'RAGINGFURY'}
            best = max((m for m in table if m not in chosen and not (m in locking and locking & set(chosen))),
                       key=lambda m: total(chosen + [m]), default=None)
            if best is None or total(chosen + [best]) - base < max(1, threshold * base):
                break
            chosen.append(best)
        return chosen

    def evaluate(self, me, moveset=None):
        cat, evs, nature = self.spread_for(me)
        me['stats'] = calc_stats(me['base'], evs, nature)
        if me.get('crest'):
            crests.apply_stats(me)
        me['nature'], me['evs'], me['cat'] = nature, evs, cat
        damaging = self.damaging_moves(me)
        if moveset is not None:
            damaging = [(m, mv) for m, mv in damaging if m in moveset]
        res = {}
        me0 = me
        for b in self.battles:
            rows = []
            me = me0   # 24 Nov audit (Erick): Mimicry = pure field type (Battle_Field.rb pbMimicry): Icy -> Ice, Murkwater -> Poison
            _mt = None if os.environ.get('NOFIELD') else (_FTX.get(_G2FE.get(b['field']) or '', {}) or {}).get('mimicry')
            if me0.get('ability') == 'MIMICRY' and _mt: me = dict(me0, types=[_mt])
            for foe in b['foes']:
                foe['my_intimidate_vs'] = False
                best, bestmv = 0.0, ''
                for mid, mv in damaging:
                    d = self.damage_pct(me, foe, mid, mv, b, True)
                    # penalise two-turn / recharge / self-KO for real usability
                    if mid in TWO_TURN and not (b['key'] == 'groudon' and mid in ('SOLARBEAM', 'SOLARBLADE')):
                        d *= 0.5
                    if mv.get('DataFlags') and 'Cooldown' in mv['DataFlags']:
                        d *= 0.6
                    if d > best:
                        best, bestmv = d, mv['MoveName']
                foe_for_def = dict(foe)
                taken, takenmv = 0.0, ''
                defmvs = {}   # 24 Nov (Erick, focus fire): every foe move's damage on us (two attackers, Lightning Rod redirects)
                me_def = dict(me)
                me_def['hp_mult'] = 1
                for mid, mv in foe['moves']:
                    d = self.damage_pct(foe, me_def, mid, mv, b, False)
                    if me['ability'] == 'INTIMIDATE' and mv['Category'] == 'Physical':
                        d *= 0.8
                    defmvs[mv['MoveName']] = round(d, 1)
                    if d > taken:
                        taken, takenmv = d, mv['MoveName']
                if me.get('crest') == 'FURRET' and taken > 0:   # Furret Crest: a Substitute on entry (1/4 HP) eats the first hit
                    taken = 100 / (math.ceil(75 / taken) + 1)
                my_spe = me['stats']['Spe'] * field_speed(me, b)
                foe_spe = foe['stats']['Spe'] * (1.5 if foe['item'] == 'Choice Scarf' else 1) * field_speed(foe, b)
                if foe.get('ability') == 'SPEEDBOOST':
                    foe_spe *= 1.5   # one boost (Protect turn 1)
                elif foe.get('ability') == 'UNBURDEN' and (foe.get('item') or '').endswith((' Gem', 'Berry', 'Seed')):
                    foe_spe *= 2
                faster = my_spe > foe_spe
                hits_to_ko = math.ceil(100 / best) if best > 0 else 99
                hits_to_die = math.ceil(100 / taken) if taken > 0 else 99
                # win the 1v1? (who KOs first)
                wins = hits_to_ko < hits_to_die or (hits_to_ko == hits_to_die and faster)
                q = min(best, 120) / 100 * (1.15 if faster else 1.0) * (1 - min(taken, 100) / 200)
                rows.append(dict(foe=foe['name'], off=best, offmv=bestmv, deff=taken, defmv=takenmv, defmvs=defmvs,
                                 faster=faster, wins=wins, q=q, hko=hits_to_ko, hdie=hits_to_die))
            res[b['key']] = rows
        me = me0
        me['matchups'] = res
        # best 4 moves overall for the chapter (by sum of contribution across battles)
        return me


def load_roster(path):
    return json.load(open(path))
