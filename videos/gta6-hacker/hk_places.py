"""Places for the GTA 6 hacker video (flat-vector 2.5D, CLAUDE.md 3d / 3f). Each = Set25 (hk_lib).

COURT - Woolwich Crown Court, Thamesmead (London), day. Checklist (research 8 Dec 2026: 1993 Modernist, Property Services Agency,
  light-grey cladding, symmetrical frontage with an entrance block): long low light-grey block with flat roof + parapet, two bands of
  dark glazing with mullions + sky reflections, a taller central entrance block with a glass entrance and double doors, the Royal Coat
  of Arms over the entrance (UK courts), a name sign on a monolith in the forecourt, steps, bollards, low hedges, two street trees,
  railings, press photographers waiting with cameras (flashes) - and a lamp post. Day sky with soft clouds.
HOTEL - budget hotel room at night (Bicester, 2022; police put him there after an earlier arrest, laptop taken): reverse angle FROM the
  TV: the TV's back + side edge in the left foreground with the streaming stick in its HDMI port (LED), the bed (navy padded headboard,
  white duvet, blue runner, pillows), bedside lamp glowing, window with curtains + night town, kettle tray on the desk, carpet,
  phone glowing on the duvet; the hacker sits on the bed end (the duvet front edge is the FRONT layer, so it hides his legs).
FORUM - the 2022 forum page (dark forum layout: header bar, thread title, poster block, a grid of 90 video thumbnails) shown on the
  hotel TV / a monitor; drawn live (tiles in over time)."""
import math, random, skia
from hk_lib import *                                             # noqa: F401,F403

# ================================================================== COURT (day)
def _court_sky(c):
    g(c, -OX, -OY, LW - OX, 760, '#7DB9E8', '#D6ECFA')
    rnd = random.Random(4)
    for _ in range(7):
        x, y, w = rnd.uniform(-200, 2100), rnd.uniform(40, 260), rnd.uniform(160, 320)
        for k in range(4): c.drawOval(skia.Rect(x + k * w * .22, y - w * .12 - (k % 2) * 18, x + k * w * .22 + w * .5, y + w * .08), fp('#FFFFFF', 200, blur=6))
    for k in range(40):                                                   # distant tree line
        x = -240 + k * 64; c.drawCircle(x, 640 - (k % 3) * 10, 58 + (k % 4) * 8, fp('#6E9A72'))
    g(c, -OX, 640, LW - OX, 760, '#7FA585', '#5F8A69')
