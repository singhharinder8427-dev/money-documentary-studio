"""Visual QA - code checks that need NO render (owner, 4 Dec 2026, "Full fix pass + permanent QA upgrade", Part E).

Run from the repo root (PowerShell or bash):
    python scripts/qa_check.py videos/jho-low
Append --final to also require reviewed proof frames in out/scene-review (see SCENE_QUALITY.md).
Writes qa/<video>-qa-report.md (a pass / fail table with timestamps) and prints it. Exit code 1 when anything fails.
Never renders a frame. The frame checks (contact sheets, scale, calm backgrounds, gold strip, typewriter font, dialogue
staging) are MANUAL and need stills: ask the owner before making them (QA_CHECKLIST.md, Visual QA Checklist).

Automated checks (each row of the report):
  A1 gold     gold-like colour literals outside the theme (engine/core.py is the only place a gold may be defined)
  A2 fonts    font files / typefaces loaded outside the theme (engine/core.py)
  A3 trans    transition budget: same type twice in a row, > 2 slides in 10 s, < half seamless, any slide inside a dialogue
  A4 sfx      the same SFX file > 2 times in a row or > 3 times in 15 s (after engine/sfxmix.spread, i.e. what the mix plays)
  A5 static   any stretch > 2.5 s inside a shot with no new element (beat) and no camera move
  A6 reuse    one background held > 6 s with no camera move; a place that comes back (not straight after) on the same framing
  A7 tags     an important character's first appearance has no name + role lower-third
  A8 edges    an element that appears in a shot's last 10 frames (visible < 12 frames before the cut)
  A9 engine   the older engine checks (opening pace, counter boxes, stage repeats) from engine/beats.py + make_video
  A10 subject a tag that names a person or role ("A BROKER...", "DENIES WRONGDOING") in a shot with nobody on screen
  A11 shown   the line names a story object we have a prop for (cake, gavel, jet...) but the shot (or its neighbours) never draws it
  (The QA stills add the layout probe - engine/layout_probe.py, out/qa_layout.txt: covered faces, tags overlapping, props piling up,
   items cut at the frame edge or under the caption, props over typed text.)
"""
import os, re, sys, json, colorsys, pathlib, contextlib, io

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / '.claude/skills/documentary-animator'
FPS = 30


def gold_like(r, g, b):
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return 30 <= h * 360 <= 52 and s >= .55 and v >= .55


USED = []    # filled in main(): every repo .py file the video's build really imports (so old experiments do not count)


def code_files(video):
    return [p for p in USED if p.name != 'core.py' and p != pathlib.Path(__file__).resolve()]


def check_gold(video):
    bad = []
    hexre = re.compile(r"['\"]#([0-9A-Fa-f]{6})['\"]"); rgbre = re.compile(r"Color\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)")
    for p in code_files(video):
        for n, line in enumerate(p.read_text(encoding='utf-8', errors='replace').splitlines(), 1):
            if line.lstrip().startswith('#'): continue
            for m in hexre.finditer(line):
                r, g, b = (int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4))
                if gold_like(r, g, b): bad.append(f"{p.relative_to(ROOT)}:{n} #{m.group(1)}")
            for m in rgbre.finditer(line):
                r, g, b = (int(x) for x in m.groups())
                if max(r, g, b) <= 255 and gold_like(r, g, b): bad.append(f"{p.relative_to(ROOT)}:{n} rgb{(r, g, b)}")
    return bad


def check_fonts(video):
    """Fail on (a) any font loaded straight from a file / the system outside core.py, (b) any font file name that is not a theme font."""
    from engine.core import FONTS_BY_FILE
    bad = []
    load = re.compile(r"MakeFromName\(|MakeFromFile\(|MakeFromData\(|matchFamily|Typeface\(['\"]"); name = re.compile(r"['\"]([\w.-]+\.(?:ttf|otf))['\"]")
    for p in code_files(video):
        for n, line in enumerate(p.read_text(encoding='utf-8', errors='replace').splitlines(), 1):
            if line.lstrip().startswith('#'): continue
            if load.search(line): bad.append(f"{p.relative_to(ROOT)}:{n} loads a font itself: {line.strip()[:70]}")
            for f in name.findall(line):
                if f not in FONTS_BY_FILE: bad.append(f"{p.relative_to(ROOT)}:{n} font outside the theme: {f}")
    return bad


