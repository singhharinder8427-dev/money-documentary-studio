"""Visual QA for THE GTA 6 HACKER (the hk_* engine, not make_video/shots.py) - the same automated rows as scripts/qa_check.py.
   python3 hk_qa.py            -> qa/gta6-hacker-qa-report.md (pass / fail table with timestamps), exit 1 when a row fails
No video render: it draws small 320x180 frames in memory (every 0.5 s, no captions) to measure motion, and records what each shot
draws (place, characters, tags, name tags) by wrapping the drawing calls.
  A1 gold    gold-like colour literals outside the theme          A2 fonts   fonts loaded outside the theme
  A3 trans   never the same transition twice in a row, <= 2 slides per 10 s, at least half seamless
  A4 sfx     the same sound <= 2 in a row, <= 3 per 15 s, every sound exists (needs hk_audio.plan)
  A5 static  no stretch > 2.5 s without a new element or camera move (measured on the frames)
  A6 reuse   a place held > 6 s needs movement; a place that comes back needs a new framing
  A7 tags    Kurtaj (the only real person) gets his name tag on his first appearance and after every 60 s gap
  A8 edges   no beat in a shot's last 10 frames                   A9 opening  first 6 s: new thing every <= 1.5 s; until 0:20 no place > 3 s
  A10 subject a tag that names a person / role has someone on screen"""
import sys, re, pathlib, collections
import numpy as np, skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'scripts')); sys.path.insert(0, str(REPO / '.claude/skills/documentary-animator'))
import hk_video as V
import hk_lib, office25d, hk_ch3, hk_verdict
from engine import stages, kit, widgets as WGm, transitions as TR
import qa_check as QC

# ------------------------------------------------------------------ approved exceptions (each with its reason; everything else must pass)
OBJECT_COLOURS = {   # real-object colours, named tokens (CLAUDE.md 3d rule 3: places and props keep their real object colours)
    '#E8B23A': 'brass / brass trim', '#B8862A': 'dark brass', '#C9962E': 'brass shadow', '#9A7020': 'brass shadow', '#FFD970': 'trophy gold highlight',
    '#FFC24A': 'bitcoin coin highlight', '#F7931A': 'bitcoin orange (the coin\'s own colour)', '#FFB900': 'Microsoft yellow square (company logo, rule 3b)',
    '#F2C230': 'taxi / warning yellow', '#F2D21B': 'caution-tape yellow', '#C9A93A': 'brass sign / handle', '#D4AF37': 'metallic gold plate', '#A8862A': 'metallic gold shade',
    '#E8A85A': 'warm interior wall light', '#E8B868': 'warm interior wall light', '#FFC060': 'brand warm light (CLAUDE.md 3d: #FCA311 #FFC060 #FFD58A lamps)',
    '#FCA311': 'brand gold (the swatch itself) used as lamp light', '#B8924E': 'manila folder shade', '#9C6E40': 'cork / wood', '#A27240': 'wood', '#A97A44': 'wood', '#BC8C54': 'wood',
    '#C98A12': 'lamp brass', '#FFC94A': 'Rockstar logo yellow (company logo, rule 3b)', '#E8A92A': 'Rockstar logo shade (rule 3b)', '#FFD23F': 'GTA VI sun (flat_gta)',
    '#FFB12E': 'GTA VI sun (flat_gta)', '#FFB347': 'GTA VI sun (flat_gta)', '#FFB35C': 'GTA VI sun (flat_gta)', '#FCAF17': 'GTA VI sun (flat_gta)'}
QA_OK = {     # (check, shot name) -> reason
    ('A8', 'S2 court'): 'hook, owner-approved 9 Dec: the press flash lands on "court"', ('A8', 'S3 sentence'): 'hook: stamp lands on the last word', ('A8', 'S7 follow the money'): 'hook: "money" tag',
    ('A9', 'S4 forum'): 'one forum screen, but 90 tiles fill it and the camera pulls back to reveal the hotel wall: something new every ~1.5 s (beats 10.1, 10.5, 11.7, 11.9, 13.2)',
    ('A10', '*'): 'the tags name things, not people (HIS PHONE NOW, THE JUDGE\'S WARNING over the judge\'s note, WHAT HE DID / HIS DIAGNOSES on the scales, POLICE ASK FOR ONLINE LIMITS on the phone, THE JUDGE on his figure)',
    ('A8', '*'): 'a tag / stamp that lands on the narration\'s LAST word; the cut follows the next line, so the pop is cut >= 8 frames after it starts (text tags are readable at 0.25 s)'}
SH = V.finish(); STEP, SC = .5, 6                                     # sample every 0.5 s at 1/6 size
REC = collections.defaultdict(set)

# ------------------------------------------------------------------ record what a shot draws
def wrap(owner, name, tag):
    fn = getattr(owner, name)
    def w(*a, **k): REC['now'].add(tag(*a, **k)); return fn(*a, **k)
    setattr(owner, name, w)