def _court_building(c):
    g(c, -OX, 740, LW - OX, LH - OY, '#D2CCC0', '#A8A294')                    # paving under the building too: no gap when the camera tilts
    x0, x1, y0, y1 = 140, 1780, 330, 770
    shadow(c, x0, y1 - 30, x1, y1 + 12, 120, 16)
    g(c, x0, y0, x1, y1, '#E3E6EA', '#B8BEC6')                                # light-grey cladding
    for xx in range(x0, x1, 120): c.drawLine(xx, y0, xx, y1, kit.ink(2, '#AEB4BC', 160))   # cladding panel joints
    g(c, x0 - 14, y0 - 26, x1 + 14, y0 + 8, '#EEF0F3', '#C9CED5')             # parapet
    for (a, b) in ((392, 470), (560, 640)):                                    # two bands of dark glazing
        g(c, x0 + 40, a, x1 - 40, b, '#3B4C68', '#26324A')
        for xx in range(x0 + 40, x1 - 40, 70): c.drawRect(skia.Rect(xx, a, xx + 6, b), fp('#C9CED5'))
        c.save(); c.clipRect(skia.Rect(x0 + 40, a, x1 - 40, b))
        for xx in range(x0, x1, 260): c.drawPath(path([(xx, b), (xx + 90, a), (xx + 140, a), (xx + 50, b)]), fp('#BFE0FF', 55))
        c.restore()
    # central entrance block (taller, lighter) + glass entrance
    ex0, ex1 = 700, 1220
    shadow(c, ex0 - 10, 250, ex1 + 30, 780, 90, 20)
    g(c, ex0, 230, ex1, 770, '#EEF0F3', '#C6CBD2'); g(c, ex0 - 12, 210, ex1 + 12, 238, '#F6F7F9', '#D5D9DF')
    g(c, 770, 540, 1150, 770, '#5D7290', '#34435C')                            # glazed entrance
    for xx in range(770, 1151, 76): c.drawRect(skia.Rect(xx - 3, 540, xx + 3, 770), fp('#D9DDE3'))
    c.drawRect(skia.Rect(770, 600, 1150, 606), fp('#D9DDE3'))
    g(c, 880, 640, 1040, 770, '#1E2738', '#141B28')                            # door opening (doors drawn live)
    # Royal Coat of Arms over the entrance (simplified: crown, quartered shield, lion + unicorn as soft shapes, motto ribbon)
    cx, cy = 960, 420
    c.drawCircle(cx, cy, 120, fp('#FFFFFF', 40, blur=20))
    for sx, colr in ((-1, GOLD), (1, '#F2EFE6')):                               # lion (gold) / unicorn (white) supporters
        b = skia.Path(); b.addOval(skia.Rect(cx + sx * 70 - 26, cy - 30, cx + sx * 70 + 26, cy + 60)); b.addCircle(cx + sx * 74, cy - 46, 20)
        c.drawPath(b, fp(colr)); c.drawPath(b, kit.ink(3, '#8A6A2A', 160))
    sh = skia.Path(); sh.moveTo(cx - 52, cy - 56); sh.lineTo(cx + 52, cy - 56); sh.lineTo(cx + 52, cy + 10); sh.quadTo(cx + 50, cy + 60, cx, cy + 78); sh.quadTo(cx - 50, cy + 60, cx - 52, cy + 10); sh.close()
    c.drawPath(sh, fp('#C8102E')); c.save(); c.clipPath(sh, doAntiAlias=True)
    c.drawRect(skia.Rect(cx, cy - 56, cx + 60, cy + 10), fp(GOLD)); c.drawRect(skia.Rect(cx - 60, cy + 10, cx, cy + 80), fp('#1F4AA8')); c.drawRect(skia.Rect(cx, cy + 10, cx + 60, cy + 80), fp('#C8102E'))
    c.restore(); c.drawPath(sh, kit.ink(4, GOLD))
    cr = skia.Path(); cr.moveTo(cx - 34, cy - 62); cr.lineTo(cx - 40, cy - 96); cr.lineTo(cx - 18, cy - 80); cr.lineTo(cx, cy - 106); cr.lineTo(cx + 18, cy - 80); cr.lineTo(cx + 40, cy - 96); cr.lineTo(cx + 34, cy - 62); cr.close()
    c.drawPath(cr, fp(GOLD)); c.drawPath(cr, kit.ink(3, '#8A6A2A'))
    rb = skia.Path(); rb.moveTo(cx - 100, cy + 92); rb.quadTo(cx, cy + 116, cx + 100, cy + 92); rb.lineTo(cx + 100, cy + 112); rb.quadTo(cx, cy + 136, cx - 100, cy + 112); rb.close(); c.drawPath(rb, fp('#F2EFE6'))
