"""EXHIBIT 4: Free to Go (n085-n110) - shots per shot_plan.md. Every element lands on its word (K(line, word))."""
from hk_core import *                                            # noqa: F401,F403
from engine import stages as ST
from engine.paper import card, T, bars, calendar_page, INK, GREY
from hk_places import COURT, court_doors, press
from hk_places2 import HOSPITAL
from hk_props import game_photo, slam_stamp, judge_hand, FG
from hk_props2 import trophy, scales, bills_pile, birth_card, licence_diagram, diary_page
from hk_ch2 import B, emo, cell_door
POL, GUARD = CAST['ukpolice'], CAST['ukguard']

chapter('n085', 4, 'Free to Go')

# ------------------------------------------------------------------ n085 the hospital door unlocks (callback n069)
T85 = K('n085', dt=-.15)
def _keypad(k, tt, green):
    if green: k.drawCircle(1085, 532, 5, fp('#3BD16F')); glow(k, 1085, 532, 26, '#3BD16F', 140)     # keypad LED (real object colour)
def _door_gap(k, u):
    if u <= 0: return
    w = 150 * ease(u); g(k, 1036 - w, 404, 1036, 700, '#F4F8FA', '#DDE6EA'); glow(k, 1036 - w / 2, 560, 140 * ease(u), '#FFFFFF', 90)
@shot('E4 hospital unlocks', T85, trans='dissolve', beats=(T85,) + B('n085', 'January', 'court', 'lifted'))
def e4_unlock(c, t):
    cam = cam_lerp(t, [(T85, dict(x=0, y=-20, zoom=1.0)), (L1('n085') + .3, dict(x=0, y=-20, zoom=1.55))])
    tl = K('n085', 'lifted', -.1)
    HOSPITAL.frame(c, t, cam, lives={'back': lambda k, tt: (_keypad(k, tt, t >= tl), _door_gap(k, (t - tl - .2) / .6))})
    dtag(c, t, K('n085', 'January', -.1), 'JAN 2026')
    if t >= K('n085', 'court'): WG.tag(c, 'COURT RULING', 1450, 250, ku(t, K('n085', 'court'), .4), rot=4, size=40)
    if t >= tl: WG.tag(c, 'HOSPITAL ORDER LIFTED', 960, 930, ku(t, tl, .4), rot=-2, size=44)

# ------------------------------------------------------------------ n086 he walks between two officers
T86 = K('n086', dt=-.1)
@shot('E4 fit to face', T86, trans='cut', beats=(T86,) + B('n086', 'fit', 'charges'))
def e4_walk(c, t):
    wk = clamp((t - T86) / 2.2); cam = dict(x=0, y=40, zoom=1.15)
    def act(k):
        fy = 900 + 60 * wk; s = .62 + .08 * wk
        for x, spec, ph in ((840, POL, .3), (1080, KUR, 0), (1320, POL, .6)):   # right of the name tag
            contact(k, x, fy, 70 * s); kw = dict(hat=True) if spec is POL else dict(hat=True, eyes='dot', mouth='flat', face=-.15, pupil=-.4)
            kit.draw_char(k, x, fy, s, spec, legs=walk_legs(t + ph), rim='#EAF6FF', **kw)
    HOSPITAL.frame(c, t, cam, actors=act)
    name_tag(c, t, T86 + .1, 'ARION KURTAJ', 'THE GTA 6 HACKER')
    if t >= K('n086', 'fit'): WG.tag(c, 'FIT FOR TRIAL', 1450, 200, ku(t, K('n086', 'fit'), .4), rot=4, size=44)