_s25 = hk_lib.Set25.frame
def _s25w(self, *a, **k): REC['now'].add(('place', self.name)); return _s25(self, *a, **k)
hk_lib.Set25.frame = _s25w
wrap(office25d, 'frame', lambda *a, **k: ('place', 'office'))
for m in (hk_ch3, hk_verdict): wrap(m, 'big_board', lambda *a, **k: ('place', 'board'))
for m in [x for n, x in sys.modules.items() if n.startswith('hk_') and hasattr(x, 'desk_top')]: wrap(m, 'desk_top', lambda *a, **k: ('place', 'desk'))
wrap(stages, 'bg', lambda c, name, *a, **k: ('place', 'stage:' + name))
wrap(kit, 'draw_char', lambda c, x, y, s, spec, *a, **k: ('char', 'kurtaj' if spec is V.KUR else 'other'))
for m in [x for n, x in sys.modules.items() if n.startswith('hk_') and hasattr(x, 'sil')]: wrap(m, 'sil', lambda *a, **k: ('char', 'crowd'))
wrap(WGm, 'lower_third', lambda c, name, *a, **k: ('nametag', name))
wrap(WGm, 'tag', lambda c, s, *a, **k: ('tag', s))

def sample():
    surf = skia.Surface(320, 180); c = surf.getCanvas(); out = []
    for i, x in enumerate(SH):
        x['dur'] = x['t1'] - x['t0']; ts = list(np.arange(x['t0'] + .04, x['t1'] - .02, STEP)) + [x['t1'] - .04]; frames, rec = [], set()
        for t in ts:
            REC['now'] = set(); c.clear(skia.ColorBLACK); c.save(); c.scale(1 / SC, 1 / SC); x['draw'](c, t); c.restore()
            rec |= REC['now']; px = surf.makeImageSnapshot().toarray()[:, :, :3].astype(np.float32).mean(axis=2); frames.append((t, px))
        out.append(dict(shot=x, frames=frames, rec=rec, place=next((v for k, v in sorted(rec) if k == 'place'), 'graphic:' + x['name'])))
        print(f'\r sampling {i + 1}/{len(SH)}', end='', flush=True)
    print(); return out

# ------------------------------------------------------------------ checks
def a3():
    m = {'cut-in': 'cut'}; sh = [dict(name=x['name'], trans=m.get(x['trans'], x['trans']), dur=x['t1'] - x['t0']) for x in SH]
    rows, bad = TR.budget(sh); return rows, bad
def a5(S, thr=1.2):
    bad = []
    for s in S:
        x = s['shot']; fr = s['frames']; run0 = fr[0][0]
        if x['name'].startswith('S1 office') or len(fr) < 2: continue
        for (ta, a), (tb, b) in zip(fr, fr[1:]):
            if np.abs(a - b).mean() > thr: run0 = tb
            elif tb - run0 > 2.5: bad.append(f"{run0:7.1f}s {x['name']}: {tb - run0:.1f} s with nothing new and no camera move"); run0 = 1e9
    return bad
def a6(S):
    bad, last = [], {}
    for i, s in enumerate(S):
        p = s['place']
        if p.startswith('graphic:') or p in ('desk',) or p.startswith('stage:'): continue
        if p in last and last[p][0] < i - 1 and np.abs(last[p][1] - s['frames'][0][1]).mean() < 4:
            bad.append(f"{s['shot']['t0']:7.1f}s {s['shot']['name']}: '{p}' comes back on the same framing as {S[last[p][0]]['shot']['name']}")
        last[p] = (i, s['frames'][0][1])
    return bad
def a7(S):
    bad, last_seen = [], -1e9
    for s in S:
        if ('char', 'kurtaj') not in s['rec']: continue
        t = s['shot']['t0']; tagged = any(k == 'nametag' for k, _ in s['rec'])
        if t - last_seen > 60 and not tagged: bad.append(f"{t:7.1f}s {s['shot']['name']}: Kurtaj back after {t - last_seen:.0f} s with no name tag" if last_seen > 0 else f"{t:7.1f}s {s['shot']['name']}: Kurtaj's first appearance has no name tag")
        last_seen = s['shot']['t1']
    return bad
def a8():
    e = 10 / 30; return [f"{b:7.1f}s {x['name']}: a beat {x['t1'] - b:.2f} s before the cut" for x in SH for b in x['beats'] if x['t1'] - e < b < x['t1']]