def _court_fore(c):
    g(c, -OX, 760, LW - OX, LH - OY, '#D2CCC0', '#A8A294')                    # forecourt paving
    for yy in (800, 860, 940, 1040): c.drawLine(-OX, yy, LW - OX, yy, kit.ink(2, '#9C9688', 140))
    for k in range(3): g(c, 760 - k * 26, 770 + k * 14, 1160 + k * 26, 786 + k * 14, '#E2DED6', '#BDB7AB')   # entrance steps
    for x in (300, 470, 1450, 1620):                                           # low hedges
        rrect(c, x - 70, 740, x + 70, 800, 26, sp(linear(0, 740, 0, 800, [col('#4E8A57'), col('#356B40')])))
    for x in (640, 1280):                                                      # bollards
        g(c, x - 12, 780, x + 12, 846, '#3A3F4A', '#22262E', r=8); contact(c, x, 846, 20)
    for x, h in ((80, 360), (2000, 380)):                                      # street trees (real green)
        g(c, x - 12, 860 - h * .45, x + 12, 860, '#6E5236', '#4E3824'); contact(c, x, 860, 50)
        for k, (dx, dy, r) in enumerate(((0, -h, 110), (-70, -h + 60, 90), (70, -h + 50, 95), (0, -h + 120, 80))):
            c.drawCircle(x + dx, 860 + dy, r, sp(linear(0, 860 + dy - r, 0, 860 + dy + r, [col('#5FA868'), col('#3E7D48')])))
    # name sign (monolith) on the forecourt
    # railings + lamp post
    for x in range(-200, 600, 26): c.drawLine(x, 900, x, 960, kit.ink(4, '#2A2E36'))
    c.drawLine(-200, 904, 600, 904, kit.ink(5, '#2A2E36')); c.drawLine(-200, 956, 600, 956, kit.ink(5, '#2A2E36'))
    g(c, 1840 - 7, 520, 1840 + 7, 940, '#3A3F4A', '#22262E'); g(c, 1810, 500, 1870, 530, '#3A3F4A', '#22262E', r=8); contact(c, 1840, 940, 30)
def court_sign(c, t=0):
    """WOOLWICH CROWN COURT monolith, drawn live on the forecourt: it fades out when the camera would cut it (QA 13 Dec v3)."""
    sx = 1530; r = c.getTotalMatrix().mapRect(skia.Rect(sx - 150, 680, sx + 150, 860))
    vis = max(0, min(r.right(), W - 20) - max(r.left(), 20)) * max(0, min(r.bottom(), H - 20) - max(r.top(), 20)) / max(1, r.width() * r.height())
    a = clamp((vis - .9) / .1)
    if a <= 0: return
    c.saveLayerAlpha(None, int(255 * a)); shadow(c, sx - 130, 800, sx + 150, 860, 110, 10)
    g(c, sx - 140, 690, sx + 140, 850, '#20305A', '#141F3D', r=6)
    text(c, 'WOOLWICH', sx, 750, 32, WHITE, F_TITLE, 'center'); text(c, 'CROWN COURT', sx, 798, 28, WHITE, F_TITLE, 'center')
    c.drawRect(skia.Rect(sx - 105, 818, sx + 105, 822), fp(GOLD)); c.restore()
COURT = Set25('court', [('sky', .3, _court_sky), ('building', .7, _court_building), ('fore', 1.0, _court_fore)], actors_after='fore', subject=(960, 620))
COURT.always = {'fore': court_sign}
COURT_DOORS = (880, 640, 1040, 770)            # the double doors (building layer coords)

def court_doors(c, t, open_k=0.0):
    """Glass double doors swinging open (k 0..1), drawn live on the building layer."""
    x0, y0, x1, y1 = COURT_DOORS; mx = (x0 + x1) / 2; w = (mx - x0) * (1 - .82 * open_k)
    for sx in (-1, 1):
        a, b = (x0, x0 + w) if sx < 0 else (x1 - w, x1)
        g(c, a, y0, b, y1, '#7F95B5', '#5A6E8E'); c.drawRect(skia.Rect(a, y0, b, y1), kit.ink(4, '#D9DDE3'))
        c.drawRect(skia.Rect((b - 10) if sx < 0 else (a + 4), y0 + 60, (b - 4) if sx < 0 else (a + 10), y0 + 90), fp('#D9DDE3'))
    if open_k > 0: glow(c, mx, y0 + 60, 60 * open_k, '#FFF2C8', int(90 * open_k))
