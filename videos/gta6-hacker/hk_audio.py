"""Sound mix for the FULL video -> audio/mix.wav (48 kHz, loudnorm -14 LUFS via engine audio.mix).
   python3 hk_audio.py            (after owner_voice.py; needs audio/narration.wav + timing.json; no video render)
Layers (the sound never stops, CLAUDE.md 4e):
  voice   the owner's ElevenLabs narrator (tightened, voice chain), music ducks under it
  music   engine bed: suspense (noir case-file mood) all the way, the soft "ending" theme from "So who really paid?" with the resolving chord on
          "Case closed", then the warm end-screen bed under The Coin (10 s)
  beds    room tone under the places: hotel / server / hospital hum, crowd murmur at the court steps + the launch store + press
  SFX     a sound on every transition (matched to its motion), a pop on every beat, and sounds found by SCANNING the drawn shots (small in-memory
          frames, no render): counters (ticks, then ding = gold / low tone = loss), stamps (thud), typed cards (keys), name tags (ping),
          date tags (click), press flashes (shutter), plus the hand-placed ones below (cell door, hospital lock, clock, calendar pages, phone buzz)
All variety rules of engine/sfxmix (<= 2 in a row, <= 3 per 15 s) are applied before the mix."""
import sys, json, pathlib
import numpy as np, skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]; sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import audio as A, sfxmix, widgets as WGm
import hk_video as V, hk_core as HC
SR = A.SR; SHOTS = V.finish(); K, L0, L1, T_END = V.K, V.L0, V.L1, V.T_END
SCAN = HERE / 'audio' / 'scan_events.json'

TRANS = {'whip': ('whoosh', -.08, .9), 'through': ('lib:whoosh-deep', -.1, .35), 'dissolve': ('lib:whoosh-memory', -.05, .22),
         'flash': ('lib:camera-shutter', -.05, .4), 'cut-in': ('lib:click-transition', 0, .25)}
BEDS = [('hotel', 'hum', .30), ('bedroom', 'hum', .30), ('server', 'hum', .45), ('hospital', 'hum', .25), ('fit to face', 'hum', .25), ('locked', 'hum', .2), ('detective hospital', 'hum', .25),
        ('court', 'murmur', .30), ('walks out', 'murmur', .35), ('free', 'murmur', .35), ('launch store', 'murmur', .35), ('in hands', 'murmur', .30), ('TV grid', 'murmur', .2),
        ('arrest', 'murmur', .2), ('uber office', 'hum', .2), ('stranger', 'hum', .2), ('studio', 'hum', .2)]

def scan():
    """Draw every shot every 0.15 s at 1/12 size with the sound-bearing helpers wrapped; return {shot name: [(abs t, kind, arg)]}."""
    import sys as _s
    rec = []; now = [0.0]
    def wrap(owner, name, kind, arg=lambda *a, **k: None, key=None):
        fn = getattr(owner, name)
        def w(*a, **k): rec.append((now[0], kind, arg(*a, **k), key and key(*a, **k))); return fn(*a, **k)
        w._wrapped = True; setattr(owner, name, w)
    mods = [m for n, m in list(_s.modules.items()) if n.startswith('hk_') or n in ('office25d',)]
    wrap(WGm, 'counter', 'counter', lambda c, x, y, v0, v1, u, unit='$', loss=False, *a, **k: bool(loss), key=lambda c, x, y, v0, v1, u, *a, **k: (round(v1), round(v0)))
    wrap(WGm, 'lower_third', 'nametag', key=lambda c, name, *a, **k: name)
    wrap(WGm, 'date_tag', 'datetag', key=lambda c, s, *a, **k: s)
    for m in mods:
        for nm, kind in (('slam_stamp', 'stamp'), ('round_stamp', 'stamp'), ('typed', 'typed'), ('press', 'press')):
            if hasattr(m, nm) and not getattr(getattr(m, nm), '_wrapped', False):
                kk = lambda c, s, *a, **k: s
                wrap(m, nm, kind, arg=(lambda c, t, flash_t=(), **k: tuple(flash_t)) if nm == 'press' else (lambda *a, **k: None), key=None if nm == 'press' else kk)
    out = {}; surf = skia.Surface(160, 90); c = surf.getCanvas()
    for x in SHOTS:
        seen = set(); ev = []; t = x['t0'] + .02
        while t < x['t1'] - .02:
            now[0] = t; del rec[:]; c.clear(skia.ColorBLACK); c.save(); c.scale(1 / 12, 1 / 12)
            try: x['draw'](c, t)
            finally: c.restore()
            for tt, kind, arg, key in rec:
                if kind == 'press':
                    for f in (arg or ()):
                        if ('f', round(f, 2)) not in seen: seen.add(('f', round(f, 2))); ev.append((f, 'shutter', None))
                    continue
                kk = (kind, str(key)) if kind != 'counter' else ('counter', str(key)[:0] or x['name'], arg)
                if kk not in seen: seen.add(kk); ev.append((tt, kind, arg))
            t += .15
        out[x['name']] = ev
        print(f'\r scanning {len(out)}/{len(SHOTS)}', end='', flush=True)
    print(); return out