# ------------------------------------------------------------------ n087 the prison cell: the guard finds the phone
T87 = K('n087', dt=-.1)
def prison_cell(c, t, lift=0.0, phone=0.0):
    """A UK prison cell (flat look): painted block walls, a small barred window high up, a steel bunk with a thin blue mattress, a steel
    toilet + sink, the steel door on the right. lift 0..1 tips the mattress up; phone 0..1 shows the hidden phone glowing under it."""
    g(c, 0, 0, W, 880, '#C9CBBF', '#A9AC9E')
    for y in range(40, 880, 64):                                                       # block courses
        c.drawLine(0, y, W, y, kit.ink(2, '#9A9D8E', 120))
        for x in range((y // 64) % 2 * 90, W, 180): c.drawLine(x, y, x, y + 64, kit.ink(2, '#9A9D8E', 90))
    g(c, 0, 880, W, H, '#7A7468', '#5E5A50')
    g(c, 760, 120, 1040, 300, '#20283E', '#141A2C', r=6); glow(c, 900, 210, 260, '#BFD4FF', 60)
    for k in range(1, 6): c.drawRect(skia.Rect(760 + k * 46, 120, 768 + k * 46, 300), fp('#6E7480'))
    c.drawRect(skia.Rect(750, 112, 1050, 128), fp('#8A8E96')); c.drawRect(skia.Rect(750, 296, 1050, 310), fp('#8A8E96'))
    cell_door(c, 1640, 960, 300, 1.0)
    g(c, 1180, 820, 1300, 960, '#B8BEC6', '#8A9098', r=30); g(c, 1170, 800, 1310, 830, '#D2D6DE', '#A0A6B0', r=12)   # steel toilet
    contact(c, 520, 965, 420, 110)
    for x in (130, 910): g(c, x - 12, 760, x + 12, 965, '#8A9098', '#5E646E')                        # bunk legs
    g(c, 100, 740, 940, 790, '#9AA0AA', '#6E747E', r=6)                                              # steel frame
    ph = ease(clamp(phone))
    if ph > 0:
        rrect(c, 560, 712, 660, 736, 8, fp('#14161C')); c.drawRect(skia.Rect(566, 716, 654, 732), fp('#7FB8FF', int(255 * ph))); glow(c, 610, 720, 120 * ph, '#7FB8FF', int(150 * ph))
    c.save(); c.translate(100, 740); c.rotate(-16 * ease(clamp(lift))); g(c, 0, -70, 840, 0, '#3E5A8A', '#2C4470', r=18); c.drawRect(skia.Rect(20, -66, 820, -58), fp('#5A78AA')); c.restore()   # hinged at the head: the guard lifts the end by his hand   # thicker, tipped less: read as a mattress, not a bar   # mattress, hinged at the foot
@shot('E4 prison phone', T87, trans='cut', beats=(T87,) + B('n087', 'March', 'prison', 'caught', 'phone'))
def e4_cell(c, t):
    lift = ku(t, K('n087', 'caught', -.2), .5); ph = ku(t, K('n087', 'phone', -.1), .3)
    c.save(); zoom_c(c, 1.0 + .12 * ku(t, T87, 2.8), 700, 760); prison_cell(c, t, lift, ph)
    contact(c, 960, 990, 80)
    kit.draw_char(c, 960, 990, .95, GUARD, face=-.5, pupil=-.9, eyes='wide' if ph > .5 else 'dot', brow=.3 if ph > .5 else 0, mouth='o' if ph > .5 else 'flat',
                  arms=('present', 'hold') if lift > 0 else ('down', 'down'))
    c.restore()
    dtag(c, t, K('n087', 'March', -.1), 'MARCH 2026')
    if t >= K('n087', 'prison'): WG.tag(c, 'PRISON', 300, 120, ku(t, K('n087', 'prison'), .4), rot=-4, size=40)
    if t >= K('n087', 'phone'): WG.tag(c, 'HIDDEN PHONE', 610, 560, ku(t, K('n087', 'phone'), .4), rot=-6, size=40, hang=(610, 712))

# ------------------------------------------------------------------ n088 the 999 message
T88 = K('n088', dt=-.1)
@shot('E4 999 message', T88, trans='cut-in', beats=(T88,) + B('n088', 'mocking', '999', '911'))
def e4_999(c, t):
    c.save(); zoom_c(c, 1.0 + .05 * ku(t, T88, 4)); ST.bg(c, 'phone', t)
    x0, y0, x1, y1 = ST.AREA['phone']['box']
    if t >= K('n088', '999', -.3):                                                    # the recipient: 999
        a = ku(t, K('n088', '999', -.3), .3); text(c, 'TO: 999', (x0 + x1) / 2, y0 + 70, 56, '#FFFFFF', F_TITLE, 'center', int(255 * a))
    if t >= K('n088', 'mocking', -.1):                                                # the message bubble: scribble lines + a smirk face
        u = ku(t, K('n088', 'mocking', -.1), .35); bx0, by0 = x0 + 40, y0 + 120
        rrect(c, bx0, by0, bx0 + (x1 - x0 - 80) * u, by0 + 150, 26, fp('#FFFFFF'))
        if u > .9:
            for i in range(2): rrect(c, bx0 + 30, by0 + 40 + i * 44, bx0 + 250 - i * 60, by0 + 58 + i * 44, 8, fp('#C9D2E3'))
            cx, cy = x1 - 110, by0 + 75; c.drawCircle(cx, cy, 40, fp(GOLD)); c.drawCircle(cx - 14, cy - 8, 5, fp(INK)); c.drawCircle(cx + 14, cy - 8, 5, fp(INK))
            c.drawArc(skia.Rect(cx - 20, cy - 4, cx + 22, cy + 22), 10, 140, False, kit.ink(5, INK))
        if t >= K('n088', '999'): text(c, 'SENT', x1 - 40, by0 + 190, 30, '#BFE4FF', F_LABEL, 'right')
    c.restore()
    if t >= K('n088', '911', -.5): WG.tag(c, "999 = BRITAIN'S 911", 400, 560, ku(t, K('n088', '911', -.5), .4), rot=-4, size=48)

# ------------------------------------------------------------------ n089-n090 the court diary: NOV 9 -> NOV 16
T89 = K('n089', dt=-.1)
@shot('E4 trial date', T89, trans='cut', beats=(T89,) + B('n089', 'six', 'November'))
def e4_diary(c, t):
    desk_top(c, t); c.save(); zoom_c(c, 1.0 + .06 * ku(t, T89, 3))
    diary_page(c, 960, 560, 460, 'NOVEMBER', '9', 'TRIAL STARTS', -3, ku(t, K('n089', 'November'), .6)); c.restore()
    if t >= K('n089', 'six'): WG.tag(c, '6-WEEK TRIAL', 1450, 300, ku(t, K('n089', 'six'), .4), rot=5, size=44)
T90 = K('n090', dt=-.1)
@shot('E4 a week in', T90, trans='cut-in', beats=(T90,) + B('n090', 'week', 'everything'))
def e4_flip(c, t):
    desk_top(c, t); tf = K('n090', 'week', -.1); f = clamp((t - tf) / .45)
    c.save(); zoom_c(c, 1.08 + .04 * ku(t, T90, 2))
    if f < .5: c.save(); c.translate(960, 0); c.scale(1, 1); diary_page(c, 0, 560, 460, 'NOVEMBER', '9', 'TRIAL STARTS', -3, 1.0); c.restore()
    if f > 0:                                                                       # the page turns over (squash on y)
        c.save(); c.translate(960, 560); sy = abs(math.cos(f * math.pi)); c.scale(1, max(sy, .02)); c.translate(0, -560)
        if f >= .5: diary_page(c, 0, 560, 460, 'NOVEMBER', '16', 'PLEA HEARING', -3, ku(t, K('n090', 'everything'), .5))
        else: g(c, -240, 300, 240, 820, '#FFFDF7', '#EDE8DA')
        c.restore()
    c.restore()
    if t >= K('n090', 'everything'): WG.tag(c, 'EVERYTHING CHANGES', 1450, 260, ku(t, K('n090', 'everything'), .4), rot=4, size=40)

# ------------------------------------------------------------------ n091-n093 the plea: court doors -> charge sheet -> on file
def charge_sheet(c, x, y, w, t, ticks=(), labels=(), rot=-2):
    """The charge sheet (paper.card): 13 charges; ticks[i] = time charge i gets its red GUILTY tick; labels[i] = (name, t) typed in."""
    h = w * 1.25; card(c, x, y, w, h, rot); T(c, 'R  v  ARION KURTAJ', w * .08, h * .08, w * .05, INK, F_TYPE); T(c, 'CHARGES', w * .92, h * .08, w * .05, INK, F_TITLE, 'right')
    c.drawLine(w * .08, h * .11, w * .92, h * .11, kit.ink(3, INK))
    for i in range(6):
        yy = h * (.19 + i * .12); lab = labels[i] if i < len(labels) else None
        if lab and t >= lab[1]:
            s = lab[0]; n = int(len(s) * clamp((t - lab[1]) / .45)); T(c, s[:n], w * .1, yy + w * .02, w * .062, INK, F_TYPE)
        else: bars(c, w * .1, yy - w * .01, w * .7, 1, h=w * .022, gap=10, seed=i)
        if i < len(ticks) and t >= ticks[i]:
            k = clamp((t - ticks[i]) / .2); cx = w * .86
            c.drawLine(cx - 20, yy, cx - 20 + 12 * min(k * 2, 1), yy + 12 * min(k * 2, 1), kit.ink(7, RED))
            if k > .5: c.drawLine(cx - 8, yy + 12, cx - 8 + 30 * (k - .5) * 2, yy + 12 - 36 * (k - .5) * 2, kit.ink(7, RED))
    T(c, '+ 7 MORE CHARGES', w * .1, h * .93, w * .045, GREY, F_TYPE); c.restore()
T91 = K('n091', dt=-.1)
@shot('E4 guilty six', T91, trans='cut', beats=(T91,) + B('n091', 'November', 'guilty', 'six'))
def e4_plea(c, t):
    tg = K('n091', 'guilty', -.15)
    if t < tg:
        u = clamp((t - T91) / max(tg - T91, .3)); cam = dict(x=0, y=60 + 140 * u, zoom=1.0 + 1.6 * ease(u))
        COURT.frame(c, t, cam, lives={'building': lambda k, tt: court_doors(k, tt, u)})
    else:
        desk_top(c, t); c.save(); zoom_c(c, 1.0 + .04 * ku(t, tg, 2))
        t6 = K('n091', 'six', -.1); charge_sheet(c, 960, 520, 700, t, ticks=[t6 + i * .14 for i in range(6)]); c.restore()
        if t >= K('n091', 'guilty'): WG.tag(c, 'GUILTY PLEAS', 1520, 200, ku(t, K('n091', 'guilty'), .4), rot=5, size=44)
    dtag(c, t, K('n091', 'November', -.1), 'NOV 16, 2026')
T92 = K('n092', dt=-.1)
@shot('E4 charges named', T92, trans='cut-in', beats=(T92,) + B('n092', 'Fraud', 'Computer', 'prison'))
def e4_named(c, t):
    desk_top(c, t); c.save(); zoom_c(c, 1.1, 960, 490)
    lab = [('FRAUD', K('n092', 'Fraud', -.1)), ('COMPUTER MISUSE', K('n092', 'Computer', -.1)), ('PHONE IN PRISON', K('n092', 'prison', -.2))]
    charge_sheet(c, 960, 490, 640, t, ticks=[T92 - 5] * 6, labels=lab); c.restore()
    if t >= K('n092', 'prison'):                                                    # the phone in an evidence bag drops beside the sheet
        u = ku(t, K('n092', 'prison'), .35); x, y = 1560, 640 - 500 * (1 - u)
        c.save(); c.translate(x, y); c.rotate(8); shadow(c, -150, -200, 150, 200, 110, 14); g(c, -150, -200, 150, 200, '#E8F0F6', '#C9D6E0', r=10)
        c.drawRect(skia.Rect(-150, -200, 150, -160), fp(RED)); text(c, 'EVIDENCE', 0, -170, 28, '#FFFFFF', F_LABEL, 'center')
        rrect(c, -60, -100, 60, 120, 16, fp('#14161C')); rrect(c, -50, -88, 50, 104, 10, fp('#2A3346')); c.restore()
T93 = K('n093', dt=-.1)
@shot('E4 on file', T93, trans='cut', beats=(T93,) + B('n093', 'Seven', 'file'))
def e4_file(c, t):
    g(c, 0, 0, W, H, '#3A4256', '#262C3C'); glow(c, 960, 260, 900, '#FFD58A', 40)
    shut = ku(t, K('n093', 'file', -.2), .4); c.save(); zoom_c(c, 1.0 + .08 * ku(t, T93, 2))
    shadow(c, 560, 200, 1360, 1080, 120, 20); g(c, 560, 200, 1360, 1080, '#8A919C', '#626872', r=10)   # the filing cabinet
    for i, y in enumerate((220, 520)):
        if i == 0: continue
        g(c, 590, y, 1330, y + 270, '#A3AAB4', '#7C838E', r=6)
    dy = 420 * (1 - shut); y0 = 250 + 0
    g(c, 590, y0 + dy - 30, 1330, y0 + dy + 240, '#A3AAB4', '#7C838E', r=6)                          # the top drawer slides in
    g(c, 880, y0 + dy + 90, 1040, y0 + dy + 120, '#D2D6DE', '#9AA0AE', r=10)                         # handle
    card(c, 860, y0 + dy + 150, 200, 70, 0, col='#FFFDF7'); T(c, 'ON FILE', 100, 48, 34, INK, F_TITLE, 'center'); c.restore()
    if shut < .98:                                                                   # the folder of 7 charges inside the open drawer
        c.save(); c.clipRect(skia.Rect(590, 0, 1330, y0 + dy - 30)); fy = y0 + dy - 30 - 150 * clamp((t - K('n093', 'Seven')) / .4)
        g(c, 680, fy, 1240, fy + 260, '#E9D8A6', '#CDB98C', r=8); text(c, '7 MORE CHARGES', 960, fy + 90, 46, '#6A4426', F_TITLE, 'center'); c.restore()
    c.restore()

# ------------------------------------------------------------------ n094-n098 launch night
def store(c, t, boxes=6, lifted=(), cheer=-1.0, queue=True):
    """A game store at midnight (flat look): dark navy shop, a lit counter shelf of GTA VI boxes, a MIDNIGHT LAUNCH banner, a wall clock at
    12:00, a queue of fans (faceless silhouettes) behind a rope. lifted[i] = 0..1 lifts box i off the shelf."""
    g(c, 0, 0, W, H, '#1A2050', '#0E1230'); glow(c, 960, 380, 900, '#FFC060', 50)
    for x in range(0, W, 240): c.drawRect(skia.Rect(x, 0, x + 4, 760), fp('#2A3270', 120))
    g(c, 560, 130, 1360, 240, '#0B1230', '#0B1230', r=12); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(560, 130, 1360, 240), 12, 12), kit.ink(5, GOLD))
    text(c, 'MIDNIGHT LAUNCH', 960, 206, 64, GOLD, F_TITLE, 'center'); glow(c, 960, 185, 420, GOLD, 40)
    c.drawCircle(350, 230, 80, fp('#FFFDF7')); c.drawCircle(350, 230, 80, kit.ink(8, '#2A2C36'))
    c.drawLine(350, 230, 350, 172, kit.ink(8, INK)); c.drawLine(350, 230, 350, 184, kit.ink(5, INK))
    g(c, 360, 640, 1560, 680, '#8A5E34', '#6A4426'); g(c, 360, 680, 1560, 760, '#5A3E24', '#3E2A18')   # the shelf
    glow(c, 960, 560, 700, '#FFE3A0', 50)
    for i in range(boxes):
        x = 470 + i * 196; lu = lifted[i] if i < len(lifted) else 0
        if lu >= 1: continue
        y = 520 - 700 * ease(lu); FG.gta_box(c, x, y, 150)
        if lu > 0: g(c, x - 22, y + 70, x + 22, y + 600, '#0B1230', '#0B1230', r=22); c.drawOval(skia.Rect(x - 36, y + 50, x + 36, y + 110), fp('#0B1230'))         # a fan's arm (silhouette) lifting it
    g(c, 0, 760, W, H, '#2A2440', '#1A1630')
    if queue:
        for k in range(9):
            x = 160 + k * 200; up = 1.0 if cheer >= 0 and t >= cheer + k * .05 else 0.0
            sil(c, x, 1060 + (k % 2) * 20, 300, seed=k + 3, a=235, colr='#0B1230', arms_up=up)
        c.drawLine(80, 880, 1840, 880, kit.ink(8, '#C9962E'))
