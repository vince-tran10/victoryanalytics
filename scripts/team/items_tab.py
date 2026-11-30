"""Items tab (Vincent, 24 Nov): every item he has (items_owned.py), grouped, with who on the six holds what. Section 'sitem'.
usage (from workspace/): python3 -I ../scripts/team/items_tab.py <report.html>"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import items_owned as IO
from kits import disp
E = html.escape
OUT = sys.argv[1]
st = json.load(open('team/state.json'))
IB = json.load(open('team/ideal_builds.json')) if os.path.exists('team/ideal_builds.json') else {}
IT = {v['name']: v for v in json.load(open('gamedata/itemtext.json')).values()} if os.path.exists('gamedata/itemtext.json') else {}
cats, flat = IO.owned(st)
held = {}   # item -> six members who hold it in the recommended builds
for n in st.get('team') or []:
    it = (st.get('items') or {}).get(n) or (IB.get(n) or {}).get('item')
    if it: held.setdefault(it, []).append(disp(n))
TYPES = {v: k for k, v in IO.BOOSTERS.items()}
def pill(t): return f'<span class="tp ty-{t.lower()}">{t.title()}</span>'
def row(name, extra=''):
    who = held.get(name)
    return (f'<li class="itr{" used" if who else ""}"><b>{E(name)}</b>{extra}'
            + (f'<span class="itw">{E(", ".join(who))}</span>' if who else '') + '</li>')
h = ''
# v8.4 (30 Nov Vincent): slim Items tab — keep Your Holds, Locked Items, Available Crests, Mega/Z tracker only.
# Boosters / Berries / Other held / Not owned sections removed (~60% token reduction).
if held:
    h += ('<article class="plc"><h3>Your six holds</h3><ul class="itl">' + ''.join(
        f'<li class="itr used"><b>{E(i)}</b><span class="itw">{E(", ".join(w))}</span></li>' for i, w in held.items()) + '</ul></article>')
h += ('<article class="plc"><h3>Crests owned</h3><ul class="itl">'
      + ''.join(row(c) for c in cats.get('Crests', [])) + '</ul></article>')
css = '''<style id="items-css">.itl { list-style: none; margin: 0; padding: 0; display: grid; gap: 4px; font-size: 13px }
.itr { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; padding: 4px 6px; border-radius: 8px; background: var(--panel-2) }
.itr.used { box-shadow: inset 0 0 0 2px var(--accent) } .itr.no b { color: #b3261e; text-decoration: line-through }
.itw { margin-left: auto; font-size: 11.5px; font-weight: 700; color: var(--accent) }
.itr .tp { display: inline-block; padding: 1px 8px; border-radius: 6px; color: #fff; font: 600 11px var(--body) }
</style>'''
# v6 (29 Nov Vincent): locked items banner + Ch9 Crest/Mega/Z tracker
try:
    import json as _j
    _ST_IT = _j.load(open('team/state.json'))
except Exception:
    _ST_IT = {}
_LOCKED_IT = _ST_IT.get('items_locked') or []
_MEGA_IT = _ST_IT.get('items_mega_tracker') or []
_Z_IT = _ST_IT.get('items_z_tracker') or []
_CR_CH9 = _ST_IT.get('crests_ch9_buyable') or []
_crests_owned = (_ST_IT.get('crests_owned') or [])
_locked_banner = ('<article class="plc"><h3>Available vs. Locked items</h3>'
                  '<div class="pmuted">Almost every standard competitive item is AVAILABLE (type boosters, Light Clay, Focus Sash, every type-resist / pinch / Sitrus / Lum berry, Black Sludge, terrain extenders, weather rocks, gems, Rocky Helmet, Eviolite, Heavy-Duty Boots, Weakness Policy, White Herb, Power Herb, Air Balloon, Expert Belt, Muscle Band, Wise Glasses, Metronome, Scope Lens, Razor Claw, Wide Lens, Zoom Lens, Assault Vest).</div>'
                  '<div class="psub">Locked — never recommend</div>'
                  '<ul class="ctr-mv">' + ''.join(f'<span>{E(x)}</span>' for x in _LOCKED_IT) + '</ul></article>')
_tracker = ('<article class="plc"><h3>Special mechanics tracker (up to Chapter 9)</h3>'
            '<div class="psub">Crests — active & best mechanic in Ch. 10</div>'
            '<ul class="ctr-mv">' + ''.join(f'<span class="{"ok" if (x.replace(" Crest","") in _crests_owned) else ""}">{E(x)}</span>' for x in _crests_owned + _CR_CH9) + '</ul>'
            '<div class="psub">Mega Stones — Mega Ring NOT unlocked yet (track only)</div>'
            '<ul class="ctr-mv">' + ''.join(f'<span class="pmuted">{E(x)}</span>' for x in _MEGA_IT) + '</ul>'
            '<div class="psub">Z-Crystals — Z-Ring NOT unlocked yet (Ch. 12 w/ sidequest, else Ch. 15 — track only)</div>'
            '<ul class="ctr-mv">' + ''.join(f'<span class="pmuted">{E(x)}</span>' for x in _Z_IT) + '</ul></article>')
h = _locked_banner + _tracker + h
sec = f'<section aria-labelledby="sitem">\n  <h2 id="sitem">Items</h2>\n{css}<div class="pgrid">{h}</div>\n</section>\n'
page = open(OUT, encoding='utf-8').read()
page = re.sub(r'<section aria-labelledby="sitem">.*?</section>\s*', '', page, flags=re.S)
anchor = page.find('<section aria-labelledby="s1f">')
page = page[:anchor] + sec + page[anchor:] if anchor >= 0 else page.replace('</main>', sec + '</main>')
open(OUT, 'w', encoding='utf-8').write(page)
print('items tab:', {k: len(v) for k, v in cats.items()}, 'held by six:', held)