def special():
    """hand-placed sounds: (shot name) -> [(abs time, sound, dur, gain)]"""
    return {
        'S1b case file': [(V.T_S1B, 'paper', None, .7), (V.T_S1B + .3, 'stamp', None, .8)],
        'S2 court': [(K('n002', 'leaked', -.2), 'lib:thud-heavy', None, .35)],
        'S4 forum': [(K('n004', 'stole'), 'lib:typing-keyboard', 1.2, .25)],
        'S5 hotel': [(K('n005', 'stick', -.35), 'lib:whoosh-short', None, .35)],
        'S7 follow the money': [(K('n007', 'follow', -.2), 'lib:swish-jump', None, .3)],
        'E1 hijacked phones': [(K('n015', 'hijacked', -.2), 'buzz', None, .5)],
        'E1 bank code': [(K('n016', 'code', -.1), 'lib:message', None, .35)] if True else [],
        'E2 24 hours': [(HC.K('n041', dt=0), 'lib:clock-ticking', 3.0, .45)],
        'E2 locked up': [(K('n054', 'locked', -.3), 'lib:thud-heavy', .8, .6)],
        'E4 hospital unlocks': [(K('n085', 'lifted', -.1), 'lib:menu-select', None, .5), (K('n085', 'lifted', .2), 'lib:thud-heavy', .6, .4)],
        'E4 four years': [(K('n103', 'four', -.3), 'flips', 1.0, .5)],
        'E4 a week in': [(K('n090', 'week', -.1), 'page', None, .8)],
        'E4 999 message': [(K('n088', '999', -.3), 'lib:ping', None, .35), (K('n088', 'mocking', .1), 'lib:message', None, .35)],
        'E4 TV grid': [(K('n095', 'millions', -.5), 'lib:data-loading', 1.2, .3)],
        'E4 in hands': [(K('n098', 'Finally', -.2), 'lib:crowd-shocked', 1.5, .2)],
        'E4 trophy': [(K('n097', 'biggest', -.3), 'lib:chaching', 1.0, .3)],
        'E4 free': [(K('n107', 'biggest'), 'shutter', None, .5), (K('n107', 'Free', -.1), 'stamp', None, .7)],
        'E4 on file': [(K('n093', 'file', -.2), 'lib:thud-heavy', .6, .4)],
        'V ransoms': [(K('n112', 'cent', -.2), 'lib:pencil', None, .5)],
        'V case closed': [(K('n120', 'closed', -.05), 'stamp', None, .9)],
        'V bitcoin claim': [(K('n117', 'Still', -.2), 'lib:thud-heavy', .6, .3)],
        'V two minutes': [(K('n119', 'pace', -.1), 'lib:clock-ticking-fast', 2.8, .4)],
    }

def plan(events=None):
    ev_all = events if events is not None else (json.loads(SCAN.read_text()) if SCAN.exists() else {})
    sp = special()
    for x in SHOTS:
        ev = []
        if x['trans'] in TRANS: nm, dt, gg = TRANS[x['trans']]; ev.append((dt, nm, None, gg))
        used = []
        for t, nm, d, gg in sp.get(x['name'], []):
            if not (x['t0'] - .5 <= t <= x['t1']): continue
            ev.append((t - x['t0'], nm, d, gg)); used.append(t - x['t0'])
        for t, kind, arg in ev_all.get(x['name'], []):
            r = t - x['t0']
            if kind == 'counter':
                ev.append((r, 'lib:digital-counting-short', None, .3)); ev.append((r + 1.05, 'low_tone' if arg else 'ding', None, .5)); used += [r, r + 1.05]
            elif kind == 'stamp': ev.append((r, 'stamp', None, .8)); used.append(r)
            elif kind == 'typed': ev.append((r, 'lib:typing-keyboard', 1.1, .22)); used.append(r)
            elif kind == 'nametag': ev.append((r + .05, 'lib:ping', None, .3)); used.append(r)
            elif kind == 'datetag': ev.append((r, 'lib:click-transition', None, .25)); used.append(r)
            elif kind == 'shutter': ev.append((r, 'shutter', None, .5)); used.append(r)
        for b in x['beats']:
            r = b - x['t0']
            if .25 < r < x['dur'] - .05 and not any(abs(r - u) < .3 for u in used): ev.append((r, 'pop', None, .45))
        x['sfx'] = ev
    # thin: the same sound at most 3 times in any 15 s (rule A4)
    allv = sorted(((x['t0'] + e[0], i, x) for x in SHOTS for i, e in enumerate(x['sfx'])), key=lambda z: z[0])
    seen, drop = {}, []
    for t, i, x in allv:
        nm = x['sfx'][i][1]; L = [u for u in seen.get(nm, []) if t - u < 15]
        if len(L) >= 3: drop.append((x, i)); continue
        L.append(t); seen[nm] = L
    for x, i in drop: x['sfx'][i] = None
    for x in SHOTS: x['sfx'] = [e for e in x['sfx'] if e]
    return SHOTS