T94 = K('n094', dt=-.1)
@shot('E4 launch store', T94, trans='whip', beats=(T94,) + B('n094', 'Three', 'GTA', 'comes'))
def e4_store(c, t):
    c.save(); zoom_c(c, 1.12 - .1 * ku(t, T94, 3), 960, 520); store(c, t, cheer=K('n094', 'comes', -.1)); c.restore()
    dtag(c, t, K('n094', 'Three', -.1), 'NOV 19, 2026')
    if t >= K('n094', 'GTA'): WG.tag(c, 'GTA VI - OUT NOW', 960, 300, ku(t, K('n094', 'GTA'), .4), rot=-3, size=46)
T95 = K('n095', dt=-.1)
def tv_room(c, x, y, w, on, seed):
    h = w * .62; rnd = random.Random(seed); g(c, x, y, x + w, y + h, ('#2E3770', '#3A2E6E', '#26306A')[seed % 3], '#1A2050')
    glow(c, x + w * .15, y + h * .3, w * .25, '#FFC060', 60)                                         # a lamp in the corner
    tw = w * .56; tx, ty = x + w * .22, y + h * .16; g(c, tx - 8, ty - 8, tx + tw + 8, ty + tw * .5625 + 8, '#0B0C10', '#16181E', r=4)
    if on > 0:
        c.save(); c.clipRect(skia.Rect(tx, ty, tx + tw, ty + tw * .5625)); FG.cover_art(c, tx, ty, tx + tw, ty + tw * .5625); c.restore()
        glow(c, tx + tw / 2, ty + tw * .3, tw * .8, '#FF9A6A', int(60 * on))
    g(c, x + w * .1, y + h * .8, x + w * .9, y + h, '#6A4A30', '#4E3622')                            # the sofa back (we sit behind it)
    for k in range(rnd.randint(1, 3)): c.drawCircle(x + w * (.3 + k * .2), y + h * .78, w * .05, fp('#0B1230'))   # heads