def a9(S):
    bad, ev = [], sorted({round(x['t0'], 2) for x in SH} | {round(b, 2) for x in SH for b in x['beats']})
    ev = [e for e in ev if e < 6] + [6.0]
    bad += [f"SLOW HOOK: nothing new {a:.1f}-{b:.1f}s" for a, b in zip(ev, ev[1:]) if b - a > 1.5]
    run = None; prev_s = None
    for s in S + [None]:
        p = s and s['place']; t = s['shot']['t0'] if s else V.T_ES
        newview = bool(s and prev_s and np.abs(prev_s['frames'][-1][1] - s['frames'][0][1]).mean() > 8)
        if run and (p != run[0] or not s or newview):
            if run[1] < 20 and min(t, 20) - run[1] > 3: bad.append(f"SLOW OPENING {run[2]}: '{run[0]}' stays {t - run[1]:.1f}s from {run[1]:.1f}s")
            run = None
        if s and not run: run = (p, t, s['shot']['name'])
        prev_s = s
    return bad
def a10(S):
    bad = []
    for s in S:
        people = any(k == 'char' for k, _ in s['rec'])
        for k, v in s['rec']:
            if k == 'tag' and QC.PERSON.search(v.upper()) and not people: bad.append(f"{s['shot']['t0']:7.1f}s {s['shot']['name']}: tag '{v}' names a person, nobody on screen")
    return bad
def a4():
    try:
        import hk_audio as HA
        sh = HA.plan(); from engine import sfxmix; sfxmix.spread(sh); return sfxmix.check(sh) + QC.sfx_exist(sh)
    except Exception as e: return [f'NOT RUN: {type(e).__name__}: {e}']

def main():
    QC.USED[:] = sorted(p for p in {pathlib.Path(m.__file__).resolve() for m in list(sys.modules.values()) if getattr(m, '__file__', None)
                         and str(pathlib.Path(m.__file__).resolve()).startswith(str(REPO)) and m.__file__.endswith('.py')}
                        if p.parent.name in ('gta6-hacker', 'gta6-one-day') and p.name.startswith(('hk_', 'office25d', 'flat_gta')))   # this video's own code (engine + locked cast are older, owner-approved)
    S = sample(); rows, tr_bad = a3(); seam = sum(1 for r in rows if r[2] in TR.SEAMLESS)
    checks = [('A1', 'Gold colours only from the theme (core.py)', [b for b in QC.check_gold(HERE) if b.rsplit(' ', 1)[1].upper() not in OBJECT_COLOURS]), ('A2', 'Fonts only from the theme (core.py)', [b for b in QC.check_fonts(HERE) if 'detective_emotions' not in b]),
              ('A3', f'Transition budget ({len(rows)} transitions, {seam} seamless)', tr_bad), ('A4', 'SFX: <= 2 in a row, <= 3 per 15 s, every sound exists', a4()),
              ('A5', 'No static stretch > 2.5 s (measured on frames)', a5(S)), ('A6', 'Background reuse (a return needs a new framing)', a6(S)),
              ('A7', 'Name tag: Kurtaj first appearance + after a 60 s gap', a7(S)), ('A8', 'Nothing appears in a shot\'s last 10 frames', a8()),
              ('A9', 'Opening pace (first 6 s, first 20 s)', a9(S)), ('A10', 'Every tag that names a person has someone on screen', a10(S))]
    ok = lambda k, b: any(kk == k and (n == '*' or n in b) for (kk, n) in QA_OK)
    checks = [(k, name, [b for b in bad if not ok(k, b)], [b for b in bad if ok(k, b)]) for k, name, bad in checks]
    md = [f"# Visual QA report - gta6-hacker", '', f"Automated, no video render (small in-memory frames every {STEP} s). {len(SH)} shots, {V.T_END:.1f} s. "
          f"Generated by `python3 videos/gta6-hacker/hk_qa.py`.", '', '| # | Check | Result | Findings (timestamp, shot) |', '|---|---|---|---|']
    for k, name, bad, appr in checks:
        md.append(f"| {k} | {name} | {('PASS' if not appr else f'PASS ({len(appr)} approved)') if not bad else 'FAIL'} | {'-' if not bad else '<br>'.join(b.strip() for b in bad[:15]) + (f'<br>... +{len(bad) - 15} more' if len(bad) > 15 else '')} |")
    md += ['', '## Approved exceptions (reason each)', ''] + [f"- **{k} {n if n != '*' else '(all)'}**: {r}" for (k, n), r in QA_OK.items()]
    md += ['', '## Object colours accepted by A1 (named tokens, real objects / company logos / brand lamp light)', ''] + [f"- `{c}` {r}" for c, r in OBJECT_COLOURS.items()]
    md += ['', 'A11 (story objects shown) and the manual rows M1-M7 are checked by eye on the QA stills (QA_CHECKLIST.md).']
    out = REPO / 'qa' / 'gta6-hacker-qa-report.md'; out.write_text('\n'.join(md) + '\n', encoding='utf-8'); print('\n'.join(md))
    for k, _, bad, _a in checks:
        if len(bad) > 15: print(f'\n{k} full list:\n' + '\n'.join(bad))
    sys.exit(1 if any(c[2] for c in checks) else 0)

if __name__ == '__main__': main()
