"""Core of THE GTA 6 HACKER video (THE DIRTY DOLLAR FILES, case 002): real word times (timing.json from owner_voice.py), captions,
the shot registry, case-file chapter cards, the end screen, transitions, check / qa / still / render. Shots live in hk_video.py (hook)
and hk_ch1..hk_ch4.py + hk_verdict.py."""
import sys, json, math, re, random, time, pathlib, subprocess
import skia
from hk_lib import *                                             # noqa: F401,F403
from engine.core import TYPE_FONT
import office25d as OF
from engine.cast import CAST
sys.path.insert(0, str(REPO / 'characters')); from detective_emotions import EMOTIONS as EMO

DET, KUR = CAST['detective'], CAST['kurtaj']
OF.EXHIBITS = False                                              # clean board: this case pins its own exhibits
S = json.loads((HERE / 'script.json').read_text(encoding='utf-8')); LINES = S['lines']; TEXT = {l['id']: l['text'] for l in LINES}
FPS = 30

# ------------------------------------------------------------------ word times (estimate, or timing.json from the real voice)
def _estimate(wpm=155, gap=.1, t0=.4):
    def wl(w): return .55 + .1 * len(re.sub(r'[^A-Za-z0-9]', '', w))
    def br(w): return .55 if w[-1] in '.?!' else (.3 if w[-1] in ',:;' else 0.0)
    allw = [w for l in LINES for w in l['text'].split()]; unit = (len(allw) / wpm * 60) / sum(wl(w) + br(w) for w in allw)
    lines, words, t = {}, [], t0
    for l in LINES:
        ws = l['text'].split(); a = t
        for i, w in enumerate(ws):
            d = wl(w) * unit; words.append([w, round(t, 3), round(t + d * .92, 3)]); t += d
            if i < len(ws) - 1: t += br(w) * unit
        lines[l['id']] = dict(t0=round(a, 3), dur=round(t - a, 3)); t += gap + br(ws[-1]) * unit * .5
    return dict(lines=lines, words=words, estimate=True)
TIM = json.loads((HERE / 'timing.json').read_text()) if (HERE / 'timing.json').exists() else _estimate()
WORDS = TIM['words']; _START = {}; _n = 0
for l in LINES: _START[l['id']] = _n; _n += len(l['text'].split())
_norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def L0(lid): return TIM['lines'][lid]['t0']
def L1(lid): return TIM['lines'][lid]['t0'] + TIM['lines'][lid]['dur']
def K(lid, word=None, dt=0.0, n=1):
    """Start time of `word` (n-th match) in line lid (or the line start)."""
    if word is None: return L0(lid) + dt
    ws = WORDS[_START[lid]:_START[lid] + len(TEXT[lid].split())]; k = 0
    for w in ws:
        if _norm(w[0]).startswith(_norm(word)):
            k += 1
            if k == n: return w[1] + dt
    raise KeyError(f'{word} not in {lid}')
T_VOICE = round(L1('n120') + .5, 2)                               # the last word + its 0.4 s hold
T_ES = round(T_VOICE + 1.6, 2)                                   # CASE CLOSED holds, then the end screen
T_END = round(T_ES + 10.0, 2)                                    # The Coin end screen, 10 s (LOCKED)

def talking(t, lids):
    """Detective mouth from the word times (he is the narrator): open on word onsets, closed between words / lines."""
    for lid in lids:
        for w in WORDS[_START[lid]:_START[lid] + len(TEXT[lid].split())]:
            if w[1] <= t < w[2]: p = (t - w[1]) / max(.05, w[2] - w[1]); return 'mid' if p < .35 else ('open' if p < .6 else 'flat')
    return None

# ------------------------------------------------------------------ captions (brand: white Barlow, ink stroke, spoken word gold)
def _caps():
    out = []
    for l in LINES:
        ws = WORDS[_START[l['id']]:_START[l['id']] + len(l['text'].split())]; cur = []
        for w in ws:
            cur.append(w)
            if w[0][-1] in ',.?!' or len(cur) >= 6: out.append(cur); cur = []
        if cur: out.append(cur)
    return out