@shot('E4 TV grid', T95, trans='through', beats=(T95,) + B('n095', 'midnight', 'millions'))
def e4_tvs(c, t):
    z = 3.2 - 2.2 * ease(clamp((t - T95) / 1.2)); c.save(); zoom_c(c, z, 960, 520)
    g(c, 0, 0, W, H, '#0B1230', '#0B1230'); tm = K('n095', 'millions', -.5)
    for i in range(16):
        r_, k = divmod(i, 4); x, y = 40 + k * 470, 30 + r_ * 262
        order = [5, 10, 0, 15, 3, 12, 6, 9, 1, 14, 2, 13, 7, 8, 4, 11].index(i)
        on = 1.0 if i in (5, 6, 9, 10) and t < tm else clamp((t - tm - order * .06) / .1)
        tv_room(c, x, y, 450, on, i)
    c.restore()
    dtag(c, t, K('n095', 'midnight'), '12:00 AM')
    if t >= K('n095', 'millions'): WG.tag(c, 'MILLIONS OF CONSOLES', 1400, 980, ku(t, K('n095', 'millions'), .4), rot=3, size=42)
T96 = K('n096', dt=-.1)
@shot('E4 day one', T96, trans='flash', beats=(T96,) + B('n096', '32.5', '$3.79', 'day', 'Take-Two'))
def e4_dayone(c, t):
    desk_top(c, t); c.save(); zoom_c(c, 1.0 + .06 * ku(t, T96, 6))
    r_ = game_photo(c, 700, 540, 560, rot=-3)
    tc = K('n096', '32.5', -.1)
    if t >= tc:                                                                     # copies: a white count on a navy strip under the photo
        v = 32.5e6 * ease_out(clamp((t - tc) / .9)); g(c, 1030, 680, 1650, 790, '#0B1230', '#0B1230', r=12)
        text(c, f'{int(v):,} COPIES', 1340, 752, 52, '#FFFFFF', F_TITLE, 'center')
    tb = K('n096', '$3.79', -.1)
    if t >= tb:                                                                     # the money: gold, pinned on the photo's right edge
        k = pop_k2(t, tb); c.save(); c.translate(1340, 520); c.scale(k, k); c.translate(-1340, -520)
        WG.counter(c, 0, 0, 0, 3.79e9 * ease_out(clamp((t - tb - .1) / 1.2)), 1.0, unit='$', size=80, panel=True, box=(1010, 420, 1690, 620)); c.restore()
    c.restore()
    if t >= K('n096', 'day'): WG.tag(c, 'DAY ONE', 1340, 330, ku(t, K('n096', 'day'), .4), rot=-4, size=44)
    if t >= K('n096', 'Take-Two'): WG.tag(c, 'TAKE-TWO SAYS', 1340, 880, ku(t, K('n096', 'Take-Two'), .4), rot=4, size=40)