def press(c, t, flash_t=()):
    """Press photographers on both sides of the steps (faceless silhouettes), camera flashes at the given times."""
    spots = ((560, 905, 1.6, 1), (650, 935, 1.7, 2), (1240, 915, 1.65, 3), (1320, 945, 1.75, 4), (470, 950, 1.8, 5))   # right pair moved in: they hid the court sign
    for i, (x, feet, sc_, seed) in enumerate(spots):
        sil(c, x, feet, 100 * sc_, seed=seed, a=165, arms_up=1.0)
        cx_, cy_ = x + 14 * sc_, feet - 100 * sc_
        rrect(c, cx_ - 12 * sc_, cy_ - 8 * sc_, cx_ + 12 * sc_, cy_ + 8 * sc_, 3, fp('#1A1C22'))
        for ft in flash_t:
            k = (t - ft - i * .13)
            if 0 <= k < .18: glow(c, cx_, cy_, 120, '#FFFFFF', int(230 * (1 - k / .18))); c.drawCircle(cx_, cy_, 10, fp('#FFFFFF'))

# ================================================================== HOTEL (night, reverse angle from the TV)
def _hotel_back(c):
    g(c, -OX, -OY, LW - OX, 800, '#2E3770', '#232B5C')                       # wall (night palette)
    for x in range(-OX, LW - OX, 60): c.drawRect(skia.Rect(x, -OY, x + 2, 800), fp('#39448A', 70))
    g(c, -OX, 800, LW - OX, LH - OY, '#3A3456', '#221E36')                    # carpet
    rnd = random.Random(2)
    for _ in range(500): x, y = rnd.uniform(-OX, LW - OX), rnd.uniform(810, LH - OY); c.drawCircle(x, y, 1.6, fp('#4A4370', 120))
    # window + curtains (right)
    wx0, wy0, wx1, wy1 = 1420, 180, 1840, 640
    g(c, wx0 - 16, wy0 - 16, wx1 + 16, wy1 + 16, '#D8DCE6', '#AEB4C4')
    c.save(); c.clipRect(skia.Rect(wx0, wy0, wx1, wy1)); g(c, wx0, wy0, wx1, wy1, '#0B1230', '#3A2E6E')
    for k in range(9):
        bx = wx0 + k * 52; bh = 60 + (k * 37) % 120; g(c, bx, wy1 - bh, bx + 44, wy1, '#1E2350', '#141838')
        for yy in range(int(wy1 - bh + 10), int(wy1 - 6), 16):
            if (yy + k * 7) % 3: c.drawRect(skia.Rect(bx + 10, yy, bx + 16, yy + 7), fp('#FFC060', 200))
    c.drawCircle(wx0 + 90, wy0 + 80, 26, fp('#FFF4D6')); glow(c, wx0 + 90, wy0 + 80, 90, '#FFF2C8', 50); c.restore()
    c.drawRect(skia.Rect((wx0 + wx1) / 2 - 4, wy0, (wx0 + wx1) / 2 + 4, wy1), fp('#C9CED8'))
    for sx, x in ((-1, wx0 - 60), (1, wx1 - 40)):                              # curtains, gathered
        cp = path([(x, wy0 - 40), (x + 100, wy0 - 40), (x + 90 - sx * 20, wy1 + 120), (x + 10, wy1 + 140)])
        c.drawPath(cp, sp(linear(x, 0, x + 100, 0, [col('#3C3A6E'), col('#5A55A0'), col('#3C3A6E')])))
        for k in range(3): c.drawLine(x + 25 + k * 25, wy0 - 30, x + 22 + k * 25 - sx * 10, wy1 + 120, kit.ink(3, '#2C2A55'))
    c.drawRect(skia.Rect(wx0 - 90, wy0 - 52, wx1 + 90, wy0 - 40), fp('#AEB4C4'))
    # framed art print above the bed + bedside lamp glow on the wall
    shadow(c, 870, 210, 1230, 430, 110, 12); g(c, 860, 200, 1220, 420, '#C9A462', '#8C6A36', r=4); g(c, 876, 216, 1204, 404, '#3A6E9C', '#F2C38A')
    c.drawCircle(1100, 300, 40, fp('#FFE3A8')); c.drawPath(path([(876, 404), (1000, 300), (1100, 404)]), fp('#2F5A80')); c.drawPath(path([(980, 404), (1120, 320), (1204, 404)]), fp('#24496A'))
    glow(c, 1330, 520, 260, '#FFD58A', 70)
    # the desk with the kettle tray (left wall, behind the TV)
    g(c, 130, 600, 560, 630, '#6A4A30', '#4E3622'); g(c, 150, 630, 540, 820, '#5A3E28', '#3E2A1A')
    g(c, 200, 560, 320, 600, '#E8E4DC', '#C8C2B6', r=6); c.drawCircle(400, 584, 18, fp('#F4F1EA')); c.drawCircle(450, 584, 18, fp('#F4F1EA'))
    g(c, 220, 500, 290, 562, '#D8DCE2', '#A8AFBA', r=14)                      # kettle