CAPS = _caps()
def captions(c, t):
    for i, grp in enumerate(CAPS):
        t1 = CAPS[i + 1][0][1] if i + 1 < len(CAPS) else grp[-1][2] + .6
        if grp[0][1] - .05 <= t < min(t1, grp[-1][2] + .6):
            f = skia.Font(F_LABEL, 58); s = ' '.join(w[0] for w in grp); x = 960 - f.measureText(s) / 2
            st = kit.ink(12, '#07091A'); st.setStrokeJoin(skia.Paint.kRound_Join)
            for w in grp:
                colr = GOLD if w[1] <= t < w[2] + .05 else WHITE
                c.drawString(w[0] + ' ', x, 1030, f, st); c.drawString(w[0] + ' ', x, 1030, f, fp(colr)); x += f.measureText(w[0] + ' ')
            return

# ------------------------------------------------------------------ tag safety (QA 13 Dec v3: tags sat on the captions and ran off the screen edges)
_ORIG_TAG = WG.tag
TAG_SAFE = [True]                                                    # off during whip pans (both shots slide off-screen on purpose)
def _safe_tag(c, s, x, y, u, rot=-6, hang=None, size=40, color=NAVY):
    if TAG_SAFE[0]:
        m = c.getTotalMatrix(); inv = skia.Matrix()
        if m.invert(inv):
            f = skia.Font(F_LABEL, size); w = f.measureText(s.upper()) + 70; h = size * 1.5
            r = m.mapRect(skia.Rect(x - w / 2 - 8, y - h / 2 - 12, x + w / 2 + 8, y + h / 2 + 14)); dx = dy = 0
            if r.bottom() > 962: dy = 962 - r.bottom()
            elif r.top() < 16: dy = 16 - r.top()
            if r.right() > 0 and r.left() < W:
                if r.left() < 24: dx = 24 - r.left()
                elif r.right() > W - 24: dx = W - 24 - r.right()
            if dx or dy:
                p = m.mapXY(x, y); q = inv.mapXY(p.x() + dx, p.y() + dy); x, y = q.x(), q.y()
    return _ORIG_TAG(c, s, x, y, u, rot, hang, size, color)
WG.tag = _safe_tag

# ------------------------------------------------------------------ HUD helpers
def dtag(c, t, t0, s, t1=1e9):
    if t0 <= t < t1 + .3: a = clamp((t1 + .3 - t) / .3); c.saveLayerAlpha(None, int(255 * a)); WG.date_tag(c, s, clamp((t - t0) / .6)); c.restore()
def name_tag(c, t, t0, name, role, t1=1e9):
    if t0 <= t < t1 + .3: a = clamp((t1 + .3 - t) / .3); c.saveLayerAlpha(None, int(255 * a)); WG.lower_third(c, name, role, clamp((t - t0) / .6), y=760); c.restore()

# ------------------------------------------------------------------ shots
SHOTS = []
def shot(name, t0, trans='cut', beats=()):
    def deco(fn): SHOTS.append(dict(name=name, t0=t0, trans=trans, draw=fn, beats=beats)); return fn
    return deco

def desk_top(c, t, light=1.0):
    """Top-down view of the detective's desk: wood grain, the lamp's warm light pool, a coffee ring, a pen, the magnifier."""
    g(c, 0, 0, W, H, '#7A4E30', '#5A3620'); rnd = random.Random(9)
    for k in range(60):
        y = rnd.uniform(0, H); p = skia.Path(); p.moveTo(-50, y)
        p.cubicTo(500, y + rnd.uniform(-30, 30), 1300, y + rnd.uniform(-30, 30), 1980, y + rnd.uniform(-20, 20)); c.drawPath(p, kit.ink(rnd.uniform(1, 3), '#4A2C18', 70))
    glow(c, 1500, 180, 700 * light, '#FFD58A', 70)
    c.drawCircle(1620, 820, 70, kit.ink(6, '#3A2212', 90)); c.drawCircle(1620, 820, 54, fp('#3A2212', 30))
    c.save(); c.translate(260, 900); c.rotate(-20); g(c, -150, -9, 150, 9, '#1B2340', '#0B1230', r=8); c.drawRect(skia.Rect(-40, -10, -20, 10), fp(GOLD)); c.restore()