T97 = K('n097', dt=-.1)
@shot('E4 trophy', T97, trans='cut', beats=(T97,) + B('n097', 'biggest', 'entertainment'))
def e4_trophy(c, t):
    g(c, 0, 0, W, H, '#14182E', '#0B0E1E'); glow(c, 960, 360, 800, '#FFD58A', 60)
    c.save(); zoom_c(c, 1.0 + .08 * ku(t, T97, 3), 960, 400)
    g(c, 380, 860, 1540, 930, '#2A2C36', '#15161E', r=8)                                         # the shelf
    c.save(); c.translate(1360, 820); FG.taketwo_logo(c, 0, 0, 1.0); c.restore()
    trophy(c, 900, 860, 600, ku(t, K('n097', 'biggest', -.3), .6)); c.restore()
    if t >= K('n097', 'biggest'): WG.tag(c, 'TAKE-TWO SAYS', 1450, 240, ku(t, K('n097', 'biggest'), .4), rot=4, size=40)
    if t >= K('n097', 'entertainment'): WG.tag(c, 'IN ENTERTAINMENT HISTORY', 760, 160, ku(t, K('n097', 'entertainment'), .4), rot=-3, size=40)
T98 = K('n098', dt=-.1)
@shot('E4 in hands', T98, trans='cut', beats=(T98,) + B('n098', 'most', 'Finally', 'hands'))
def e4_hands(c, t):
    tf = K('n098', 'Finally', -.2); lifted = [clamp((t - tf - i * .22) / .6) for i in range(6)]
    c.save(); zoom_c(c, 1.25, 960, 440); store(c, t, lifted=lifted, queue=False); c.restore()
    if t >= K('n098', 'most'): WG.tag(c, 'MOST WANTED GAME ON EARTH', 960, 920, ku(t, K('n098', 'most'), .4), rot=-2, size=42)
    if t >= K('n098', 'hands'): WG.tag(c, 'SOLD OUT', 1500, 250, ku(t, K('n098', 'hands'), .4), rot=5, size=44)