def sfx_exist(sh):
    """Every SFX name must be a code sound (engine/audio.SFX), a run / bed, or a file in assets/sfx (else the mix would crash)."""
    from engine import audio as AU
    lib = {p.stem for p in (ROOT / 'assets/sfx').rglob('*') if p.is_file()}; bad = []
    for x in sh:
        for ev in x.get('sfx', ()):
            n = ev[1]
            if n.startswith('amb:') or n in ('flips', 'ring', 'steps') or n in AU.SFX or (n.startswith('lib:') and n[4:] in lib): continue
            bad.append(f"{x['t0'] + ev[0]:7.1f}s {x['name']}: unknown sound '{n}'")
    return bad


def cam_moves(x):
    """[(start, end)] of every camera move in a shot (Cam keys: (t, zoom, at, move) - the move ENDS at t)."""
    out = []
    for k in x.get('cam') or []:
        if len(k) == 4 and k[3] > .05: out.append((max(0.0, k[0] - k[3]), k[0]))
    return out


def check_static(sh, limit=2.5):
    bad = []
    for x in sh:
        d = x['dur']
        if x['name'].startswith(('chapter', 'title', 'endscreen', 'outro')): continue      # locked title / chapter / end-screen animations
        pts = sorted({0.0, d} | {b for b in x.get('beats', ()) if 0 < b < d} | {a for a, *_ in x.get('sfx', ()) if 0 < a < d})
        busy = cam_moves(x)
        for a, b in zip(pts, pts[1:]):
            # remove the parts of the gap that a camera move covers, then look at what is left
            free, cur = [], a
            for s, e in sorted(busy):
                if e <= cur or s >= b: continue
                if s > cur: free.append((cur, s))
                cur = max(cur, e)
            if cur < b: free.append((cur, b))
            for s, e in free:
                if e - s > limit: bad.append(f"{x['t0'] + s:7.1f}s {x['name']}: {e - s:.1f} s with no new element and no camera move")
    return bad


def check_reuse(sh):
    bad, run, last = [], None, {}
    for i, x in enumerate(sh):
        if x['name'].startswith(('chapter', 'title', 'endscreen', 'outro')): run = None; continue   # locked brand animations
        st = getattr(x['draw'], 'set_name', None) or getattr(x['draw'], 'stage', None)
        cam = x.get('cam'); frame = (round(cam[0][1], 2), tuple(cam[0][2])) if cam else (round(x.get('zoom', (1.0, 1.0))[0], 2), (960, 540))
        if st and run and run[0] == st: run = (st, run[1], run[2] + x['dur'], run[3] or bool(cam_moves(x)))
        else:
            if run and run[2] > 6 and not run[3]: bad.append(f"{run[1]:7.1f}s {run[0]}: held {run[2]:.1f} s with no camera move")
            run = (st, x['t0'], x['dur'], bool(cam_moves(x))) if st else None
            if st in last and last[st][0] < i - 1 and last[st][1] == frame:
                bad.append(f"{x['t0']:7.1f}s {x['name']}: {st} comes back on the same framing as {sh[last[st][0]]['name']}")
        if st: last[st] = (i, frame)
    if run and run[2] > 6 and not run[3]: bad.append(f"{run[1]:7.1f}s {run[0]}: held {run[2]:.1f} s with no camera move")
    return bad


def statements(src):
    """Top-level shot statements of build(): (first line number, text)."""
    out, cur, ln = [], [], 0
    for n, line in enumerate(src.splitlines(), 1):
        if re.match(r"    (scene|stage|card|multi|dialogue|chapter)\(", line):
            if cur: out.append((ln, '\n'.join(cur)))
            cur, ln = [line], n
        elif cur and (line.startswith('     ') or not line.strip()): cur.append(line)
        else:
            if cur: out.append((ln, '\n'.join(cur))); cur = []
    if cur: out.append((ln, '\n'.join(cur)))
    return out


def check_tags(video, sh):
    """A character counts as important when the video tags it anywhere (LT / lt=). Its FIRST shot must carry the tag."""
    src = (video / 'shots.py').read_text(encoding='utf-8')
    var = dict(re.findall(r"^\s+(\w+) = act\('(\w+)'", src, re.M))
    order = [x['name'] for x in sh]
    whos = lambda t: set(re.findall(r"act\('(\w+)'", t)) | set(re.findall(r"who='(\w+)'", t)) | {w for v, w in var.items() if re.search(rf"\b{v}\b", t)}
    tagged = lambda t: 'LT(' in t or "lt=(" in t
    st = statements(src); important = set()
    for _, t in st:
        if tagged(t): important |= whos(t) if "lt=(" not in t else set(re.findall(r"who='(\w+)'[^)]*lt=\(", t)) | whos(t) & set(var.values())
    seen, bad = set(), []
    for ln, t in st:
        for w in sorted(whos(t) & important - seen):
            seen.add(w)
            if not tagged(t):
                lid = re.search(r"'(n\d{3})'", t); lid = lid.group(1) if lid else '?'
                t0 = next((x['t0'] for x in sh if x['name'] == lid), None)
                bad.append(f"{t0 or 0:7.1f}s {lid} (shots.py:{ln}): first appearance of '{w}' has no name tag")
    return bad