def pop_k2(t, t0, d=.3):
    """Pop-in that GROWS from 0 with a small overshoot (easeOutBack). Before 13 Dec it jumped to full size in one frame - the 'glitchy animation'."""
    u = clamp((t - t0) / d)
    if u <= 0: return 0
    return 1.0 if u >= 1 else 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2
def ku(t, t0, d=.5): return ease(clamp((t - t0) / d))                     # eased 0..1 from t0 over d
def zoom_c(c, z, cx=960, cy=540): c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)

def typed(c, s, t, t0, dur=1.2, y=150, size=64, gold_words=(), t1=1e9):
    """Typed text card on a frosted navy strip across the top of the scene (Special Elite, typewriter pace)."""
    if not (t0 <= t < t1 + .3): return
    a = clamp((t - t0) / .2) * clamp((t1 + .3 - t) / .3); c.saveLayerAlpha(None, int(255 * a))
    f = skia.Font(TYPE_FONT, size); w = min(1700, f.measureText(s) + 120); h = size * 1.7
    r = skia.RRect.MakeRectXY(skia.Rect(960 - w / 2, y - h / 2, 960 + w / 2, y + h / 2), 18, 18)
    c.drawRRect(r, fp('#000000', 110, blur=18)); c.drawRRect(r, fp('#0B1230', 215)); c.drawRRect(r, kit.ink(4, GOLD))
    WG.text_card(c, s, t - t0, gold_words, bg=None, size=size, color=WHITE, dur=dur, box=(960 - w / 2, y - h / 2, 960 + w / 2, y + h / 2), tf=TYPE_FONT)
    c.restore()

def monitor(c, r, t, glow_c='#BFE4FF'):
    """A dark office around a big monitor (screen rect r); returns nothing - draw the screen contents after it."""
    g(c, 0, 0, W, H, '#151B3A', '#0B1230'); glow(c, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, 1100, glow_c, 45)
    g(c, r[0] - 26, r[1] - 26, r[2] + 26, r[3] + 40, '#16181E', '#0B0C10', r=14)
    g(c, (r[0] + r[2]) / 2 - 90, r[3] + 40, (r[0] + r[2]) / 2 + 90, H + 10, '#1A1C22', '#0E0F13')

def desk_top(c, t, light=1.0):
    """Top-down view of the detective's desk: wood grain, the lamp's warm light pool, a coffee ring, a pen."""
    g(c, 0, 0, W, H, '#7A4E30', '#5A3620'); rnd = random.Random(9)
    for k in range(60):
        y = rnd.uniform(0, H); p = skia.Path(); p.moveTo(-50, y)
        p.cubicTo(500, y + rnd.uniform(-30, 30), 1300, y + rnd.uniform(-30, 30), 1980, y + rnd.uniform(-20, 20)); c.drawPath(p, kit.ink(rnd.uniform(1, 3), '#4A2C18', 70))
    glow(c, 1500, 180, 700 * light, '#FFD58A', 70)
    c.drawCircle(1620, 820, 70, kit.ink(6, '#3A2212', 90)); c.drawCircle(1620, 820, 54, fp('#3A2212', 30))
    c.save(); c.translate(260, 900); c.rotate(-20); g(c, -150, -9, 150, 9, '#1B2340', '#0B1230', r=8); c.drawRect(skia.Rect(-40, -10, -20, 10), fp(GOLD)); c.restore()

# ------------------------------------------------------------------ chapter cards: case-file tabs (CLAUDE.md 4a: 0.6 in + 2.5 hold + 0.4 out)
CHAPS = []                                                       # (t0, 'EXHIBIT 1', 'THE HOTEL ROOM')
def chapter(lid, n, title):
    CHAPS.append((lambda: K(lid, dt=-.15), f'EXHIBIT {n}', title.upper()))