# ------------------------------------------------------------------ n099-n104 the sentencing
T99 = K('n099', dt=-.1)
@shot('E4 sentencing day', T99, trans='cut', beats=(T99,) + B('n099', 'November', 'Woolwich'))
def e4_court(c, t):
    cam = cam_lerp(t, [(T99, dict(x=0, y=-220, zoom=1.15)), (L1('n099') + .3, dict(x=0, y=60, zoom=1.3))])
    COURT.frame(c, t, cam, lives={'fore': lambda k, tt: press(k, tt, (K('n099', 'Woolwich'),))})
    dtag(c, t, K('n099', 'November', -.1), 'NOV 23, 2026')
    if t >= K('n099', 'Woolwich'): WG.tag(c, 'WOOLWICH CROWN COURT', 960, 170, ku(t, K('n099', 'Woolwich'), .4), rot=-2, size=46)
def bench(c):
    g(c, 0, 0, W, H, '#4A2C18', '#2E1A0E')
    for k in range(30): c.drawLine(0, k * 38, W, k * 38 + 12, kit.ink(2, '#3A2212', 80))
    glow(c, 900, 400, 800, '#FFD58A', 40)
def sentence_sum(c, t, t9, t2, t7=-1):
    """The judge's sentence sum on a paper card: 9 YEARS starting point, minus 2 (hospital) struck in red, then the 7 YEARS stamp."""
    w, h = 880, 640; card(c, 960, 520, w, h, -2)
    T(c, 'SENTENCE', 60, 90, 54, INK, F_TITLE); c.drawLine(60, 112, w - 60, 112, kit.ink(3, INK))
    if t >= t9:
        n = int(len('Starting point:  9 YEARS') * clamp((t - t9) / .5)); T(c, 'Starting point:  9 YEARS'[:n], 60, 220, 52, INK, F_TYPE)
    if t >= t2:
        u = clamp((t - t2) / .4); T(c, '- 2 YEARS  (time in hospital)'[:int(29 * u)], 60, 320, 46, RED, F_TYPE)
    if t7 >= 0 and t >= t7: slam_stamp(c, '7 YEARS', w * .5, 500, t - t7, RED, -6, 110)
    c.restore()
T100 = K('n100', dt=-.1)
@shot('E4 nine minus two', T100, trans='cut', beats=(T100,) + B('n100', 'judge', 'nine', 'two', 'hospital'))
def e4_nine(c, t):
    bench(c); c.save(); zoom_c(c, 1.0 + .06 * ku(t, T100, 4))
    sentence_sum(c, t, K('n100', 'nine', -.1), K('n100', 'two', -.1))
    pd = ku(t, K('n100', 'two', -.2), .3); judge_hand(c, 1560 - 120 * pd, 780 - 400 * pd, .9, 1 - pd); c.restore()
T101 = K('n101', dt=-.1)
@shot('E4 scales', T101, trans='cut', beats=(T101,) + B('n101', 'weigh', 'Kurtaj', 'young', 'diagnoses'))
def e4_scales(c, t):
    bench(c); g(c, 0, 900, W, H, '#6A4426', '#4A2C18')
    tb, ty = K('n101', 'Kurtaj', -.2), K('n101', 'young', -.2)
    tilt = -.8 * ku(t, tb, .5) + .55 * ku(t, ty, .6)
    left = (lambda k, px, py: bills_pile(k, px, py, 4, 170)) if t >= tb else None
    right = (lambda k, px, py: birth_card(k, px, py, 190)) if t >= ty else None
    c.save(); zoom_c(c, 1.0 + .08 * ku(t, T101, 4), 960, 560); scales(c, 960, 960, 680, tilt, left, right); c.restore()
    if t >= K('n101', 'Kurtaj'): WG.tag(c, 'WHAT HE DID', 420, 260, ku(t, K('n101', 'Kurtaj'), .4), rot=-4, size=42)
    if t >= K('n101', 'young'): WG.tag(c, 'AGE 21', 1500, 260, ku(t, K('n101', 'young'), .4), rot=4, size=42)
    if t >= K('n101', 'diagnoses'): WG.tag(c, 'HIS DIAGNOSES', 1500, 360, ku(t, K('n101', 'diagnoses'), .4), rot=-3, size=40)
T102 = K('n102', dt=-.1)
@shot('E4 seven years', T102, trans='cut-in', beats=(T102,) + B('n102', 'Seven'))
def e4_seven(c, t):
    bench(c); c.save(); zoom_c(c, 1.12 + .05 * ku(t, T102, 1.2), 960, 560)
    sentence_sum(c, t, -1, -1, K('n102', 'Seven', -.05)); c.restore()
T103 = K('n103', dt=-.1)
CAL = [('SEPT', '2022'), ('JAN', '2023'), ('JUL', '2023'), ('JAN', '2024'), ('JUL', '2024'), ('JAN', '2025'), ('JUL', '2025'), ('JAN', '2026'), ('NOV', '2026')]
MNUM = {'SEPT': '9', 'JAN': '1', 'JUL': '7', 'NOV': '11'}
@shot('E4 four years', T103, trans='cut', beats=(T103,) + B('n103', 'already', 'four', 'locked'))
def e4_cal(c, t):
    g(c, 0, 0, W, H, '#C9CBBF', '#A9AC9E'); glow(c, 960, 300, 800, '#FFFFFF', 50)
    tf = K('n103', 'four', -.3); n = int(clamp((t - tf) / 1.0) * (len(CAL) - 1))
    c.save(); zoom_c(c, 1.0 + .06 * ku(t, T103, 2.4)); c.drawCircle(960, 300, 10, fp('#5E626A'))
    mon, yr = CAL[n]; calendar_page(c, 780, 320, -2, mon=yr, day=MNUM[mon], dow=mon)
    if n < len(CAL) - 1 and t >= tf:                                                    # a page flying off
        f = ((t - tf) / 1.0 * (len(CAL) - 1)) % 1; c.save(); c.translate(960 + 500 * f, 500 - 300 * f); c.rotate(30 * f)
        c.saveLayerAlpha(None, int(255 * (1 - f))); pm, py_ = CAL[max(n - 1, 0)]; calendar_page(c, -180, -180, 0, mon=py_, day=MNUM[pm], dow=pm); c.restore(); c.restore()
    c.restore()
    if t >= K('n103', 'locked'): WG.tag(c, '4 YEARS LOCKED UP', 1450, 860, ku(t, K('n103', 'locked'), .4), rot=-4, size=44)