def _hotel_bed(c):
    # headboard + bed (centre) + bedside table with lamp (right)
    g(c, 620, 470, 1340, 640, '#3B4E8C', '#2A3A6E', r=18)
    for k in range(5): c.drawLine(680 + k * 140, 490, 680 + k * 140, 620, kit.ink(3, '#24315E'))
    for k in range(2): rrect(c, 680 + k * 330, 560, 960 + k * 330, 660, 30, sp(linear(0, 560, 0, 660, [col('#FFFFFF'), col('#D9DCE6')])))   # pillows
    g(c, 600, 640, 1360, 860, '#F6F6F9', '#D2D6E2', r=16)                     # duvet top
    g(c, 600, 700, 1360, 770, '#4B5EA8', '#3A4C8E')                           # blue runner
    rrect(c, 900, 690, 980, 708, 4, fp('#0B1230'))                           # phone on the duvet (glow drawn live)
    tx = 1460; g(c, tx - 80, 620, tx + 80, 640, '#6A4A30', '#4E3622'); g(c, tx - 70, 640, tx + 70, 800, '#5A3E28', '#3E2A1A'); contact(c, tx, 800, 90)
    g(c, tx - 16, 540, tx + 16, 620, '#C9A462', '#8C6A36'); c.drawPath(path([(tx - 60, 470), (tx + 60, 470), (tx + 76, 548), (tx - 76, 548)]), sp(linear(0, 470, 0, 548, [col('#FFF0CF'), col('#F3D7A2')])))
    glow(c, tx, 520, 170, '#FFD58A', 120)
def _hotel_front(c):
    # the bed's front side panel + duvet overhang, IN FRONT of the hacker sitting on the bed edge (hides his legs below the coat)
    g(c, 600, 770, 1360, 800, '#E9EBF1', '#C9CEDA', r=10)                    # duvet edge folding over the side
    g(c, 610, 800, 1350, 880, '#2A3A6E', '#1E2A52', r=8); contact(c, 980, 884, 420, 110)   # bed base (navy, matches the headboard)
def _hotel_tv(c):
    # the TV seen from behind/side in the left foreground: dark back panel + thin lit edge; the streaming stick in the HDMI port
    c.drawPath(path([(-OX, 120), (380, 160), (380, 720), (-OX, 780)]), sp(linear(-OX, 0, 380, 0, [col('#0E1020'), col('#1C2036')])))
    c.drawPath(path([(380, 160), (404, 166), (404, 714), (380, 720)]), fp('#9FB8F0', 160))
    c.drawRect(skia.Rect(140, 360, 230, 520), fp('#141628'))                  # wall mount