CH_IN, CH_HOLD, CH_OUT = .6, 2.6, .4
def chapter_overlay(c, t):
    for t0, ex, title in CHAPS:
        if not (t0 <= t < t0 + CH_IN + CH_HOLD + CH_OUT): continue
        u = t - t0; a_in = ease(clamp(u / CH_IN)); a_out = 1 - ease(clamp((u - CH_IN - CH_HOLD) / CH_OUT))
        c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', int(150 * a_in * a_out)))
        y = 540 + 620 * (1 - a_in) - 620 * (1 - a_out)                 # the folder slides up in, and on up out
        c.save(); c.translate(960, y); c.rotate(-2 * a_in)
        fw, fh = 1180, 470; ft = skia.Font(F_TITLE, 96); ts = min(96, 96 * 1040 / max(ft.measureText(title), 1)); ft = skia.Font(F_TITLE, ts)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-fw / 2 + 10, -fh / 2 + 22, fw / 2 + 10, fh / 2 + 22), 20, 20), fp('#000000', 120, blur=22))
        tab = path([(-fw / 2 + 40, -fh / 2), (-fw / 2 + 70, -fh / 2 - 80), (-fw / 2 + 470, -fh / 2 - 80), (-fw / 2 + 500, -fh / 2)])
        c.drawPath(tab, fp('#C9A46A')); g(c, -fw / 2, -fh / 2, fw / 2, fh / 2, '#E3C48D', '#C9A46A', r=18)
        c.drawString(ex, -fw / 2 + 95, -fh / 2 - 22, skia.Font(TYPE_FONT, 50), fp('#0B1230'))
        c.drawRect(skia.Rect(-fw / 2 + 60, -70, fw / 2 - 60, -64), fp('#0B1230', 60))
        c.drawString(title, -ft.measureText(title) / 2, 40, ft, fp('#0B1230'))
        c.drawRect(skia.Rect(-260, 82, 260, 90), fp(GOLD))
        c.drawString('THE DIRTY DOLLAR FILES  -  CASE No. 002', -360, 170, skia.Font(TYPE_FONT, 34), fp('#5A4426'))
        c.restore()

# ------------------------------------------------------------------ end screen (LOCKED style A "The Coin", branding/end_screens.py)
_ES = {}
def end_screen(c, t):
    if 'a' not in _ES:
        sys.path.insert(0, str(REPO / 'branding')); from end_screens import draw_a; _ES['a'] = draw_a
    _ES['a'](c, t)
# ------------------------------------------------------------------ assemble
def finish():
    for s in SHOTS: s['t0'] = s['t0']() if callable(s['t0']) else s['t0']
    SHOTS.sort(key=lambda s: s['t0'])
    for a, b in zip(SHOTS, SHOTS[1:]): a['t1'] = b['t0']
    SHOTS[-1]['t1'] = T_ES
    for i, x in enumerate(CHAPS): CHAPS[i] = (x[0]() if callable(x[0]) else x[0],) + x[1:]
    for s in SHOTS: s['beats'] = sorted(b() if callable(b) else b for b in s['beats'])
    prev = None                                                          # QA A3: never the same transition type twice in a row (cuts and cut-ins do not count)
    for i, s in enumerate(SHOTS):
        k = s['trans']
        if i == 0 or k in ('cut', 'cut-in'): continue
        if k == prev:
            nxt = next((x['trans'] for x in SHOTS[i + 1:] if x['trans'] not in ('cut', 'cut-in')), None)
            s['trans'] = next(o for o in ('whip', 'through', 'flash', 'dissolve') if o not in (prev, nxt, k))
        prev = s['trans']
    return SHOTS
TR_LEN = {'dissolve': .35, 'through': .3, 'whip': .3, 'flash': .2}
def shot_at(t):
    for i, s in enumerate(SHOTS):
        if s['t0'] <= t < s['t1']: return i
    return len(SHOTS) - 1 if t >= SHOTS[-1]['t0'] else None
def _blend(c, t, prev, cur, k, kind):
    if kind == 'whip':
        TAG_SAFE[0] = False
        try: _whip(c, t, prev, cur, k)
        finally: TAG_SAFE[0] = True
    else:
        prev['draw'](c, min(t, prev['t1'] - 1e-3)); c.saveLayerAlpha(None, int(255 * ease(k))); cur['draw'](c, t); c.restore()