def build():
    n = int((T_END + 1) * SR)
    for x in SHOTS: x['dur'] = x['t1'] - x['t0']
    v = np.zeros(n); nar = A.voice_chain(A.load(str(HERE / 'audio' / 'narration.wav')), 'narrator'); ref = A.rms(nar)
    A.add(v, nar, V.TIM.get('offset', .4))
    e = int(T_END * SR)
    T_V, T_E = HC.T_VOICE, HC.T_ES; t_pay = L0('n111') - .3
    mu = np.zeros(n)
    A.add(mu, A.music([(0, t_pay, 'suspense'), (t_pay, T_E + .4, 'ending')], T_E + .4), 0)       # suspense -> soft ending theme, the resolving chord on "Case closed"
    A.add(mu, A.music_endscreen(T_END - T_E), T_E)
    fo = int(.8 * SR); mu[e - fo:e] *= np.linspace(1, 0, fo); mu[e:] = 0
    mu *= (ref * 10 ** (-10 / 20)) / (A.rms(mu[:e]) + 1e-9)
    sfx = np.zeros(n); plan(); sfxmix.spread(SHOTS); plays = {}
    def hit(clip, t, g=1.0, name=''):
        k = plays.get(name, 0); plays[name] = k + 1; r, gg = sfxmix.jitter(name, k)
        if r != 1.0: clip = np.interp(np.arange(0, len(clip) - 1, r), np.arange(len(clip)), clip)
        A.add(sfx, clip, max(0.0, t), g * gg)
    for x in SHOTS:
        for e_ in x['sfx']:
            tr, name = e_[0], e_[1]; d = e_[2] if len(e_) > 2 else None; g = (e_[3] if len(e_) > 3 else None) or 1.0
            if name == 'flips': A.add(sfx, A.page_flips(d or 1.0), x['t0'] + tr, g); continue
            hit(A.lib(name[4:], d) if name.startswith('lib:') else A.SFX[name](), x['t0'] + tr, g, name)
        for key, kind, gg in BEDS:
            if key.lower() in x['name'].lower(): A.add(sfx, A.room_tone(kind, x['dur'] + .3), x['t0'], gg); break
    A.add(sfx, A.boom(), K('n102', 'Seven', -.05), .3)
    rn = int(1.2 * SR); tt = np.arange(rn) / rn; A.add(sfx, A.bp(A.noise(rn), 600, 6000) * tt ** 2 * .5, max(0, L0('n007') - 1.2), .4)   # riser into "Follow the money"
    A.add(sfx, A.lib('riser-suspense', 3.0), max(0, L0('n111') - 2.4), .3)                              # riser into "who really paid?"
    A.add(sfx, A.sound_logo(), T_E + .3, .5)                                                             # the brand sound when The Coin lands
    print(A.mix(v[:e], mu[:e], sfx[:e], str(HERE / 'audio' / 'mix.wav'), music_gain=1.0, sfx_gain=.3, duck=.3))
    print('\n'.join(sfxmix.check(SHOTS)) or 'SFX variety: ok (max 2 in a row, max 3 in 15 s)')

if __name__ == '__main__':
    if '--scan' in sys.argv or not SCAN.exists():
        ev = scan(); SCAN.write_text(json.dumps({k: [list(e) for e in v] for k, v in ev.items()})); print('scan saved', sum(len(v) for v in ev.values()), 'events')
    if '--scan-only' not in sys.argv: build()