STICK = (404, 560)                                                            # where the streaming stick plugs in (tv layer coords)
def stick(c, t, x=STICK[0], y=STICK[1], s=1.0, led=True):
    """The TV streaming stick (hero object): a small black stick plugged into the TV's HDMI port, blue-white LED, short cable."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect(0, -16, 18, 16), fp('#2A2E36'))                      # HDMI plug
    rrect(c, 16, -22, 140, 22, 10, sp(linear(0, -22, 0, 22, [col('#3A3E48'), col('#16181E')])))
    c.drawLine(28, -14, 128, -14, kit.ink(2, '#5A5F6C', 160))
    if led: on = .6 + .4 * math.sin(t * 5); c.drawCircle(124, 4, 4, fp('#BFE4FF', int(255 * on))); glow(c, 124, 4, 22, '#BFE4FF', int(120 * on))
    p = skia.Path(); p.moveTo(140, 8); p.cubicTo(180, 20, 170, 80, 210, 120); c.drawPath(p, kit.ink(5, '#1A1C22'))
    c.restore()
HOTEL = Set25('hotel', [('back', .45, _hotel_back), ('bed', .7, _hotel_bed), ('front', 1.0, _hotel_front), ('tv', 1.35, _hotel_tv)],
              actors_after='bed', subject=(980, 560))

# ================================================================== FORUM page (on a screen)
def forum(c, r, t, t0=0.0, n_tiles=90, title='GTA 6 footage', year='2022'):
    """Forum thread inside rect r=(x0,y0,x1,y1): header bar, thread title, poster block, then a 10 x 9 grid of video thumbnails that
    tile in from t0 (fast), a '90 VIDEOS' count on the page itself. Generic forum look (no real logo)."""
    x0, y0, x1, y1 = r; w, h = x1 - x0, y1 - y0; c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
    g(c, x0, y0, x1, y1, '#1B2130', '#121826')
    c.drawRect(skia.Rect(x0, y0, x1, y0 + h * .09), fp('#263452'))
    text(c, 'FORUM', x0 + w * .03, y0 + h * .065, h * .05, WHITE, F_TITLE); text(c, 'Thread', x1 - w * .17, y0 + h * .062, h * .035, '#AFC0E2', F_LABEL, 'right')
    text(c, title, x0 + w * .03, y0 + h * .17, h * .055, WHITE, F_LABEL)
    c.drawCircle(x0 + w * .05, y0 + h * .235, h * .03, fp('#3A4A6A')); rrect(c, x0 + w * .08, y0 + h * .215, x0 + w * .3, y0 + h * .235, 4, fp('#3A4A6A'))
    cols, rows = 10, 9; gx0, gy0, gx1, gy1 = x0 + w * .03, y0 + h * .28, x1 - w * .03, y1 - h * .09
    cw, ch = (gx1 - gx0) / cols, (gy1 - gy0) / rows; shown = 0
    for i in range(min(n_tiles, cols * rows)):
        k = clamp((t - t0 - i * .022) / .12)
        if k <= 0: continue
        shown += 1; cx_, cy_ = gx0 + (i % cols) * cw, gy0 + (i // cols) * ch
        c.saveLayerAlpha(None, int(255 * k))
        g(c, cx_ + cw * .06, cy_ + ch * .08, cx_ + cw * .94, cy_ + ch * .92, ('#FF8A5B', '#7B4FBF', '#2E6E9E')[i % 3], ('#7B2FBF', '#2A1458', '#14284A')[i % 3], r=4)
        c.drawPath(path([(cx_ + cw * .44, cy_ + ch * .34), (cx_ + cw * .44, cy_ + ch * .66), (cx_ + cw * .62, cy_ + ch * .5)]), fp(WHITE, 220))
        c.restore()
    text(c, f'{shown} VIDEOS', x1 - w * .03, y1 - h * .03, h * .05, GOLD, F_TITLE, 'right')
    c.restore(); return shown