def _whip(c, t, prev, cur, k):
    e = ease(k); bl = 40 * math.sin(math.pi * k); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(bl + .01, .01)))
    c.save(); c.translate(-W * e, 0); prev['draw'](c, min(t, prev['t1'] - 1e-3)); c.restore()
    c.save(); c.translate(W * (1 - e), 0); cur['draw'](c, t); c.restore(); c.restore()
def frame(c, t):
    c.clear(skia.ColorBLACK); i = shot_at(t)
    if i is None: return
    s = SHOTS[i]; L = TR_LEN.get(s['trans'], 0)
    if i > 0 and L and t - s['t0'] < L: _blend(c, t, SHOTS[i - 1], s, (t - s['t0']) / L, s['trans'])
    else: s['draw'](c, t)
    chapter_overlay(c, t)
    if t >= T_ES - .5:                                                   # fade to the end screen
        if t >= T_ES: end_screen(c, t - T_ES)
        else: c.drawRect(skia.Rect(0, 0, W, H), fp('#000000', int(255 * clamp((t - T_ES + .5) / .5))))
    if t < T_VOICE + .2: captions(c, t)

def check(a=0.0, z=None):
    s = skia.Surface(W, H); c = s.getCanvas(); errs = []; z = z or T_END
    for i in range(int(a * 4), int(z * 4)):
        t = i / 4
        try: frame(c, t)
        except Exception as e:
            import traceback; errs.append((t, repr(e), traceback.format_exc().splitlines()[-3]))
    print(f'{int((z - a) * 4)} frames, {len(errs)} errors'); [print(e) for e in errs[:10]]
def qa(a=0.0, z=1e9, tag='all'):
    out = HERE / 'previews' / 'qa'; out.mkdir(parents=True, exist_ok=True)
    ts = []
    for s in [s for s in SHOTS if a <= s['t0'] < z]: ts += [(s['name'], x) for x in (s['t0'] + .02, (s['t0'] + s['t1']) / 2, s['t1'] - .04)]
    cols = 3; tw, th = 640, 360; sheet = skia.Surface(cols * tw, ((len(ts) + cols - 1) // cols) * (th + 30)); k = sheet.getCanvas(); k.clear(col('#111111'))
    f = skia.Font(F_LABEL, 22); big = skia.Surface(W, H)
    for i, (nm, t) in enumerate(ts):
        frame(big.getCanvas(), t); x, y = (i % cols) * tw, (i // cols) * (th + 30)
        k.save(); k.translate(x, y + 30); k.scale(tw / W, th / H); k.drawImage(big.makeImageSnapshot(), 0, 0); k.restore()
        k.drawString(f'{nm}  t={t:.2f}', x + 8, y + 22, f, fp('#FFFFFF'))
    p = out / f'qa_{tag}.jpg'; sheet.makeImageSnapshot().save(str(p), skia.kJPEG); print(p, 'T_END', T_END, 'estimate' if TIM.get('estimate') else 'real voice')
    for s in [s for s in SHOTS if a <= s['t0'] < z]: print(f"{s['name']:24s} {s['t0']:6.2f} -> {s['t1']:6.2f}  ({s['t1'] - s['t0']:.2f}s) {s['trans']:8s} beats {['%.2f' % b for b in s['beats']]}")
def still(ts):
    s = skia.Surface(W, H)
    for t in ts: frame(s.getCanvas(), float(t)); p = HERE / 'previews' / f'still_{float(t):.2f}.png'; s.makeImageSnapshot().save(str(p), skia.kPNG); print(p)
def render():
    out = HERE / 'out'; out.mkdir(exist_ok=True); mix = HERE / 'audio' / 'mix.wav'
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
    if mix.exists(): cmd += ['-i', str(mix), '-c:a', 'aac', '-b:a', '320k', '-shortest']
    cmd += ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-b:v', '24M', '-preset', 'medium', str(out / 'gta6_hacker.mp4')]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); s = skia.Surface(W, H); a = time.time()
    for i in range(int(T_END * FPS)):
        frame(s.getCanvas(), i / FPS); p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait(); print('rendered', out / 'gta6_hacker.mp4', f'{time.time() - a:.0f}s')

