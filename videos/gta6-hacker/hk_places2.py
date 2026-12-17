"""Places batch 2 for the GTA 6 hacker video (flat-vector 2.5D, CLAUDE.md 3d / 3f; each = Set25 from hk_lib).

STREET - an Oxfordshire residential street at night (2021-2022). Checklist (English suburb): a row of red-brick semi-detached houses
  with dark slate roofs, brick chimneys + clay pots, a TV aerial, white PVC front doors with a glass fanlight, a ground-floor bay window
  (warm lit curtains), upstairs sash windows; ONE upstairs window glowing cold monitor-blue (the teenager's room); low brick garden
  walls with hedges, wheelie bins (green / black), a short driveway with a parked hatchback, pavement + kerb, a quiet road (no centre
  line), a lamp post with a warm light pool, distant rooftops + a church spire on the skyline (Oxfordshire), moon, stars.
  live: street_lights(c, t) twinkles windows; police(c, t, on) = blue police lights washing the house fronts (the arrest, n052).
MEASUREMENTS (SCALE_REFERENCE.md, px per cm at the floor line): STREET 0.82 (person s=.25 on the pavement y=842; door 170 px = 203 cm,
  lamp 460 px = 5.6 m); BEDROOM back wall 2.8 (door 560 px = 2.0 m, desk top 75 cm, screens 34 cm), him seated s=.95 via sit_char(seat_y=846);
  HOSPITAL end wall 1.67 (door 308 px), a person standing at floor y gets s = .5 * (y - 470) / 230 (y=960 -> s~1.05);
  CROWN dock s=.42 on y=860, judge s=.5 seated behind the bench (feet hidden), jury box front ~110 cm.
BEDROOM - Kurtaj's room (2021, n009-n010): single bed with a dark duvet, desk on the right wall with THREE monitors (screens drawn live:
  `screens(c, t, kind)`), gaming chair, RGB strip under the desk, posters, curtains drawn, a door on the left with warm hall light under
  it (the dad scene, n024), cables, an energy-drink can, a mug. The desk front is the FRONT layer (hides his legs when he sits)."""
import math, random, skia
from hk_lib import *                                             # noqa: F401,F403

def sit_char(c, x, seat_y, s, spec, **kw):
    """a SEATED cast character: head top 88 cm above the seat (SCALE_REFERENCE: s=1 -> 3.3 px/cm), legs clipped at the seat line
    (the chair seat in a front layer covers the hips). Used for chairs / benches / the dock bench."""
    head_top = seat_y - 88 * 3.3 * s; feet = head_top + 561 * s
    c.save(); c.clipRect(skia.Rect(-4000, -4000, 8000, seat_y + 30 * s)); kit.draw_char(c, x, feet, s, spec, **kw); c.restore()
BRICK = ('#8E4632', '#6E3324'); SLATE = ('#2C3046', '#1C1F30'); PVC = '#ECEEF2'

# ================================================================== STREET (night)
def _street_sky(c):
    g(c, -OX, -OY, LW - OX, 700, '#0B1230', '#3A2E6E'); g(c, -OX, 700, LW - OX, LH - OY, '#1A1C3E', '#1A1C3E')
    rnd = random.Random(7)
    for _ in range(120): c.drawCircle(rnd.uniform(-OX, LW - OX), rnd.uniform(-OY, 420), rnd.uniform(.8, 2.0), fp('#FFFFFF', rnd.randint(60, 180)))
    c.drawCircle(1620, 150, 44, fp('#FFF4D6')); glow(c, 1620, 150, 200, '#FFF2C8', 40)
    # distant rooftops + a church spire (Oxfordshire skyline)
    p = skia.Path(); p.moveTo(-OX, 640); x = -OX
    rnd = random.Random(3)
    while x < LW - OX:
        w = rnd.uniform(70, 140); h = rnd.uniform(20, 70); p.lineTo(x, 640 - h); p.lineTo(x + w * .5, 640 - h - 30); p.lineTo(x + w, 640 - h); x += w
    p.lineTo(LW - OX, 700); p.lineTo(-OX, 700); p.close(); c.drawPath(p, fp('#1A1C3E'))
    c.drawPath(path([(300, 640), (300, 470), (318, 330), (336, 470), (336, 640)]), fp('#1A1C3E'))   # spire
    for k in range(40):
        if k % 3: c.drawRect(skia.Rect(-200 + k * 58, 600 + (k % 4) * 10, -192 + k * 58, 608 + (k % 4) * 10), fp('#FFC060', 150))

