"""EXHIBIT 3: The Price Tag (n070-n084) + the BIG evidence board shared with the verdict (hk_verdict.py)."""
from hk_core import *                                            # noqa: F401,F403
from engine.paper import card, T, bars, round_stamp, INK, GREY
from hk_places import forum, HOTEL
from hk_places2 import HOSPITAL
from hk_props import cost_sheet, game_photo, court_paper, FG
from hk_props2 import bill_card, phones_row, mini_buildings, time_cards, tally_sheet, btc_chest, stopwatch, revolut_mark
from hk_ch2 import envelope, det, emo, B
import office25d as OF

# ------------------------------------------------------------------ the BIG evidence board (board space 3200 x 1800, cork)
BW, BH = 3200, 1800
SPOT = {'hotel': (420, 420), 'forum': (900, 380), 'cost': (1500, 520), 'court': (2750, 430), 'env': (1600, 1050),
        'bills': (2150, 520), 'phones': (2250, 1120), 'cards': (2820, 1060), 'mini': (900, 1330), 'chest': (420, 1250),
        'money': (1600, 330), 'watch': (1960, 830), 'stick': (560, 760), 'r': (1180, 980)}
def board_cam(c, cx, cy, z):
    hw, hh = BW / (2 * z), H * BW / (2 * z * W)                    # keep the view on the cork (never past its edge)
    cx = min(max(cx, hw - 40), BW - hw + 40) if hw * 2 < BW + 80 else BW / 2; cy = min(max(cy, hh - 40), BH - hh + 40) if hh * 2 < BH + 80 else BH / 2
    c.translate(W / 2, H / 2); c.scale(z * W / BW * 1.0, z * W / BW * 1.0); c.translate(-cx, -cy)
def _cork(c):
    g(c, -60, -60, BW + 60, BH + 60, '#5A3820', '#3E2414'); g(c, 0, 0, BW, BH, '#C4955F', '#9C6E40')
    rnd = random.Random(4)
    for _ in range(2600): c.drawCircle(rnd.uniform(0, BW), rnd.uniform(0, BH), rnd.uniform(1.5, 4), fp('#7A5230', rnd.randint(40, 110)))
    glow(c, BW / 2, BH * .3, 1600, '#FFD58A', 50)
_CORK = {}
def string(c, a, b, u=1.0, sag=80):
    if u <= 0: return
    (x0, y0), (x1, y1) = SPOT[a] if isinstance(a, str) else a, SPOT[b] if isinstance(b, str) else b
    p = skia.Path(); p.moveTo(x0, y0); mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    n = 24; pts = [((1 - s) ** 2 * x0 + 2 * (1 - s) * s * mx + s * s * x1, (1 - s) ** 2 * y0 + 2 * (1 - s) * s * my + s * s * y1) for s in [i / n * u for i in range(n + 1)]]
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, kit.ink(7, RED))
def pinned(c, key, fn, rot=0, k=1.0):
    x, y = SPOT[key]; c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot); fn(c); c.restore(); OF.pin(c, x, y - 140 * k) if k > .5 else None
def photo(c, w, h, inner, label):
    card(c, 0, 0, w, h, 0, col='#FFFFFF'); c.save(); c.clipRect(skia.Rect(14, 14, w - 14, h - 60)); inner(c, w - 28, h - 74); c.restore()
    T(c, label, w / 2, h - 20, 26, INK, TYPE_FONT, 'center'); c.restore()
def _hotel_pic(c, w, h):
    c.translate(14, 14); g(c, 0, 0, w, h, '#2E3770', '#1E2350'); g(c, w * .25, h * .55, w * .9, h, '#F6F6F9', '#D2D6E2'); g(c, 0, h * .1, w * .18, h * .9, '#0E1020', '#1C2036')
    c.drawCircle(w * .2, h * .5, 6, fp('#BFE4FF'))