PERSON = re.compile(r"\b(BROKER|TRADER|BANKER|AGENT|ANALYST|OFFICER|POLICE|JUDGE|CLERK|GUEST|SAVER|TAXPAYERS?|INVESTORS?|PEOPLE|MAN|WOMAN|GUY|"
                    r"HE|HIM|HIS|SHE|HER|DENIES|ACCUSED|CONVICTED|WORKERS?|CEO|PM|PRIME MINISTER)\b")
HAS_PERSON = re.compile(r"act\(|who=|silhouette|walker\(|dialogue\(|Actor\(|crowd|draw_char")


def check_subjects(video, sh):
    src = (video / 'shots.py').read_text(encoding='utf-8'); bad = []
    for ln, t in statements(src):
        if HAS_PERSON.search(t): continue
        for tag in re.findall(r"\b(?:tg|TG)\(['\"]([^'\"]+)['\"]", t):
            if PERSON.search(tag.upper()):
                lid = re.search(r"'(n\d{3})'", t); lid = lid.group(1) if lid else '?'
                t0 = next((x['t0'] for x in sh if x['name'] == lid), 0)
                bad.append(f"{t0:7.1f}s {lid} (shots.py:{ln}): tag '{tag}' names a person but nobody is on screen")
    return bad


GENERIC = {'card', 'text', 'tag', 'rect', 'poly', 'flag', 'stamp', 'grad', 'seal', 'window', 'floor', 'stack', 'logo', 'sign', 'mark', 'line', 'frame', 'glow', 'shadow', 'paper'}


def check_shown(video, sh):
    import ast
    names = set()
    for f in [*video.glob('*props*.py'), SKILL / 'engine/paper.py', SKILL / 'engine/props_btc.py']:
        try: tree = ast.parse(f.read_text(encoding='utf-8'))
        except Exception: continue
        names |= {n.name for n in tree.body if isinstance(n, ast.FunctionDef) and not n.name.startswith('_')}
    vocab = {}
    for n in names:
        words = n.split('_')
        if len(words) == 1 and n not in GENERIC and len(n) > 2: vocab[n] = n
        elif len(words) == 2 and words[1] not in GENERIC and len(n) > 5: vocab[n.replace('_', ' ')] = n
    st = statements((video / 'shots.py').read_text(encoding='utf-8'))
    order = [x['name'].split('_')[0] for x in sh]
    blocks = {}
    for ln, t in st:
        for lid in set(re.findall(r"'(n\d{3})'", t)): blocks.setdefault(lid, []).append((ln, t))
    script = json.loads((video / 'script.json').read_text(encoding='utf-8'))
    bad = []
    for l in script['lines']:
        lid = l.get('id', ''); txt = (l.get('text') or '').lower()
        if lid not in blocks: continue
        i = order.index(lid) if lid in order else -1
        near = ' '.join(t for x in {lid, order[i - 1] if i > 0 else '', order[i + 1] if 0 <= i < len(order) - 1 else ''} for _, t in blocks.get(x, ()))
        for word, fn in vocab.items():
            if re.search(rf"\b{word}s?\b", txt) and not re.search(rf"\b{fn}\b", near):
                t0 = next((x['t0'] for x in sh if x['name'] == lid), 0)
                bad.append(f"{t0:7.1f}s {lid}: the line says '{word}' but the shot never draws it ({fn})")
    return bad


def check_edges(sh):
    bad, edge = [], 10 / FPS
    for x in sh:
        d = x['dur']
        for b in x.get('beats', ()):
            if d - edge < b < d: bad.append(f"{x['t0'] + b:7.1f}s {x['name']}: element at {b:.2f}s is on screen only {round((d - b) * FPS)} frames before the cut")
    return bad