def _semi(c, x0, lit=(True, False, False, True), blue=False):
    """One pair of semi-detached houses, 620 wide, ground at y=780."""
    W_, y0, y1 = 620, 420, 780
    shadow(c, x0, y1 - 20, x0 + W_, y1 + 10, 120, 14)
    g(c, x0, y0, x0 + W_, y1, *BRICK)
    for yy in range(y0 + 10, y1, 14): c.drawLine(x0, yy, x0 + W_, yy, kit.ink(1, '#5E2B1E', 70))           # brick courses
    for k in range(0, W_, 36):
        for r_ in range(y0 + 10, y1, 28): c.drawLine(x0 + k + (r_ // 14 % 2) * 18, r_, x0 + k + (r_ // 14 % 2) * 18, r_ + 14, kit.ink(1, '#5E2B1E', 50))
    c.drawPath(path([(x0 - 24, y0 + 6), (x0 + W_ / 2, y0 - 150), (x0 + W_ + 24, y0 + 6)]), sp(linear(0, y0 - 150, 0, y0, [col(SLATE[0]), col(SLATE[1])])))
    for k in range(1, 9): c.drawLine(x0 - 24 + k * 24, y0 + 6 - k * 17, x0 + W_ + 24 - k * 24, y0 + 6 - k * 17, kit.ink(1, '#3A3F5A', 90))   # slate rows
    for cx_ in (x0 + 150, x0 + W_ - 190):                                                                      # chimneys + pots
        g(c, cx_, y0 - 150, cx_ + 46, y0 - 40, *BRICK); g(c, cx_ - 6, y0 - 160, cx_ + 52, y0 - 148, '#7A3A28', '#5E2B1E')
        for k in (0, 1): g(c, cx_ + 6 + k * 20, y0 - 186, cx_ + 18 + k * 20, y0 - 160, '#B06A44', '#8A4E30')
    c.drawLine(x0 + 200, y0 - 186, x0 + 200, y0 - 250, kit.ink(2, '#9AA0B8')); c.drawLine(x0 + 170, y0 - 236, x0 + 240, y0 - 236, kit.ink(2, '#9AA0B8'))   # aerial
    c.drawRect(skia.Rect(x0 + W_ / 2 - 3, y0, x0 + W_ / 2 + 3, y1), fp('#5E2B1E', 140))                       # party wall line
    for side in (0, 1):
        hx = x0 + side * W_ / 2; flip = -1 if side else 1
        bx = hx + (10 if side == 0 else 120)                                                                    # bay window (ground floor, 180 wide)
        g(c, bx - 10, 580, bx + 190, 600, '#D9D6CE', '#B9B5AA')
        lit_d = lit[side * 2]
        g(c, bx, 600, bx + 180, 740, '#FFD58A' if lit_d else '#1E2448', '#E8A85A' if lit_d else '#141838')
        if lit_d: glow(c, bx + 90, 670, 160, '#FFC060', 70)
        for k in range(1, 3): c.drawRect(skia.Rect(bx + k * 60 - 3, 600, bx + k * 60 + 3, 740), fp(PVC))
        c.drawRect(skia.Rect(bx, 666, bx + 180, 672), fp(PVC)); c.drawRect(skia.Rect(bx - 10, 740, bx + 190, 752), fp('#D9D6CE'))
        dx = hx + (200 if side == 0 else 30)                                                                    # front door (80 = 98 cm) beside the bay, at the party wall
        g(c, dx, 610, dx + 80, 780, PVC, '#C9CDD6'); g(c, dx + 12, 616, dx + 68, 640, '#FFE3A8', '#E8B868')
        for k in range(3): c.drawRect(skia.Rect(dx + 14, 650 + k * 40, dx + 66, 682 + k * 40), fp('#D2D6DE'))
        c.drawCircle(dx + 64, 712, 4, fp('#B8A06A')); glow(c, dx + 40, 596, 60, '#FFD58A', 90); c.drawRect(skia.Rect(dx + 34, 588, dx + 46, 600), fp('#FFE9B8'))
        dxs = hx + (210 if side == 0 else 40)                                                                   # small window above the door
        g(c, dxs - 6, 466, dxs + 66, 556, '#D9D6CE', '#B9B5AA'); g(c, dxs, 472, dxs + 60, 550, '#1E2448', '#141838')
        c.drawRect(skia.Rect(dxs + 27, 472, dxs + 33, 550), fp(PVC))
        for k, wx in enumerate((bx,)):                                                                          # upstairs window above the bay
            on = lit[side * 2 + 1]
            is_blue = blue and side == 0
            top, bot = ('#BFE4FF', '#6FA8E0') if is_blue else (('#FFD58A', '#E8A85A') if on else ('#1E2448', '#141838'))
            g(c, wx - 10, 460, wx + 190, 560, '#D9D6CE', '#B9B5AA'); g(c, wx - 2, 466, wx + 182, 552, top, bot)
            if is_blue:
                glow(c, wx + 90, 510, 190, '#8FC8FF', 90)
                for kk in range(3): c.drawRect(skia.Rect(wx + 30 + kk * 44, 528, wx + 64 + kk * 44, 552), fp('#0B1230', 120))   # monitor backs against the glow
            for kk in (1, 2): c.drawRect(skia.Rect(wx - 2 + kk * 61 - 3, 466, wx - 2 + kk * 61 + 3, 552), fp(PVC))
            c.drawRect(skia.Rect(wx - 2, 506, wx + 182, 511), fp(PVC))
STREET_BLUE = (520 + 10 + 90, 510)                  # the glowing bedroom window (houses layer coords: 2nd semi, left house, above the bay)
def _street_houses(c):
    _semi(c, -180, lit=(False, False, True, False)); _semi(c, 520, lit=(True, False, False, True), blue=True); _semi(c, 1220, lit=(False, True, True, False))
    _semi(c, 1920, lit=(True, False, False, False))
    # garden walls, hedges, wheelie bins, a parked hatchback in a drive
    gaps = [(x0 + 180, x0 + 440) for x0 in (-180, 520, 1220, 1920)]                                        # garden paths to each pair of doors
    def in_gap(x): return any(a <= x <= b for a, b in gaps)
    for x in range(-OX, LW - OX, 40):
        if in_gap(x) or in_gap(x + 40): continue
        g(c, x, 770, x + 40, 812, *BRICK); c.drawRect(skia.Rect(x, 764, x + 40, 772), fp('#7A3A28'))         # low garden wall
        c.drawCircle(x + 20, 756, 30, fp('#1F4A34' if (x // 40) % 2 else '#245A3E'))                        # hedge
    for a, b in gaps:
        g(c, a + 20, 780, b - 20, 812, '#9A9286', '#7E776C')                                                  # paving slabs to the doors
        for k in (a + 8, b - 32): g(c, k, 740, k + 24, 812, '#7A3A28', '#5E2B1E'); c.drawRect(skia.Rect(k - 3, 734, k + 27, 742), fp('#8E4632'))   # gate piers
def _street_fore(c):
    g(c, -OX, 812, LW - OX, 870, '#6E7284', '#555A6C')                         # pavement
    for x in range(-OX, LW - OX, 90): c.drawLine(x, 812, x - 20, 870, kit.ink(1.5, '#4A4E5E', 120))
    g(c, -OX, 870, LW - OX, 882, '#9A9EAE', '#7A7E8E')                         # kerb
    g(c, -OX, 882, LW - OX, LH - OY, '#2A2D3C', '#1A1C28')                     # road
    rnd = random.Random(9)
    for _ in range(400): c.drawCircle(rnd.uniform(-OX, LW - OX), rnd.uniform(890, LH - OY), 1.4, fp('#3A3E50', 120))
    for bx_, colr in ((470, '#2F5A3A'), (520, '#22252E'), (1150, '#2F5A3A')):                             # wheelie bins out on the pavement (bin day)
        contact(c, bx_ + 26, 846, 34); g(c, bx_, 752, bx_ + 52, 846, colr, '#15181E', r=6); g(c, bx_ - 4, 744, bx_ + 56, 760, colr, colr, r=4)
        c.drawCircle(bx_ + 8, 846, 7, fp('#111318'))
    lx = 1300                                                                  # lamp post (modern, warm LED)
    g(c, lx - 7, 420, lx + 7, 880, '#3A3F55', '#242838'); c.drawPath(path([(lx - 4, 424), (lx + 80, 410), (lx + 84, 422), (lx, 436)]), fp('#3A3F55'))
    g(c, lx + 56, 420, lx + 112, 432, '#FFE9B8', '#FFD58A', r=4)
    c.drawPath(path([(lx + 56, 432), (lx + 112, 432), (lx + 300, 900), (lx - 140, 900)]), sp(linear(0, 432, 0, 900, [col('#FFD58A', 70), col('#FFD58A', 0)])))
    c.drawOval(skia.Rect(lx - 200, 850, lx + 360, 930), fp('#FFD58A', 50, blur=20)); contact(c, lx, 880, 30)
    cx_, cy = 1390, 960; contact(c, cx_ + 170, cy, 200)                         # parked hatchback at the kerb
    c.drawPath(path([(cx_, cy - 10), (cx_ + 10, cy - 90), (cx_ + 100, cy - 140), (cx_ + 250, cy - 140), (cx_ + 330, cy - 80), (cx_ + 345, cy - 10)]), sp(linear(0, cy - 140, 0, cy, [col('#4A5A86'), col('#2C3658')])))
    g(c, cx_ + 110, cy - 128, cx_ + 240, cy - 86, '#9FB8F0', '#5E7AB8'); c.drawRect(skia.Rect(cx_ + 172, cy - 128, cx_ + 178, cy - 86), fp('#2C3658'))
    for wx in (cx_ + 70, cx_ + 270): c.drawCircle(wx, cy - 4, 32, fp('#111318')); c.drawCircle(wx, cy - 4, 14, fp('#8A90A2'))
    c.drawLine(-OX, 900, LW - OX, 900, kit.ink(4, '#C9A93A', 200)); c.drawLine(-OX, 910, LW - OX, 910, kit.ink(4, '#C9A93A', 200))   # double yellow lines
STREET = Set25('street', [('sky', .3, _street_sky), ('houses', .7, _street_houses), ('fore', 1.0, _street_fore)], actors_after='fore', subject=(960, 600))

def street_life(c, t):
    """houses layer: a living-room light goes on/off now and then + the blue monitor glow flickers."""
    k = .75 + .25 * math.sin(t * 9) * math.sin(t * 2.3); x, y = STREET_BLUE
    glow(c, x, y, 120, '#8FC8FF', int(60 * k))
def police(c, t, on=1.0):
    """fore layer (screen-wide): alternating blue police lights washing the street + a police car nose on the right."""
    if on <= 0: return
    ph = (math.sin(t * 14) > 0); x = 1700 if ph else 2000
    glow(c, x, 700, 700, '#3C6BFF', int(110 * on)); glow(c, 960, 640, 1100, '#3C6BFF', int(35 * on * (1 if ph else .4)))
    c.save(); c.translate(560, 960); c.scale(.85, .85); c.translate(-560, -960); cx_ = 560; contact(c, cx_ + 270, 1040, 300)   # 4.5 m car
    c.drawPath(path([(cx_, 960), (cx_ + 30, 860), (cx_ + 160, 820), (cx_ + 400, 820), (cx_ + 520, 880), (cx_ + 540, 960)]), sp(linear(0, 820, 0, 960, [col('#F4F5F8'), col('#C9CDD6')])))
    for k in range(10): c.drawRect(skia.Rect(cx_ + 40 + k * 46, 900, cx_ + 63 + k * 46, 924), fp('#2A5BD7' if k % 2 else '#F2D21B'))   # UK Battenburg markings (blue / yellow)
    c.drawPath(path([(cx_ + 70, 878), (cx_ + 175, 832), (cx_ + 385, 832), (cx_ + 478, 878)]), fp('#1E2A44'))                   # windows
    c.drawRect(skia.Rect(cx_ + 272, 832, cx_ + 282, 878), fp('#E4E6EC')); c.drawLine(cx_ + 280, 880, cx_ + 280, 950, kit.ink(2, '#9AA0AE'))   # pillar + door line
    g(c, cx_ + 505, 888, cx_ + 535, 904, '#FFF4D6', '#FFE3A8', r=4); glow(c, cx_ + 530, 896, 60, '#FFF2C8', 90)                # headlight
    text(c, 'POLICE', cx_ + 275, 948, 24, '#1C3E9A', F_TITLE, 'center')
    g(c, cx_ + 190, 800, cx_ + 330, 818, '#2A5BD7', '#1C3E9A', r=6)
    c.drawRect(skia.Rect(cx_ + 190, 800, cx_ + 260, 818), fp('#7FA2FF' if ph else '#1C3E9A')); c.drawRect(skia.Rect(cx_ + 260, 800, cx_ + 330, 818), fp('#1C3E9A' if ph else '#7FA2FF'))
    c.drawCircle(cx_ + 120, 962, 36, fp('#111318')); c.drawCircle(cx_ + 430, 962, 36, fp('#111318')); c.restore()

# ================================================================== BEDROOM (night)
CHAIR_X = 800
DESK_SCREENS = [(1000, 470, 1240, 580), (1260, 455, 1520, 580), (1540, 470, 1780, 580)]   # 27-inch screens ~34 cm tall   # back layer coords
def _bed_back(c):
    g(c, -OX, -OY, LW - OX, 820, '#2E3770', '#232B5C')                        # wall
    g(c, -OX, 820, LW - OX, LH - OY, '#3A3456', '#221E36')                    # carpet
    for x in range(-OX, LW - OX, 70): c.drawLine(x, 820, x - 60, LH - OY, kit.ink(1, '#2C2746', 90))
    # door (left) with warm hall light underneath
    g(c, 40, 260, 330, 820, '#E4E2DA', '#BDB9AE'); g(c, 62, 282, 308, 820, '#F2F0EA', '#D2CEC4')
    for k in range(2): g(c, 90, 320 + k * 250, 280, 540 + k * 230, '#E8E6DE', '#CFCBC0')
    c.drawCircle(280, 560, 9, fp('#B8A06A')); g(c, 62, 812, 308, 820, '#FFD58A', '#FFC060'); glow(c, 185, 830, 160, '#FFC060', 80)
    # curtained window (centre-left), posters
    g(c, 420, 170, 820, 520, '#3C3A6E', '#2C2A55')
    for k in range(7): c.drawLine(440 + k * 56, 180, 432 + k * 56, 514, kit.ink(4, '#2A2850'))
    c.drawRect(skia.Rect(400, 156, 840, 170), fp('#AEB4C4')); glow(c, 620, 340, 220, '#3A2E6E', 60)
    for (x0, y0, x1, y1, a, b) in ((880, 200, 1040, 420, '#C8102E', '#5A1020'), (1070, 230, 1150, 350, '#FCA311', '#8A5A10')):
        shadow(c, x0 + 6, y0 + 6, x1 + 6, y1 + 6, 100, 8); g(c, x0, y0, x1, y1, a, b)
        c.drawCircle((x0 + x1) / 2, (y0 + y1) / 2 - 10, (x1 - x0) * .22, fp('#0B1230', 160)); c.drawRect(skia.Rect(x0 + 14, y1 - 40, x1 - 14, y1 - 28), fp('#FFFFFF', 160))
    # bed (left-centre, against the wall)
    g(c, 380, 640, 980, 700, '#3B4E8C', '#2A3A6E', r=14); g(c, 360, 690, 1000, 820, '#2A2E4A', '#1C1F36', r=14)
    rrect(c, 400, 620, 600, 690, 26, sp(linear(0, 620, 0, 690, [col('#E8EAF2'), col('#C9CEDA')]))); contact(c, 680, 822, 340)
    # desk (right) with three monitors on stands, RGB strip, PC tower, can + mug
    g(c, 940, 604, 1840, 630, '#3A3446', '#26222F')
    for (x0, y0, x1, y1) in DESK_SCREENS:
        shadow(c, x0 + 4, y0 + 6, x1 + 4, y1 + 8, 120, 10); g(c, x0 - 10, y0 - 10, x1 + 10, y1 + 10, '#15161E', '#0B0C12', r=6)
        mx = (x0 + x1) / 2; g(c, mx - 8, y1 + 10, mx + 8, 604, '#2A2C36', '#1A1B22'); g(c, mx - 50, 596, mx + 50, 606, '#2A2C36', '#1A1B22', r=3)
    g(c, 1800, 500, 1830, 604, '#1A1B24', '#0E0F14', r=0)
    for k in range(0): c.drawCircle(1925, 456 + k * 34, 12, fp('#C8102E', 160))
    g(c, 952, 572, 978, 604, '#C8102E', '#8A0A1E', r=4); g(c, 1246, 590, 1258, 604, '#E8E4DC', '#C8C2B6', r=6)
    c.drawRect(skia.Rect(940, 656, 1840, 662), fp('#C8102E', 220)); glow(c, 1390, 666, 420, '#C8102E', 50)   # RGB strip under the desk
def _bed_front(c):
    # the desk's front edge + chair back in front of him (hides his legs; he sits facing the screens, seen from behind-left)
    g(c, 940, 630, 1840, 656, '#2E2A38', '#1E1B26'); shadow(c, 950, 656, 1830, 672, 90, 10)
    for x in (960, 1820): g(c, x - 12, 656, x + 12, 830, '#26222F', '#15131A')
    # gaming chair seen from behind (he sits in it: only head + shoulders show above the backrest)
    cx_ = CHAIR_X; contact(c, cx_, 985, 150)                                    # gaming chair SEAT + base (covers his hips + legs: he sits)
    for a_ in (-1, 0, 1): c.drawLine(cx_, 930, cx_ + a_ * 130, 975, kit.ink(10, '#15131A'))
    g(c, cx_ - 10, 900, cx_ + 10, 950, '#2A2732', '#15131A')
    rrect(c, cx_ - 150, 846, cx_ + 150, 904, 22, sp(linear(0, 846, 0, 904, [col('#2A2632'), col('#121018')])))
    rrect(c, cx_ - 170, 770, cx_ - 130, 860, 10, fp('#1E1B26')); rrect(c, cx_ + 130, 770, cx_ + 170, 860, 10, fp('#1E1B26'))   # armrests
def _bed_chair(c):
    cx_ = CHAIR_X                                                             # gaming chair BACKREST (behind him)
    rrect(c, cx_ - 125, 500, cx_ + 125, 850, 44, sp(linear(0, 500, 0, 850, [col('#24212D'), col('#15131A')])))
    rrect(c, cx_ - 78, 520, cx_ + 78, 830, 28, sp(linear(0, 520, 0, 830, [col('#C8102E'), col('#7A0A1C')])))
BEDROOM = Set25('bedroom', [('back', .6, _bed_back), ('chair', 1.0, _bed_chair), ('front', 1.0, _bed_front)], actors_after='chair', subject=(1500, 480))

def screens(c, t, kind='chat'):
    """back layer: the three monitors. kind 'chat' = group chat + code, 'off' = dark."""
    for i, (x0, y0, x1, y1) in enumerate(DESK_SCREENS):
        if kind == 'off': g(c, x0, y0, x1, y1, '#14182E', '#0B0E1E'); continue
        g(c, x0, y0, x1, y1, '#101A36', '#0B1230'); glow(c, (x0 + x1) / 2, (y0 + y1) / 2, 200, '#8FC8FF', 60)
        rnd = random.Random(i * 7 + int(t * 3))
        for r_ in range(9):
            yy = y0 + 16 + r_ * 14; w_ = rnd.uniform(.3, .9) * (x1 - x0 - 30)
            c.drawRect(skia.Rect(x0 + 14, yy, x0 + 14 + w_, yy + 6), fp('#9FB8F0' if i != 1 else '#BFE4FF', 170))
        if i == 1: c.drawRect(skia.Rect(x0 + 10, y0 + 8, x1 - 10, y0 + 22), fp('#2A3A7A'))

# ================================================================== HOSPITAL - secure hospital corridor (n068-n069, n082-n086)
# Checklist (UK high-secure hospital, e.g. Broadmoor): long clean corridor, pale walls + a darker dado band and a wooden handrail,
# polished vinyl floor with light reflections, flat ceiling panels with long fluorescent lights, a heavy steel door at the end with a
# small wired-glass observation window, a keypad / card reader, a "WARD" sign, a dome CCTV camera, a fixed bench, an airlock gate
# (second barred door) half open, fire-exit sign. No windows to the outside. Cold light, quiet.
VP = (960, 470)                                                              # vanishing point
def _hosp_back(c):
    g(c, -OX, -OY, LW - OX, LH - OY, '#C9D3D6', '#A9B5B9')
    ex0, ey0, ex1, ey1 = 760, 290, 1160, 700                                 # end wall rectangle
    def quad(pts, a, b, y0=-OY, y1=LH - OY): c.drawPath(path(pts), sp(linear(0, y0, 0, y1, [col(a), col(b)])))
    quad([(-OX, -OY), (ex0, ey0), (ex1, ey0), (LW - OX, -OY)], '#E4E9EA', '#C9D0D2', -OY, ey0)                  # ceiling
    quad([(-OX, LH - OY), (ex0, ey1), (ex1, ey1), (LW - OX, LH - OY)], '#8FA2A8', '#6E8086', ey1, LH - OY)      # floor
    quad([(-OX, -OY), (ex0, ey0), (ex0, ey1), (-OX, LH - OY)], '#D6DEE0', '#B7C2C5')                            # left wall
    quad([(LW - OX, -OY), (ex1, ey0), (ex1, ey1), (LW - OX, LH - OY)], '#CFD8DA', '#AEBBBE')                     # right wall
    for side in (-1, 1):                                                     # dado band + handrail on both walls
        xe = ex0 if side < 0 else ex1; xo = -OX if side < 0 else LW - OX
        quad([(xo, 760), (xe, 600), (xe, ey1), (xo, LH - OY)], '#7E9AA3', '#5E7A84')
        c.drawLine(xo, 740, xe, 592, kit.ink(10, '#8A6A48')); c.drawLine(xo, 752, xe, 598, kit.ink(3, '#5E4630'))
    for k in range(5):                                                       # fluorescent ceiling lights (receding)
        u = k / 5.0; f = 1 - u
        cx_, cy_ = 960, VP[1] - (VP[1] + OY - 40) * f * .9 + 0
        w_ = 420 * f + 40; h_ = 26 * f + 4; cy_ = ey0 - (ey0 + OY) * f + 30 * f
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx_ - w_ / 2, cy_ - h_ / 2, cx_ + w_ / 2, cy_ + h_ / 2), 4, 4), fp('#F4FBFF'))
        glow(c, cx_, cy_ + 20, w_ * .7, '#EAF6FF', 60)
        fy = ey1 + (LH - OY - ey1) * f; c.drawOval(skia.Rect(cx_ - w_ * .4, fy - h_ * .6, cx_ + w_ * .4, fy + h_ * .6), fp('#FFFFFF', 40, blur=10))   # floor reflection
    # end wall: heavy steel door with observation window, keypad, WARD sign
    g(c, ex0, ey0, ex1, ey1, '#C4CED1', '#A6B2B6')
    shadow(c, 878, 400, 1052, 702, 100, 10); g(c, 870, 392, 1050, 700, '#7E8A94', '#5E6A74')
    g(c, 884, 404, 1036, 700, '#A9B4BC', '#87939C'); g(c, 926, 440, 994, 510, '#2C3A48', '#1E2A36')
    for k in range(1, 4): c.drawLine(926 + k * 17, 440, 926 + k * 17, 510, kit.ink(1, '#8A97A3', 160)); c.drawLine(926, 440 + k * 17, 994, 440 + k * 17, kit.ink(1, '#8A97A3', 160))
    g(c, 926, 560, 994, 576, '#6E7A84', '#5A6670'); c.drawCircle(1022, 560, 7, fp('#3A444E'))             # hatch + lock
    g(c, 1070, 520, 1100, 566, '#2E3842', '#1E262E', r=4); c.drawCircle(1085, 532, 4, fp('#E03A3A'))       # keypad (red = locked)
    for k in range(6): c.drawRect(skia.Rect(1076 + (k % 3) * 8, 542 + (k // 3) * 9, 1081 + (k % 3) * 8, 547 + (k // 3) * 9), fp('#9AA6B0'))
    g(c, 900, 350, 1020, 380, '#1E3A6E', '#162C56', r=4); text(c, 'WARD 3', 960, 372, 22, '#FFFFFF', F_LABEL, 'center')
    g(c, 1100, 300, 1150, 324, '#1E8A4A', '#146A38', r=3)                                                   # fire-exit sign (real green)
    # dome CCTV camera on the left wall + a fixed bench on the right
    c.drawCircle(200, 170, 34, fp('#2A3038')); c.drawCircle(200, 170, 22, fp('#0B0E14')); c.drawRect(skia.Rect(196, 120, 204, 140), fp('#6A7480'))
    fl = lambda x_: 700 + (x_ - 1160) * .47                                  # where the right wall meets the floor
    D = (-34, 30)                                                            # bench depth: 45 cm out from the wall, towards the viewer
    contact(c, 1430, fl(1430) + 26, 170, 90)
    for x_ in (1300, 1580):                                                  # legs: wall-side + front pair, feet on the floor
        c.drawLine(x_, fl(x_) - 84, x_, fl(x_), kit.ink(7, '#3A444E')); c.drawLine(x_ + D[0], fl(x_) - 84 + D[1], x_ + D[0], fl(x_) + D[1], kit.ink(8, '#2E363E'))
    for x_ in (1310, 1580): c.drawLine(x_, fl(x_) - 92, x_, fl(x_) - 140, kit.ink(6, '#3A444E'))                    # backrest supports
    c.drawPath(path([(1290, fl(1290) - 150), (1600, fl(1600) - 150), (1600, fl(1600) - 112), (1290, fl(1290) - 112)]), fp('#8A6E50'))   # backrest on the wall
    c.drawPath(path([(1290, fl(1290) - 92), (1600, fl(1600) - 92), (1600 + D[0], fl(1600) - 92 + D[1]), (1290 + D[0], fl(1290) - 92 + D[1])]), fp('#9A7C5A'))   # seat top
    c.drawPath(path([(1290 + D[0], fl(1290) - 92 + D[1]), (1600 + D[0], fl(1600) - 92 + D[1]), (1600 + D[0], fl(1600) - 80 + D[1]), (1290 + D[0], fl(1290) - 80 + D[1])]), fp('#5E4A36'))
def _hosp_gate(c):
    # an open barred airlock gate on the right, in the foreground (frames the corridor)
    g(c, 1700, -OY, 1760, LH - OY, '#3A444E', '#262E36')
    for k in range(6): c.drawRect(skia.Rect(1790 + k * 46, 120, 1800 + k * 46, 1060), fp('#4A5560'))
    c.drawRect(skia.Rect(1780, 110, 2100, 126), fp('#4A5560')); c.drawRect(skia.Rect(1780, 560, 2100, 574), fp('#4A5560'))
HOSPITAL = Set25('hospital', [('back', .7, _hosp_back), ('gate', 1.0, _hosp_gate)], actors_after='back', subject=(960, 520))

# ================================================================== CROWN - UK Crown Court room (n059-n067, n100-n101)
# Checklist (an English Crown Court): light oak panelling, the Royal Coat of Arms above the judge, the judge's raised bench with a
# high-backed chair (red), the clerk's desk below the bench, the JURY BOX (two rows, 12 seats) on one side, the DOCK at the back -
# a glass-walled box with a security officer beside the defendant, counsel's benches with lecterns + papers in front, a witness box,
# no gavel (English judges do not use one), strip-light ceiling, a clock. Day-lit indoor, warm wood.
WOOD = ('#C99A62', '#A97A44'); WOOD_D = ('#8A5E34', '#6A4426')
def _arms(c, x, y, s=1.0):
    """rough flat Royal Coat of Arms: crowned quartered shield + lion and unicorn supporters (simplified shapes, gold)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    sh = path([(-60, -70), (60, -70), (60, 10), (0, 80), (-60, 10)])
    c.drawPath(sh, fp('#B8862A')); c.save(); c.clipPath(sh)
    for (qx, qy, cc) in ((-60, -70, '#C8102E'), (0, -70, '#E8B23A'), (-60, 5, '#1F4AA8'), (0, 5, '#C8102E')): c.drawRect(skia.Rect(qx + 4, qy + 4, qx + 56, qy + 71), fp(cc))
    c.restore(); c.drawPath(sh, kit.ink(4, '#8A6418'))
    c.drawPath(path([(-40, -74), (-34, -110), (-14, -88), (0, -118), (14, -88), (34, -110), (40, -74)]), fp('#E8B23A'))   # crown
    for side in (-1, 1):                                                                 # supporters (lion left, unicorn right)
        c.drawOval(skia.Rect(side * 70 - 22 + side * 10, -40, side * 70 + 22 + side * 10, 60), fp('#E8B23A' if side < 0 else '#EDEBE4'))
        c.drawCircle(side * 84, -58, 20, fp('#E8B23A' if side < 0 else '#EDEBE4'))
        if side > 0: c.drawLine(96, -70, 116, -100, kit.ink(4, '#E8B23A'))                # unicorn horn
    g(c, -100, 80, 100, 96, '#E8D9B0', '#C8B890', r=4)                                    # motto scroll
    c.restore()
def _crown_wall(c):
    g(c, -OX, -OY, LW - OX, 900, '#D8B888', '#C09A68')                                    # oak panelled wall
    for x in range(-OX, LW - OX, 160):
        g(c, x + 10, 60, x + 150, 520, '#D2AE7C', '#BC9462', r=4); g(c, x + 10, 540, x + 150, 880, '#D2AE7C', '#BC9462', r=4)
    g(c, -OX, 880, LW - OX, LH - OY, '#4A5A86', '#34426A')                                # blue carpet
def _crown_back(c):                                                                       # arms, clock, chair (own layer: the jury view skips it)
    _arms(c, 960, 215, .85)                                                               # lower + smaller: never cut by the top edge (QA 13 Dec v3)
    c.drawCircle(1500, 240, 40, fp('#F4F1E8')); c.drawCircle(1500, 240, 40, kit.ink(5, '#6A4426'))                       # clock
    c.drawLine(1500, 240, 1500, 214, kit.ink(4, '#222222')); c.drawLine(1500, 240, 1518, 248, kit.ink(4, '#222222'))
    rrect(c, 900, 295, 1020, 500, 30, sp(linear(0, 260, 0, 500, [col('#A8203A'), col('#7A1428')])))                     # judge's high-backed chair
def _crown_front(c):
    shadow(c, 560, 560, 1360, 640, 110, 14)
    g(c, 540, 470, 1380, 520, *WOOD_D, r=6); g(c, 560, 520, 1360, 760, *WOOD)                                           # judge's raised bench
    for x in range(580, 1360, 130): g(c, x, 540, x + 110, 740, '#BC8C54', '#A27240', r=4)
    g(c, 700, 700, 1220, 880, *WOOD_D)                                                                                     # clerk's desk below
    for x in range(720, 1210, 120): g(c, x, 720, x + 100, 860, '#7E5430', '#64401F', r=4)
    # jury box (left): two rows of 6 red seat backs behind a wooden front
    for r_ in range(2):
        for k in range(6): rrect(c, -200 + k * 90 + r_ * 30, 600 + r_ * 40, -140 + k * 90 + r_ * 30, 700, 10, fp('#A8203A' if r_ else '#8A1A30'))
    g(c, -OX, 690, 360, 900, *WOOD); text(c, 'JURY', 100, 760, 26, '#6A4426', F_TITLE, 'center')
    # the dock (right): glass-walled box with a wood base
    g(c, 1520, 820, LW - OX, 980, *WOOD_D)
    c.drawRect(skia.Rect(1520, 430, LW - OX, 820), fp('#BFE4FF', 50)); c.drawRect(skia.Rect(1520, 430, LW - OX, 820), kit.ink(6, '#8A97A3'))
    for x in range(1520, LW - OX, 180): c.drawLine(x, 430, x, 820, kit.ink(5, '#8A97A3'))
    c.drawLine(1540, 450, 1600, 800, kit.ink(6, '#FFFFFF', 70)); text(c, 'DOCK', 1700, 940, 26, '#F4E4C8', F_TITLE, 'center')
    # counsel's bench (bottom) with papers + lectern
    g(c, 300, 960, 1500, LH - OY, *WOOD_D)                                                # (papers removed: cut by the frame they read as stray white bars)
CROWN_J = Set25('crown_j', [('wall', .6, _crown_wall), ('front', 1.0, _crown_front)], actors_after='wall', subject=(960, 360))   # jury view: no arms / empty chair
CROWN = Set25('crown', [('wall', .6, _crown_wall), ('back', .6, _crown_back), ('front', 1.0, _crown_front)], actors_after='back', subject=(960, 360))

def door_open(c, t, u=1.0, dad=True):
    """back layer of BEDROOM (P9, n024): the door swings open (u 0..1), warm hall light floods in, the dad's silhouette in the doorway
    (faceless, generic role - he only 'murmurs' with a shrug)."""
    if u <= 0: return
    x0, y0, x1, y1 = 62, 282, 308, 820
    g(c, x0, y0, x0 + (x1 - x0) * u, y1, '#FFE3A8', '#E8B868')                      # lit hall behind the door
    c.drawPath(path([(x1, 820), (x1 + 260 * u, LH - OY), (x0 + 40, LH - OY), (x0, 820)]), fp('#FFC060', int(60 * u), blur=12))   # light spill on carpet
    if dad and u > .5:
        a = int(255 * clamp((u - .5) / .3)); sh = math.sin(t * 2.2) * 4
        sil(c, x0 + 110, 820, 470, seed=4, a=a)                                       # dad: 470 px = ~1.75 m at 2.7 px/cm
    w_ = (x1 - x0) * (1 - u) + 30 * u                                               # the door leaf (opening towards the room)
    g(c, x0, y0 - 6, x0 + w_, y1, '#F2F0EA', '#D2CEC4')