def _forum_pic(c, w, h):
    c.translate(14, 14); g(c, 0, 0, w, h, '#1B2130', '#121826')
    for i in range(40): c.drawRect(skia.Rect(8 + (i % 8) * (w - 16) / 8, 40 + (i // 8) * 34, 4 + ((i % 8) + 1) * (w - 16) / 8, 68 + (i // 8) * 34), fp(('#F26B5A', '#7A4AC8', '#2A6EA8')[i % 3]))
def _stick_pic(c, w, h):
    c.translate(14, 14); g(c, 0, 0, w, h, '#16181E', '#0B0C10'); rrect(c, w * .2, h * .4, w * .8, h * .6, 10, fp('#3A3E48')); c.drawCircle(w * .72, h * .5, 6, fp('#BFE4FF'))
def _money_pic(c, w, h):
    c.translate(14, 14); FG.cover_art(c, 0, 0, w, h)
STRINGS = (('hotel', 'forum', 's12'), ('forum', 'cost', 's23'), ('cost', 'court', 's34'), ('cost', 'r', 's_r'), ('bills', 'phones', 's_ph'), ('bills', 'cards', 's_cd'),
                      ('env', 'mini', 's_mini'), ('env', 'stick', 's_stick'), ('env', 'chest', 's_chest'), ('env', 'money', 's_money'), ('cost', 'watch', 's_watch'))
ITEM_KEYS = ('hotel', 'forum', 'stick', 'cost', 'cards', 'bills', 'phones', 'court', 'mini', 'chest', 'money', 'env', 'r', 'watch')
HALF = dict(hotel=(150, 180), forum=(170, 160), stick=(130, 130), cost=(210, 260), cards=(210, 200), bills=(210, 200), phones=(210, 200), court=(190, 230),
            mini=(450, 150), chest=(230, 260), money=(210, 160), env=(210, 140), r=(110, 110), watch=(220, 220))
def _vis(c, key, v):
    """0..1: how much of the item's card is inside the screen (with a 24 px margin). Cards that are cut by the edge fade out, so no text is ever shown sliced."""
    (x, y), (hw, hh) = SPOT[key], HALF[key]; k = max(1.0, v)
    r = c.getTotalMatrix().mapRect(skia.Rect(x - hw * k, y - hh * k, x + hw * k, y + hh * k)); ar = max(1.0, r.width() * r.height())
    L, T, R, B = max(r.left(), 40), max(r.top(), 40), min(r.right(), W - 40), min(r.bottom(), H - 40)
    f = max(0, R - L) * max(0, B - T) / ar
    return clamp((f - .9) / .08)   # a card cut by the edge fades away completely, never shown sliced (QA 13 Dec v4)
def board_items(c, t, st):
    """Strings behind, then every shown item on its own layer: items cut by the screen edge fade out (QA 13 Dec: text sliced at the edges)."""
    for a, b, key in STRINGS: string(c, a, b, st.get(key, 0))
    for key in ITEM_KEYS:
        if st.get(key, 0) <= 0: continue
        al = _vis(c, key, st[key])
        if al <= .02: continue
        sub = {k: v for k, v in st.items() if k not in ITEM_KEYS or k == key}
        if al < .99: c.saveLayerAlpha(None, int(255 * al))
        _items_raw(c, t, sub)
        if al < .99: c.restore()
def _items_raw(c, t, st):
    """st = {item: 0..1 shown} -> draws every pinned item that is shown."""
    if st.get('hotel', 0) > 0: pinned(c, 'hotel', lambda k: photo(k, 300, 330, _hotel_pic, 'EXHIBIT 1'), -4, st['hotel'])
    if st.get('forum', 0) > 0: pinned(c, 'forum', lambda k: photo(k, 340, 300, _forum_pic, 'EXHIBIT 2'), 3, st['forum'])
    if st.get('stick', 0) > 0: pinned(c, 'stick', lambda k: photo(k, 260, 240, _stick_pic, 'THE STICK'), 5, st['stick'])
    if st.get('cost', 0) > 0: pinned(c, 'cost', lambda k: cost_sheet(k, 0, 0, 420, 2, st.get('cost_v', 5e6), -1), 0, st['cost'])
    if st.get('cards', 0) > 0: pinned(c, 'cards', lambda k: (bill_card(k, 0, 0, 'revolut', 420, 3)), 0, st['cards'])
    if st.get('bills', 0) > 0: pinned(c, 'bills', lambda k: bill_card(k, 0, 0, 'uber', 420, -3), 0, st['bills'])
    if st.get('phones', 0) > 0: pinned(c, 'phones', lambda k: (bill_card(k, 0, 0, 'ee', 420, -2)), 0, st['phones'])
    if st.get('court', 0) > 0: pinned(c, 'court', lambda k: court_paper(k, 0, 0, 380, -2, s7=9 if st.get('court7') else -1, srel=9 if st.get('courtrel') else -1), 0, st['court'])
    if st.get('mini', 0) > 0: c.save(); c.translate(*SPOT['mini']); c.scale(st['mini'], st['mini']); g(c, -520, 60, 520, 100, '#6A4A30', '#4E3622', r=8); mini_buildings(c, 0, 60, 900, st.get('coins', (1, 1, 1))); c.restore()
    if st.get('chest', 0) > 0:
        c.save(); c.translate(*SPOT['chest']); c.scale(st['chest'], st['chest']); g(c, -320, 200, 320, 240, '#6A4A30', '#4E3622', r=8); btc_chest(c, 0, 200, 460, st.get('chest_fill', 1.0), st.get('chest_lid', 0.0), t)
        if st.get('chest_q', 0) > 0: q = ease_out(st['chest_q']); c.save(); c.translate(0, -150); c.scale(q, q); c.rotate(-8); rrect(c, -70, -70, 70, 70, 6, fp('#FFE9A8')); text(c, '?', 0, 44, 120, RED, F_TITLE, 'center'); c.restore()
        c.restore()
    if st.get('money', 0) > 0: pinned(c, 'money', lambda k: photo(k, 420, 300, _money_pic, '$3.79B IN ONE DAY'), -2, st['money'])
    if st.get('env', 0) > 0:
        x, y = SPOT['env']; envelope(c, x, y, 420 * st['env'], -4); OF.pin(c, x, y - 120)
        if st.get('env_x', 0) > 0: u = st['env_x']; c.drawLine(x - 230, y - 140, x - 230 + 460 * u, y - 140 + 280 * u, kit.ink(16, RED)); c.drawLine(x + 230, y - 140, x + 230 - 460 * u, y - 140 + 280 * u, kit.ink(16, RED))
    if st.get('r', 0) > 0: c.save(); c.translate(*SPOT['r']); c.scale(st['r'], st['r']); g(c, -110, -110, 110, 110, '#1A1C22', '#0B0C10', r=20); FG.rockstar_logo(c, 0, 0, 1.0); c.restore()
    if st.get('watch', 0) > 0: c.save(); c.translate(*SPOT['watch']); c.scale(st['watch'], st['watch']); stopwatch(c, 0, 0, 220, st.get('secs', 0)); c.restore()
def big_board(c, t, cam, st, actors=None):
    c.save(); board_cam(c, *cam)
    if 'img' not in _CORK:
        s = skia.Surface(BW + 120, BH + 120); k = s.getCanvas(); k.translate(60, 60); _cork(k); _CORK['img'] = s.makeImageSnapshot()
    c.drawImage(_CORK['img'], -60, -60); board_items(c, t, st); c.restore()
    if actors: actors(c)
def bcam(t, keys): k = cam_lerp(t, [(a, dict(x=b[0], y=b[1], zoom=b[2])) for a, b in keys]); return (k['x'], k['y'], k['zoom'])

chapter('n070', 3, 'The Price Tag')

# n070-n071 the cost sheet: $5,000,000 + time cards
T70 = K('n070', dt=-.15)
@shot('E3 cost sheet', T70, trans='dissolve', beats=(T70,) + B('n070', 'cost') + B('n071', 'million', 'hours'))
def e3_cost(c, t):
    v = 5e6 * ease_out(clamp((t - K('n071', 'million', -.5)) / 1.0)) if t > K('n071', 'million', -.5) else 0
    st = dict(hotel=1, forum=1, s12=1, cost=1, cost_v=v)
    big_board(c, t, bcam(t, [(T70, (1500, 700, 1.3)), (K('n071', 'Rockstar', -.2), (1500, 560, 2.2)), (L1('n071'), (1560, 600, 2.0))]), st)
    if t >= K('n071', 'million'): WG.tag(c, 'ROCKSTAR SAYS', 520, 900, ku(t, K('n071', 'million'), .4), rot=-4, size=42)
    if t >= K('n071', 'hours', -.2): c.save(); c.translate(0, 300 * (1 - ku(t, K('n071', 'hours', -.2), .4))); time_cards(c, 1450, 700, 300, 6, 1.0); c.restore(); WG.tag(c, 'THOUSANDS OF HOURS', 1450, 880, ku(t, K('n071', 'hours'), .4), rot=3, size=36)

# n072-n073 one clip with a price tag; a new car next to it
T72 = K('n072', dt=-.1)
def price_tag(c, x, y, s, rot=-8, col_=ORANGE):
    c.save(); c.translate(x, y); c.rotate(rot); c.drawLine(0, -110, 0, -40, kit.ink(4, '#D8D2C2'))
    c.drawPath(path([(-150, -40), (110, -40), (160, 20), (110, 80), (-150, 80)]), fp('#FFF6D8')); c.drawCircle(120, 20, 12, fp('#C9C2B4'))
    text(c, s, -20, 42, 56, col_, F_TITLE, 'center'); c.restore()
def clip_tile(c, x, y, w):
    h = w * .5625; shadow(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 120, 14); g(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, '#F26B5A', '#7A4AC8', r=12)
    c.drawPath(path([(x - 40, y - 50), (x + 60, y), (x - 40, y + 50)]), fp('#FFFFFF'))
@shot('E3 per clip', T72, trans='whip', beats=(T72,) + B('n072', 'every', 'clip'))
def e3_clip(c, t):
    g(c, 0, 0, W, H, '#1B2130', '#121826'); sl = ku(t, T72, .5)
    for i in range(30):
        if i == 12: continue
        x, y = 140 + (i % 6) * 330, 140 + (i // 6) * 200; g(c, x - 140, y - 75, x + 140, y + 75, '#2A3A5A', '#1E2A44', r=10)
    c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', int(150 * sl)))
    clip_tile(c, 140 + 0 * 330 + (960 - 140) * sl, 540 + 80 * sl, 280 + 300 * sl)
    if t >= K('n072', 'every', -.2): price_tag(c, 1320, 480, '$55,000', -8)
    if t >= K('n072', 'clip'): WG.tag(c, 'PER CLIP  ($5M / 90)', 960, 940, ku(t, K('n072', 'clip'), .4), rot=-2, size=40)
T73 = K('n073', dt=-.1)
def sedan(c, x, y, w, colr=('#D8DEE8', '#9AA6B8')):
    s = w / 900; c.save(); c.translate(x, y); c.scale(s, s); contact(c, 0, 0, 460)
    c.drawPath(path([(-450, -40), (-430, -150), (-260, -170), (-160, -290), (180, -290), (300, -170), (430, -150), (450, -40)]), sp(linear(0, -290, 0, -40, [col(colr[0]), col(colr[1])])))
    c.drawPath(path([(-140, -270), (-10, -270), (-10, -175), (-240, -175)]), fp('#2A3A5A')); c.drawPath(path([(10, -270), (170, -270), (270, -175), (10, -175)]), fp('#2A3A5A'))
    for wx in (-270, 270): c.drawCircle(wx, -40, 80, fp('#1A1C22')); c.drawCircle(wx, -40, 38, fp('#B8BEC6'))
    g(c, 400, -130, 448, -100, '#FFF4D6', '#F2D7A2', r=6); c.restore()
@shot('E3 new car', T73, trans='cut', beats=(T73,) + B('n073', 'brand-new', 'Per'))
def e3_car(c, t):
    g(c, 0, 0, W, H, '#2E3770', '#222A5A'); g(c, 0, 820, W, H, '#3A3E58', '#24283E'); glow(c, 960, 300, 1000, '#FFD58A', 50)
    rl = ku(t, K('n073', 'brand-new', -.4), .6); sedan(c, 560 + 1500 * (1 - rl), 880, 760)
    if rl > .8: price_tag(c, 560, 380, '$50,000', -6, '#1B2340')
    clip_tile(c, 1380, 560, 520); price_tag(c, 1380, 330, '$55,000', 6)
    if t >= K('n073', 'Per'): WG.tag(c, 'ONE CLIP > ONE NEW CAR', 960, 140, ku(t, K('n073', 'Per'), .4), rot=-2, size=46)

# n074-n076 the judge's number, $16,700 a clip, MILLIONS
T74 = K('n074', dt=-.1)
def judge_sheet(c, x, y, w, v, rot=-3):
    h = w * 1.1; card(c, x, y, w, h, rot); T(c, 'THE COURT', w * .5, h * .12, w * .07, INK, F_TITLE, 'center'); T(c, "the judge's figure", w * .5, h * .18, w * .045, GREY, F_TYPE, 'center')
    bars(c, w * .08, h * .28, w * .9, 3, 10, seed=5); T(c, 'LOSS', w * .08, h * .64, w * .07, INK, F_TITLE); T(c, '$' + f'{int(v):,}', w * .92, h * .645, w * .085, ORANGE, F_TITLE, 'right'); c.restore()
@shot('E3 judge number', T74, trans='cut', beats=(T74,) + B('n074', 'judge', 'smaller', '$1.5'))
def e3_judge(c, t):
    desk_top(c, t); c.save(); zoom_c(c, 1.0 + .12 * ku(t, T74, 3)); cost_sheet(c, 600, 540, 520, -3, 5e6, -1)
    v = 1.5e6 * ease_out(clamp((t - K('n074', '$1.5', -.4)) / .9)) if t > K('n074', '$1.5', -.4) else 0
    sl = ku(t, K('n074', 'judge', -.3), .4); judge_sheet(c, 1290 + 700 * (1 - sl), 560, 520, v, 4); c.restore()
    if t >= K('n074', '$1.5'): WG.tag(c, 'THE JUDGE', 1290, 960, ku(t, K('n074', '$1.5'), .4), rot=3, size=42)
T75 = K('n075', dt=-.1)
@shot('E3 per clip judge', T75, trans='cut', beats=(T75,) + B('n075', 'Even', '$16,700', 'clip'))
def e3_clip2(c, t):
    g(c, 0, 0, W, H, '#1B2130', '#121826'); c.save(); zoom_c(c, 1.0 + .14 * ku(t, T75, 3.5), 1100, 560); clip_tile(c, 760, 560, 580)
    flip = ku(t, K('n075', '$16,700', -.3), .4); sx = abs(math.cos(flip * math.pi))
    c.save(); c.translate(1300, 440); c.scale(1, max(.02, sx)); price_tag(c, 0, 0, '$55,000' if flip < .5 else '$16,700', 6); c.restore()
    if t >= K('n075', 'Even', -.1): c.save(); c.translate(1500, 820); judge_sheet(c, 0, 0, 300, 1.5e6, 4); c.restore()
    c.restore()
    if t >= K('n075', 'clip'): WG.tag(c, '$1.5M / 90 CLIPS', 760, 940, ku(t, K('n075', 'clip'), .4), rot=-2, size=40)
T76 = K('n076', dt=-.1)
@shot('E3 millions', T76, trans='cut', beats=(T76,) + B('n076', 'wider', 'Either', 'millions'))
def e3_millions(c, t):
    desk_top(c, t); cost_sheet(c, 620, 500, 480, -3, 5e6, -1); judge_sheet(c, 1300, 500, 480, 1.5e6, 3)
    if t >= K('n076', 'wider', -.2):
        k_ = pop_k2(t, K('n076', 'wider', -.2)); c.save(); c.translate(960, 850); c.scale(k_, k_); card(c, 0, 0, 560, 120, -1); T(c, '+ WIDER DAMAGE TO THE BUSINESS', 280, 74, 30, INK, TYPE_FONT, 'center'); c.restore(); c.restore()
    if t >= K('n076', 'millions', -.3):
        u = ku(t, K('n076', 'millions', -.3), .4); c.drawPath(path([(380, 130), (380, 90), (1540, 90), (1540, 130)]), kit.ink(12, GOLD)); c.drawLine(960, 90, 960, 90 - 40 * u, kit.ink(12, GOLD))
        WG.tag(c, 'MILLIONS', 960, 120, u, rot=0, size=52, color=NAVY)

# n077-n081 the other bills on the board
T77 = K('n077', dt=-.1)
@shot('E3 other bills', T77, trans='cut', beats=(T77,) + B('n077', 'only', 'bill'))
def e3_bills(c, t):
    st = dict(hotel=1, forum=1, s12=1, cost=1, s23=1, bills=pop_k2(t, K('n077', 'bill', -.4)), phones=pop_k2(t, K('n077', 'bill', -.25)), cards=pop_k2(t, K('n077', 'bill', -.1)))
    big_board(c, t, bcam(t, [(T77, (1500, 560, 2.0)), (L1('n077') + .2, (1700, 800, 1.15))]), st)
def _bills_state(t, focus):
    return dict(hotel=1, forum=1, s12=1, cost=1, s23=1, bills=1, phones=1, cards=1, mini=1 if focus == 'mini' else 0, coins=(-1, -1, -1))
T78 = K('n078', dt=-.1)
@shot('E3 uber bill', T78, trans='cut', beats=(T78,) + B('n078', 'Uber', 'million'))
def e3_uber(c, t):
    big_board(c, t, bcam(t, [(T78, (2000, 600, 1.5)), (L1('n078'), (2150, 560, 2.3))]), _bills_state(t, 'uber'))
    if t >= K('n078', 'million'): WG.tag(c, 'PROSECUTORS SAY', 1420, 900, ku(t, K('n078', 'million'), .4), rot=-4, size=40)
T79 = K('n079', dt=-.1)
@shot('E3 revolut', T79, trans='whip', beats=(T79,) + B('n079', 'Revolut', 'thousands', 'exposed'))
def e3_revolut(c, t):
    big_board(c, t, bcam(t, [(T79, (2700, 1050, 2.3)), (L1('n079'), (2700, 1080, 2.5))]), _bills_state(t, 'revolut'))
    n = int(8 * clamp((t - K('n079', 'thousands', -.2)) / .8))
    for i in range(n):                                                          # customer cards fan out of the Revolut card
        a = -60 + i * 17; x, y = 960 + math.cos(math.radians(a - 90)) * 0 + i * 60 - 200, 880 - math.sin(math.radians(i * 20)) * 40
        c.save(); c.translate(x, y); c.rotate(a / 3); g(c, -90, -56, 90, 56, '#2A2D34', '#191C1F', r=10); c.drawCircle(-50, -10, 18, fp('#9AA6B8')); rrect(c, -20, -18, 70, -6, 4, fp('#9AA6B8')); rrect(c, -20, 4, 40, 14, 4, fp('#5A6070')); c.restore()
    if t >= K('n079', 'exposed', -.1): WG.tag(c, 'CUSTOMERS\' DATA EXPOSED', 960, 140, ku(t, K('n079', 'exposed', -.1), .4), rot=-2, size=42)
T80 = K('n080', dt=-.1)
@shot('E3 ee phones', T80, trans='cut', beats=(T80,) + B('n080', 'EE', 'hijacked'))
def e3_ee(c, t):
    desk_top(c, t, .6); phones_row(c, 960, 520, 5, 170, 1.0, t)
    for i in range(5):
        ti = K('n080', 'hijacked', -.2) + i * .12
        if t >= ti:
            px = 960 + (i - 2) * 170 * 1.35; k_ = pop_k2(t, ti); c.save(); c.translate(px, 520); c.scale(k_, k_); c.drawLine(-60, -60, 60, 60, kit.ink(18, RED)); c.drawLine(60, -60, -60, 60, kit.ink(18, RED)); c.restore()
    if t >= K('n080', 'EE'): WG.tag(c, 'EE CUSTOMERS', 960, 140, ku(t, K('n080', 'EE'), .4), rot=-2, size=44)
T81 = K('n081', dt=-.1)
@shot('E3 public pays', T81, trans='cut', beats=(T81,) + B('n081', 'public', 'police', 'courts', 'hospital'))
def e3_public(c, t):
    g(c, 0, 0, W, H, '#2E3770', '#222A5A'); g(c, 0, 760, W, H, '#6A4A30', '#4E3622'); glow(c, 960, 300, 1000, '#FFD58A', 60)
    coins = tuple(clamp((t - K('n081', w, -.3)) / .7) if t >= K('n081', w, -.3) else -1 for w in ('police', 'courts', 'hospital'))
    c.save(); zoom_c(c, 1.0 + .06 * ku(t, T81, 4)); mini_buildings(c, 960, 800, 1400, coins); c.restore()
    if t >= K('n081', 'public'): WG.tag(c, 'THE PUBLIC PAYS', 960, 140, ku(t, K('n081', 'public'), .4), rot=-2, size=46)

# n082-n083 the hospital corridor, the incident log
T82 = K('n082', dt=-.1)
@shot('E3 not calm', T82, trans='cut', beats=(T82,) + B('n082', 'Meanwhile', 'calm'))
def e3_hosp(c, t):
    rattle = math.sin(t * 40) * 6 if t >= K('n082', 'calm', -.3) else 0
    cam = cam_lerp(t, [(T82, dict(x=0, y=-40, zoom=1.2)), (L1('n082') + .2, dict(x=0 + rattle, y=-60, zoom=1.7))])
    HOSPITAL.frame(c, t, cam); c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', 120))                       # night
    if t >= K('n082', 'Meanwhile'): WG.tag(c, 'MEANWHILE, LOCKED UP', 960, 140, ku(t, K('n082', 'Meanwhile'), .4), rot=-2, size=42)
T83 = K('n083', dt=-.1)
@shot('E3 incidents', T83, trans='cut', beats=(T83,) + B('n083', 'court', 'dozens', 'injuries'))
def e3_incidents(c, t):
    desk_top(c, t, .6); c.save(); zoom_c(c, 1 + .06 * ku(t, T83, 3)); n = int(36 * clamp((t - K('n083', 'dozens', -.2)) / 1.6))
    card(c, 960, 540, 700, 860, -2, kind='lined'); T(c, 'INCIDENT LOG', 350, 90, 52, INK, F_TITLE, 'center'); T(c, 'secure hospital', 350, 140, 28, GREY, F_TYPE, 'center')
    for i in range(n):
        gx, gy = 90 + (i // 5 % 4) * 140, 240 + (i // 20) * 150; j = i % 5
        if j < 4: c.drawLine(gx + j * 22, gy, gx + j * 22, gy + 90, kit.ink(7, INK))
        else: c.drawLine(gx - 10, gy + 80, gx + 80, gy + 10, kit.ink(7, RED))
    c.restore(); c.restore()
    if t >= K('n083', 'injuries'): WG.tag(c, 'INJURIES + DAMAGE', 1520, 900, ku(t, K('n083', 'injuries'), .4), rot=-4, size=40)

# n084 the detective: EXHIBIT 3 pinned, the empty envelope again
T84 = K('n084', dt=-.1)
@shot('E3 detective', T84, trans='cut', beats=(T84,) + B('n084', 'Millions', 'ransom', 'walk'))
def e3_det(c, t):
    st = dict(hotel=1, forum=1, s12=1, cost=1, s23=1, bills=1, phones=1, cards=1, env=pop_k2(t, K('n084', 'ransom', -.3)), court=pop_k2(t, K('n084', 'walk', -.3)))
    def act(k):
        e = 'suspicious' if t < K('n084', 'walk', -.3) else 'thinking'
        det(k, t, 760, 1130, .95, ['n084'], e, arms=('hold', 'point') if t < K('n084', 'walk', -.3) else ('hold', 'chin'))
    big_board(c, t, bcam(t, [(T84, (1500, 600, 1.4)), (K('n084', 'ransom', -.3), (1420, 880, 1.3)), (L1('n084'), (1650, 760, 1.2))]), st, actors=act)