def main():
    video = (ROOT / (sys.argv[1] if len(sys.argv) > 1 else 'videos/jho-low')).resolve()
    final = '--final' in sys.argv[2:]
    if final:
        from scene_review import check as check_review
    sys.path.insert(0, str(SKILL)); os.chdir(video); sys.argv = ['make_video.py']
    import make_video as M
    from engine import transitions as TR, sfxmix, beats as B
    with contextlib.redirect_stdout(io.StringIO()): tl, sh = M.shot_list()
    USED[:] = sorted({pathlib.Path(m.__file__).resolve() for m in list(sys.modules.values()) if getattr(m, '__file__', None)
                      and str(pathlib.Path(m.__file__).resolve()).startswith(str(ROOT)) and m.__file__.endswith('.py')} | {video / 'shots.py'})
    rows, tr_bad = TR.budget(sh)
    eng = B.opening(sh) + B.counter_boxes((video / 'shots.py').read_text(encoding='utf-8'))
    with contextlib.redirect_stdout(io.StringIO()): M.stage_repeats(sh)
    eng += [l for l in (M.OUT / 'qa_stages.txt').read_text(encoding='utf-8').splitlines() if l.startswith('REPEAT')]
    seam = sum(1 for r in rows if r[2] in TR.SEAMLESS)
    checks = [('A1', 'Gold colours only from the theme (core.py)', check_gold(video)),
              ('A2', 'Fonts only from the theme (core.py)', check_fonts(video)),
              ('A3', f'Transition budget ({len(rows)} transitions, {seam} seamless)', tr_bad),
              ('A4', 'SFX: <= 2 in a row, <= 3 per 15 s, every sound exists', sfxmix.check(sh) + sfx_exist(sh)),
              ('A5', 'No static stretch > 2.5 s', check_static(sh)),
              ('A6', 'Background reuse (> 6 s needs a move; a return needs a new angle)', check_reuse(sh)),
              ('A7', 'Name tag on first appearance', check_tags(video, sh)),
              ('A8', 'Nothing visible < 12 frames at a shot edge', check_edges(sh)),
              ('A9', 'Engine checks (opening pace, counter boxes, stage repeats)', eng),
              ('A10', 'Every tag that names a person has that person on screen', check_subjects(video, sh)),
              ('A11', 'Story objects the line names are shown (cake, gavel, jet...)', check_shown(video, sh))]
    if final:
        issues = []
        try:
            check_review(video / 'out' / 'scene-review', len(sh))
        except (OSError, ValueError) as exc:
            issues.append(str(exc))
        checks.append(('A12', 'Current visual review evidence for every shot', issues))
    total = sum(x['dur'] for x in sh)
    md = [f"# Visual QA report - {video.name}", '', f"Automated, no render. {len(sh)} shots, {total:.1f} s. Generated by `python scripts/qa_check.py videos/{video.name}`.", '',
          '| # | Check | Result | Findings (timestamp, shot) |', '|---|---|---|---|']
    for k, name, bad in checks:
        md.append(f"| {k} | {name} | {'PASS' if not bad else 'FAIL'} | {'-' if not bad else '<br>'.join(b.strip() for b in bad[:12]) + (f'<br>... +{len(bad) - 12} more' if len(bad) > 12 else '')} |")
    md += ['', '## Manual checks (need stills - ask the owner before rendering any)', '',
           '| # | Check | Result |', '|---|---|---|'] + [f"| M{i} | {m} | WAITING (stills not approved yet) |" for i, m in enumerate(
           ['Contact sheets: first / middle / last frame of every shot', 'Scale: characters vs furniture (SCALE_REFERENCE.md), feet on the floor, contact shadow',
            'Calm, textured background behind every explainer / number / diagram', 'Gold strip: every gold on screen matches the brand swatch (no darkened gold)',
            'Typewriter font (Special Elite) on every typed card', 'Dialogue: one room, camera moves between speakers, listener reacts, tag on first line',
            'First / last 10 frames of every shot: no stray light, flash or half-drawn element'], 1)]
    out = ROOT / 'qa' / f'{video.name}-qa-report.md'; out.parent.mkdir(exist_ok=True); out.write_text('\n'.join(md) + '\n', encoding='utf-8')
    print('\n'.join(md)); print(f"\n-> {out.relative_to(ROOT)}")
    for k, _, bad in checks:
        if len(bad) > 12: print(f"\n{k} full list:\n" + '\n'.join(bad))
    sys.exit(1 if any(b for _, _, b in checks) else 0)


if __name__ == '__main__':
    main()