T104 = K('n104', dt=-.1)
@shot('E4 time counted', T104, trans='cut', beats=(T104,) + B('n104', 'custody', 'hospital', 'counted'))
def e4_counted(c, t):
    desk_top(c, t); c.save(); zoom_c(c, 1.0 + .04 * ku(t, T104, 3))
    w, h = 1300, 520; card(c, 960, 540, w, h, -1)
    T(c, 'THE SENTENCE: 7 YEARS', 60, 90, 54, INK, F_TITLE)
    x0, y0, sw = 60, 190, (w - 120) / 7
    for i in range(7): c.drawRect(skia.Rect(x0 + i * sw + 4, y0, x0 + (i + 1) * sw - 4, y0 + 150), kit.ink(4, INK))
    for i in range(7): T(c, str(i + 1), x0 + i * sw + sw / 2, y0 + 200, 30, GREY, F_TYPE, 'center')
    uc = ku(t, K('n104', 'custody', -.1), .5); uh = ku(t, K('n104', 'hospital', -.1), .5)
    if uc > 0: c.drawRect(skia.Rect(x0 + 8, y0 + 4, x0 + 8 + (sw * 1.2 - 8) * uc, y0 + 146), fp('#5A6078')); T(c, 'CUSTODY', x0 + 14, y0 + 86, 24, '#FFFFFF', F_TITLE) if uc > .9 else None
    if uh > 0: c.drawRect(skia.Rect(x0 + sw * 1.2 + 4, y0 + 4, x0 + sw * 1.2 + 4 + (sw * 2.8 - 12) * uh, y0 + 146), fp('#7FA6C9')); T(c, 'HOSPITAL', x0 + sw * 2.2, y0 + 90, 40, '#FFFFFF', F_TITLE) if uh > .9 else None
    if t >= K('n104', 'counted'):
        u = ku(t, K('n104', 'counted'), .4); c.drawLine(x0 + 4, y0 + 260, x0 + 4 + (sw * 4 - 8) * u, y0 + 260, kit.ink(10, GOLD))
        if u > .9: T(c, '4 YEARS ALREADY SERVED', x0 + sw * 2, y0 + 310, 36, INK, F_TYPE, 'center')
    c.restore(); c.restore()

# ------------------------------------------------------------------ n105-n107 he walks out
T105 = K('n105', dt=-.1)
@shot('E4 walks out', T105, trans='dissolve', beats=(T105,) + B('n105', 'walks', 'licen', 'same'))
def e4_out(c, t):
    tw = K('n105', 'walks', -.3); wk = clamp((t - tw) / 2.0); ko = ku(t, T105, .6)
    cam = cam_lerp(t, [(T105, dict(x=0, y=100, zoom=2.0)), (L1('n105') + .3, dict(x=0, y=95, zoom=1.85))])
    def act(k):
        if t < tw: return
        fy, s_ = 760 + 40 * wk, .2 + .05 * wk; contact(k, 960, fy, 22 + 6 * wk)
        kit.draw_char(k, 960, fy, s_, KUR, hat=True, rim=RIM_WARM, legs=walk_legs(t) if wk < 1 else None, eyes='dot', mouth='flat', face=.1)
    COURT.frame(c, t, cam, lives={'building': lambda k, tt: court_doors(k, tt, ko), 'fore': lambda k, tt: press(k, tt, (K('n105', 'walks'), K('n105', 'same')))}, actors=act)
    name_tag(c, t, K('n105', 'walks'), 'ARION KURTAJ', 'RELEASED ON LICENCE')
    if t >= K('n105', 'same'): WG.tag(c, 'THE SAME DAY', 1500, 200, ku(t, K('n105', 'same'), .4), rot=4, size=44)
T106 = K('n106', dt=-.1)
@shot('E4 licence', T106, trans='cut', beats=(T106,) + B('n106', 'licen', 'parole', 'Break', 'back'))
def e4_licence(c, t):
    desk_top(c, t); c.save(); zoom_c(c, 1.0 + .05 * ku(t, T106, 4))
    tb = K('n106', 'Break', -.1)
    licence_diagram(c, 960, 560, 1100, ku(t, K('n106', 'licen', -.1), .4), (t - tb) / (K('n106', 'back') - tb + .3) if t >= tb else -1); c.restore()
    if t >= K('n106', 'parole'): WG.tag(c, "BRITAIN'S PAROLE", 1500, 200, ku(t, K('n106', 'parole'), .4), rot=4, size=42)
T107 = K('n107', dt=-.1)
def billboard(k, tt, on):
    if on <= 0: return                                                   # rises from behind the building when lit (an unlit box half off-screen read as a glitch)
    k.save(); k.translate(0, (1 - on) * 300)
    x0, y0, x1, y1 = 1280, 70, 1800, 330
    for x in (1380, 1700): g(k, x - 10, y1, x + 10, 760, '#3A3E4A', '#262A34')
    g(k, x0 - 14, y0 - 14, x1 + 14, y1 + 14, '#2A2C36', '#15161E', r=6)
    k.save(); k.clipRect(skia.Rect(x0, y0, x1, y1)); FG.cover_art(k, x0, y0, x1, y1); k.restore(); glow(k, (x0 + x1) / 2, (y0 + y1) / 2, 400 * on, '#FF9A6A', int(60 * on))
    k.restore()
@shot('E4 free', T107, trans='cut', beats=(T107,) + B('n107', 'biggest', 'leaked', 'outside', 'Free'))
def e4_free(c, t):
    cam = cam_lerp(t, [(T107, dict(x=140, y=120, zoom=1.5)), (L1('n107') + .3, dict(x=0, y=40, zoom=1.0))])
    def act(k): contact(k, 960, 800, 26); kit.draw_char(k, 960, 800, .25, KUR, hat=True, rim=RIM_WARM, eyes='dot', mouth='flat', face=.3, pupil=.6)
    COURT.frame(c, t, cam, actors=act, lives={'sky': lambda k, tt: billboard(k, tt, ku(t, K('n107', 'leaked', -.5), .6)),
                                               'fore': lambda k, tt: press(k, tt, (K('n107', 'biggest'), K('n107', 'outside')))})
    if t >= K('n107', 'Four'): WG.tag(c, '4 DAYS AFTER LAUNCH', 420, 160, ku(t, K('n107', 'Four'), .4), rot=-4, size=40)
    typed(c, 'FREE.', t, K('n107', 'Free', -.1), .3, y=840, size=80, gold_words=('FREE.',))

# ------------------------------------------------------------------ n108-n110 the judge's words, the online limits
def quote_card(c, t, t1, t2=None):
    w, h = 1100, 520; card(c, 960, 520, w, h, -2, kind='lined')
    q1 = '"Don\'t waste those talents."'; n = int(len(q1) * clamp((t - t1) / 1.0)); T(c, q1[:n], 70, 190, 64, INK, TYPE_FONT)
    if t2 is not None and t >= t2:
        q2 = '"...a very talented young man."'; n = int(len(q2) * clamp((t - t2) / 1.0)); T(c, q2[:n], 70, 330, 56, INK, TYPE_FONT)
    T(c, '- the judge, 23 Nov 2026', w - 70, h - 50, 34, GREY, TYPE_FONT, 'right'); c.restore()
T108 = K('n108', dt=-.1)
@shot('E4 judge quote', T108, trans='cut', beats=(T108,) + B('n108', 'warning', 'Don', 'talents'))
def e4_quote(c, t):
    desk_top(c, t); c.save(); zoom_c(c, 1.0 + .05 * ku(t, T108, 3)); quote_card(c, t, K('n108', 'Don', -.1)); c.restore()
    if t >= K('n108', 'warning'): WG.tag(c, "THE JUDGE'S WARNING", 1480, 180, ku(t, K('n108', 'warning'), .4), rot=4, size=40)
T109 = K('n109', dt=-.1)
@shot('E4 talented', T109, trans='cut-in', beats=(T109,) + B('n109', 'calls', 'talented', 'man'))
def e4_talent(c, t):
    tk = K('n109', 'man', .2)
    if t < tk:
        desk_top(c, t); c.save(); zoom_c(c, 1.12, 960, 420); quote_card(c, t, -9, K('n109', 'calls', -.1)); c.restore()
    else:                                                                                # Kurtaj close: he blinks, says nothing
        g(c, 0, 0, W, H, '#2E3770', '#1A2050'); glow(c, 960, 380, 700, '#FFD58A', 50)
        blink = 'closed' if 0 < (t - tk) % 1.6 < .12 else 'dot'
        contact(c, 960, 1500, 200); kit.draw_char(c, 960, 1500, 2.2, KUR, hat=True, rim=RIM_WARM, eyes=blink, mouth='flat', face=-.1, pupil=.2, brow=.1)
T110 = K('n110', dt=-.1)
@shot('E4 online limits', T110, trans='cut', beats=(T110,) + B('n110', 'five', 'limits', 'online'))
def e4_limits(c, t):
    c.save(); zoom_c(c, 1.0 + .06 * ku(t, T110, 3)); ST.bg(c, 'phone', t); x0, y0, x1, y1 = ST.AREA['phone']['box']
    tl = K('n110', 'limits', -.1)
    for i in range(6):
        r_, k = divmod(i, 3); s = 100; cx = x0 + 80 + k * 155; cy = y0 + 80 + r_ * 160
        rrect(c, cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, 24, fp('#3A4256')); c.drawCircle(cx, cy, 26, fp('#C9D2E3'))   # generic app icons (no brands)
        if t >= tl + i * .1:
            u = ku(t, tl + i * .1, .2); c.save(); c.translate(cx + 30, cy + 30); c.scale(u, u)
            c.drawArc(skia.Rect(-18, -40, 18, -4), 180, 180, False, kit.ink(8, GOLD)); rrect(c, -26, -16, 26, 26, 6, fp(GOLD)); c.restore()
    c.restore()
    if t >= K('n110', 'five'): WG.tag(c, '5 YEARS', 1460, 300, ku(t, K('n110', 'five'), .4), rot=5, size=56)
    if t >= K('n110', 'online'): WG.tag(c, 'POLICE ASK FOR ONLINE LIMITS', 960, 960, ku(t, K('n110', 'online'), .4), rot=-2, size=40)
