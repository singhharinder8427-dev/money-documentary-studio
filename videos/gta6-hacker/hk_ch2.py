"""EXHIBIT 2: Ninety Clips (n031-n069) - shots per shot_plan.md. Every element lands on its word (K(line, word))."""
from hk_core import *                                            # noqa: F401,F403
from engine import stages as ST
from engine.paper import card, T, bars, round_stamp, calendar_page, INK, GREY, P, CORAL
from hk_places import HOTEL, stick, forum, COURT
from hk_places2 import STREET, street_life, police, HOSPITAL, CROWN, CROWN_J, STREET_BLUE
from hk_places3 import UBER, uber_screens, uber_mark, UBER_DESKS, STUDIO, studio_screens, STUDIO_DESKS
from hk_props import game_photo, cost_sheet, FG
from hk_props2 import bill_card, clip_thumb, tally_sheet, trailer_cart
from engine.cast import CAST
import office25d as OF
DEV, DEV2, POL, JUDGE, TRADER = CAST['developer'], CAST['developer2'], CAST['ukpolice'], CAST['ukjudge'], CAST['trader']

def B(lid, *ws): return tuple(K(lid, w) for w in ws)
def emo(name, **over):
    e = dict(EMO[name]); e.pop('arms', None); e.pop('mouth', None); e.update(over); return e
def det(c, t, x, feet, s, lids, emotion='suspicious', arms=('point', 'hold'), rim=RIM_WARM):
    contact(c, x, feet, 90 * s); kit.draw_char(c, x, feet, s, DET, hat=True, light=-1, rim=rim, arms=arms, mouth=talking(t, lids) or 'smirk', **emo(emotion))

chapter('n031', 2, 'Ninety Clips')

# n031 Uber's office at night, San Francisco (chapter card on top)
T31 = K('n031', dt=-.15)
@shot('E2 uber office', T31, trans='dissolve', beats=(T31,) + B('n031', 'laptop', 'September', 'San'))
def e2_uber(c, t):
    cam = cam_lerp(t, [(T31, dict(x=0, y=-140, zoom=1.2)), (L1('n031') + .2, dict(x=40, y=-20, zoom=1.05))])
    UBER.frame(c, t, cam, lives={'desks': lambda k, tt: uber_screens(k, tt, 0)})
    dtag(c, t, K('n031', 'September'), 'SEPT 15, 2022')
    if t >= K('n031', 'San'): WG.tag(c, 'SAN FRANCISCO', 420, 930, ku(t, K('n031', 'San'), .4), rot=-3, size=42)

# n032-n034 the stranger in the chat
def _uber_dev(k, t, x, spec, react_t, look=-.3):
    on = t >= react_t; contact(k, x, 900, 60)
    kit.draw_char(k, x, 900, .7, spec, face=look, eyes='wide' if on else 'dot', mouth='o' if on else 'flat',
                  arms=('gesture', 'gesture') if on else ('hold', 'hold'), brow=.3 if on else 0)
T32 = K('n032', dt=-.1)
@shot('E2 stranger inside', T32, trans='cut', beats=(T32,) + B('n032', 'work', 'Someone', 'inside'))
def e2_inside(c, t):
    cam = cam_lerp(t, [(T32, dict(x=-60, y=60, zoom=1.35)), (L1('n032') + .2, dict(x=-60, y=90, zoom=1.6))])
    UBER.frame(c, t, cam, lives={'desks': lambda k, tt: uber_screens(k, tt, 0)}, actors=lambda k: _uber_dev(k, t, 900, DEV2, K('n032', 'inside', -.2)))
    if t >= K('n032', 'Someone', -.1):                                       # the stranger's bubble on his screen
        sx, sy = to_screen(900 + 105, 600, cam, .85); k_ = pop_k2(t, K('n032', 'Someone', -.1))
        c.save(); c.translate(sx + 200, sy - 260); c.scale(k_, k_); rrect(c, -150, -46, 150, 46, 22, fp('#FFFFFF')); c.drawCircle(-110, 0, 24, fp('#0B1230'))
        text(c, '?', -110, 12, 32, WHITE, F_TITLE, 'center'); rrect(c, -70, -14, 120, -2, 5, fp('#9AA6B8')); rrect(c, -70, 8, 60, 20, 5, fp('#9AA6B8')); c.restore()
        WG.tag(c, 'A STRANGER', sx + 380, sy - 360, ku(t, K('n032', 'Someone'), .4), rot=5, size=46)
T33 = K('n033', dt=-.1); SCR33 = (260, 120, 1660, 900)
@shot('E2 data copied', T33, trans='cut-in', beats=(T33,) + B('n033', 'copied', 'Accounts', 'deleted'))
def e2_data(c, t):
    c.save(); zoom_c(c, 1 + .05 * ku(t, T33, 3)); monitor(c, SCR33, t, '#FFFFFF'); x0, y0, x1, y1 = SCR33
    g(c, x0, y0, x1, y1, '#F4F6FA', '#E2E6EE'); c.drawRect(skia.Rect(x0, y0, x0 + 90, y1), fp('#2A2D3A'))
    box = (1250, 380)                                                           # the dark box the files fly into
    g(c, box[0] - 150, box[1] - 110, box[0] + 150, box[1] + 110, '#1A1C22', '#0B0C10', r=16)
    for i in range(8):
        ti = K('n033', 'copied', -.4) + i * .1; u = clamp((t - ti) / .5)
        if u <= 0: continue
        sx, sy = x0 + 200 + (i % 4) * 110, y0 + 120 + (i // 4) * 110; px = sx + (box[0] - sx) * ease(u); py = sy + (box[1] - sy) * ease(u) - 120 * math.sin(math.pi * u)
        if u < 1: c.save(); c.translate(px, py); c.scale(1 - .5 * u, 1 - .5 * u); g(c, -40, -30, 40, 30, '#FFC94A', '#E8A92A', r=6); c.restore()
    for r_ in range(5):                                                         # account rows vanish one by one
        ti = K('n033', 'Accounts') + r_ * .14; a = 1 - clamp((t - ti) / .25)
        if a <= 0: continue
        yy = y0 + 470 + r_ * 52; c.drawCircle(x0 + 160, yy, 18, fp('#9AA6B8', int(255 * a))); rrect(c, x0 + 200, yy - 10, x0 + 560, yy + 10, 5, fp('#5A6070', int(255 * a)))
    text(c, 'ACCOUNTS', x0 + 140, y0 + 430, 30, '#5A6070', F_LABEL)
    c.restore()
    if t >= K('n033', 'copied'): WG.tag(c, 'DATA COPIED', 1250, 700, ku(t, K('n033', 'copied'), .4), rot=4, size=40)
    if t >= K('n033', 'deleted'): WG.tag(c, 'ACCOUNTS DELETED', 700, 830, ku(t, K('n033', 'deleted'), .4), rot=-3, size=40)
T34 = K('n034', dt=-.1)
@shot('E2 announces', T34, trans='cut', beats=(T34,) + B('n034', 'announces', 'right', 'chat'))
def e2_announce(c, t):
    cam = cam_lerp(t, [(T34, dict(x=0, y=40, zoom=1.15)), (L1('n034') + .2, dict(x=0, y=0, zoom=1.0))])
    ta = K('n034', 'announces', -.1)
    def act(k):
        for i, (x, sp_) in enumerate(((380, DEV), (900, DEV2), (1420, DEV))): _uber_dev(k, t, x, sp_, ta + i * .25, look=-.3 + .2 * (i == 2))
    def scr(k, tt):
        uber_screens(k, tt, 0)
        for i, (x, y) in enumerate(UBER_DESKS):
            if tt >= ta + i * .12:
                for j in (-1, 1): rrect(k, x + j * 105 - 70, y - 110, x + j * 105 + 70, y - 70, 10, fp('#FF5A5A', 230)); k.drawCircle(x + j * 105 - 50, y - 90, 10, fp('#FFFFFF'))
    UBER.frame(c, t, cam, lives={'desks': scr}, actors=act)
    if t >= K('n034', 'chat', -.2): WG.tag(c, 'IN UBER\'S OWN CHAT', 960, 150, ku(t, K('n034', 'chat', -.2), .4), rot=-2, size=42)

# n035 the breaker: every screen goes dark
T35 = K('n035', dt=-.1)
def _breaker(c, x, y, down):
    shadow(c, x - 120, y - 170, x + 120, y + 170, 120, 16); g(c, x - 120, y - 170, x + 120, y + 170, '#C9CED8', '#9AA2B2', r=12)
    g(c, x - 70, y - 110, x + 70, y + 110, '#2A2F3E', '#1A1E2A', r=8); text(c, 'MAIN', x, y - 130, 26, INK, F_LABEL, 'center')
    hy = y - 60 + 120 * down; g(c, x - 40, hy - 26, x + 40, hy + 26, '#D93A3A' if down < .5 else '#3A3E48', '#A82828' if down < .5 else '#22252E', r=6)
    text(c, 'ON', x + 95, y - 50, 22, INK, F_LABEL, 'center'); text(c, 'OFF', x + 95, y + 80, 22, INK, F_LABEL, 'center')
@shot('E2 shut down', T35, trans='whip', beats=(T35,) + B('n035', 'shut', 'out'))
def e2_shut(c, t):
    off = ku(t, K('n035', 'shut', .1), .7)
    UBER.frame(c, t, dict(x=-200, y=0, zoom=1.1), lives={'desks': lambda k, tt: uber_screens(k, tt, off)})
    c.drawRect(skia.Rect(0, 0, W, H), fp('#000000', int(90 * off)))
    k_ = ku(t, T35, .3); c.save(); c.translate(0, 300 * (1 - k_)); _breaker(c, 1180, 460, ku(t, K('n035', 'shut', -.1), .25)); c.restore()
    if t >= K('n035', 'shut'): WG.tag(c, 'CHAT SHUT DOWN', 1180, 720, ku(t, K('n035', 'shut'), .4), rot=-4, size=38)

# n036 Uber's bill
T36 = K('n036', dt=-.1)
@shot('E2 uber bill', T36, trans='cut', beats=(T36,) + B('n036', 'bill', '$2.8', 'prosecutors'))
def e2_bill(c, t):
    desk_top(c, t); c.save(); zoom_c(c, 1 + .07 * ku(t, T36, 3.5)); sl = ku(t, K('n036', 'bill', -.3), .35)
    bill_card(c, 960 - 900 * (1 - sl), 520, 'uber', 760, -2, 1.0)
    c.restore()
    if t >= K('n036', 'prosecutors', -.1): WG.tag(c, 'PROSECUTORS SAY', 1420, 900, ku(t, K('n036', 'prosecutors', -.1), .4), rot=-4, size=40)

# n037 the Rockstar door (match cut from the dark box)
T37 = K('n037', dt=-.1)
@shot('E2 rockstar door', T37, trans='flash', beats=(T37,) + B('n037', 'Three', 'Rockstar'))
def e2_door(c, t):
    cam = cam_lerp(t, [(T37, dict(x=600, y=-160, zoom=2.0)), (L1('n037') + .3, dict(x=480, y=-100, zoom=1.6))])
    STUDIO.frame(c, t, cam, lives={'desks': lambda k, tt: studio_screens(k, tt, 'work')})
    if t >= K('n037', 'Three'): WG.tag(c, '3 DAYS LATER', 360, 160, ku(t, K('n037', 'Three'), .4), rot=-4, size=40)
    if t >= K('n037', 'Rockstar'): WG.tag(c, 'ROCKSTAR GAMES', 1000, 930, ku(t, K('n037', 'Rockstar'), .4), rot=3, size=42)

# n038 inside: the private Slack on every screen
T38 = K('n038', dt=-.1)
@shot('E2 studio slack', T38, trans='through', beats=(T38,) + B('n038', 'private', 'developers'))
def e2_slack(c, t):
    cam = cam_lerp(t, [(T38, dict(x=-300, y=40, zoom=1.35)), (L1('n038') + .3, dict(x=200, y=40, zoom=1.35))])
    STUDIO.frame(c, t, cam, lives={'desks': lambda k, tt: studio_screens(k, tt, 'msg', 1.2 * ku(t, K('n038', 'private'), 1.0))})
    if t >= K('n038', 'developers'): WG.tag(c, 'THE DEVELOPERS\' PRIVATE CHAT', 960, 150, ku(t, K('n038', 'developers'), .4), rot=-2, size=40)

# n039 back to the hotel: stick, TV, phone (hero object)
T39 = K('n039', dt=-.1)
@shot('E2 stick tv phone', T39, trans='cut', beats=(T39,) + B('n039', 'streaming', 'hotel', 'phone'))
def e2_stick(c, t):
    sx, sy = 404, 560; t_tv, t_ph = K('n039', 'hotel', -.1), K('n039', 'phone', -.2)
    cam = cam_lerp(t, [(T39, dict(x=-(960 - sx - 70) / 1.35 + 140, y=(sy - 540) / 1.35, zoom=1.95)), (t_tv, dict(x=-(960 - sx - 70) / 1.35 + 140, y=(sy - 540) / 1.35, zoom=1.85)),
                       (t_tv + .6, dict(x=-200, y=0, zoom=1.1)), (t_ph + .3, dict(x=-170, y=60, zoom=1.35))])   # TV stays in frame
    flick = .75 + .25 * math.sin(t * 17) * math.sin(t * 5.3)
    HOTEL.frame(c, t, cam, lives={'tv': lambda k, tt: stick(k, tt), 'bed': lambda k, tt: (glow(k, 940, 698, 70, '#BFE4FF', int(220 * ku(t, t_ph, .3))), glow(k, 620, 520, 500, '#BFE4FF', int(60 * flick)))})
    for w, s, x, y in (('streaming', 'STREAMING STICK', 640, 260), ('hotel', 'HOTEL TV', 300, 330), ('phone', 'PHONE', 1200, 860)):
        if t >= K('n039', w, -.1): WG.tag(c, s, x, y, ku(t, K('n039', w, -.1), .3), rot=-4, size=38)

# n040 the message pops up (through the TV into the studio monitor)
T40 = K('n040', dt=-.1)
@shot('E2 message', T40, trans='through', beats=(T40,) + B('n040', 'leaves', 'message'))
def e2_msg(c, t):
    cam = dict(x=-140, y=60, zoom=1.55); x, y = STUDIO_DESKS[1]; tm = K('n040', 'message', -.2)
    def act(k):
        on = t >= tm + .2; contact(k, x, 900, 60)
        kit.draw_char(k, x, 900, .7, DEV2, face=-.4 if on else -.2, eyes='wide' if on else 'dot', mouth='o' if on else 'flat', arms=('hold', 'hold'), brow=.2 if on else 0)
    STUDIO.frame(c, t, cam, lives={'desks': lambda k, tt: studio_screens(k, tt, 'msg', 1.2 * ku(t, tm, .5))}, actors=act)
    if t >= tm: WG.tag(c, 'A MESSAGE FROM THE HACKER', 960, 150, ku(t, tm, .4), rot=-2, size=40)

# n041-n042 the 24-hour clock; the phone stays dark
T41 = K('n041', dt=-.1)
def _clock(c, x, y, r, hrs):
    shadow(c, x - r, y - r, x + r, y + r, 120, 18, r=r); c.drawCircle(x, y, r, fp('#F4F1EA')); c.drawCircle(x, y, r, kit.ink(14, '#1A1C22'))
    for i in range(24):
        a = i / 24 * 2 * math.pi; c.drawLine(x + math.sin(a) * r * .82, y - math.cos(a) * r * .82, x + math.sin(a) * r * .92, y - math.cos(a) * r * .92, kit.ink(6 if i % 6 == 0 else 3, '#1A1C22'))
    a = hrs / 24 * 2 * math.pi; c.drawPath(path([(x, y), (x + math.sin(a) * r * .75, y - math.cos(a) * r * .75)]), kit.ink(10, RED))
    sweep = skia.Path(); sweep.moveTo(x, y); sweep.arcTo(skia.Rect(x - r * .7, y - r * .7, x + r * .7, y + r * .7), -90, hrs / 24 * 360, False); sweep.close(); c.drawPath(sweep, fp(RED, 60))
    c.drawCircle(x, y, 12, fp('#1A1C22')); text(c, '24 HOURS', x, y + r * .45, r * .14, '#1A1C22', F_LABEL, 'center')
@shot('E2 24 hours', T41, trans='cut', beats=(T41,) + B('n041', 'Contact', '24', 'leaks', 'source'))
def e2_clock(c, t):
    STUDIO.frame(c, t, dict(x=-500, y=-180, zoom=1.5), lives={'desks': lambda k, tt: studio_screens(k, tt, 'msg', 1.2)})
    c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', 110))
    hrs = 24 * clamp((t - K('n041', '24')) / 30) if t > K('n041', '24') else 0; k_ = pop_k2(t, K('n041', 'Contact', -.2))
    c.save(); c.translate(1380, 560); c.scale(k_, k_); _clock(c, 0, 0, 300, hrs + 1.5 * ku(t, K('n041', '24'), 2.0)); c.restore()
    typed(c, 'CONTACT ME IN 24 HOURS', t, K('n041', 'Contact', -.1), 1.2, y=160, size=58, gold_words=('24',))
    if t >= K('n041', 'source', -.1): WG.tag(c, 'OR THE SOURCE CODE LEAKS', 560, 820, ku(t, K('n041', 'source', -.1), .4), rot=-4, size=42)
T42 = K('n042', dt=-.1)
@shot('E2 no call', T42, trans='cut', beats=(T42,) + B('n042', 'call'))
def e2_nocall(c, t):
    desk_top(c, t, .5); c.save(); zoom_c(c, 1 + .1 * ku(t, T42, 2.5))
    shadow(c, 640, 360, 1280, 760, 130, 20, r=40); g(c, 640, 360, 1280, 760, '#2A2D3A', '#16181E', r=40)   # a desk phone, top-down
    g(c, 700, 400, 1220, 500, '#1A1C22', '#0B0C10', r=30); g(c, 760, 560, 1180, 720, '#101218', '#08090C', r=14)
    for i in range(12): rrect(c, 790 + (i % 3) * 140, 580 + (i // 3) * 34, 880 + (i % 3) * 140, 604 + (i // 3) * 34, 6, fp('#3A3E48'))
    text(c, 'NO CALLS', 960, 470, 40, '#5A6070', F_LABEL, 'center')
    c.restore(); _clock(c, 1640, 250, 150, 6 + 6 * ku(t, T42, 2))

# n043 nine years: the calendar flips 2013 -> 2022, a dusty GTA V box
T43 = K('n043', dt=-.1)
@shot('E2 nine years', T43, trans='whip', beats=(T43,) + B('n043', 'nine', 'Since', '2013'))
def e2_wait(c, t):
    g(c, 0, 0, W, H, '#2E3770', '#222A5A'); glow(c, 960, 300, 900, '#FFD58A', 40)
    g(c, 160, 760, 1000, 790, '#6A4A30', '#4E3622')                              # the shelf
    shadow(c, 440, 400, 720, 760, 100, 12); g(c, 440, 400, 720, 760, '#2A2D3A', '#16181E', r=8); g(c, 460, 420, 700, 640, '#3A6E9C', '#1E3550')
    text(c, 'V', 580, 600, 190, GOLD, F_TITLE, 'center'); text(c, 'GRAND THEFT AUTO', 580, 700, 26, WHITE, F_LABEL, 'center')
    dust = ku(t, K('n043', 'Since'), 1.2)
    for i in range(80): rnd = random.Random(i); c.drawCircle(rnd.uniform(440, 720), rnd.uniform(440, 760), rnd.uniform(1.5, 3.5), fp('#C9C2B4', int(160 * dust)))
    if t >= K('n043', 'Since'): WG.tag(c, 'GTA V, 2013', 580, 860, ku(t, K('n043', 'Since'), .4), rot=-3, size=38)
    yr = 2013 + int(9 * clamp((t - K('n043', 'nine', -.3)) / (L1('n043') - K('n043', 'nine', -.3) - .2)))
    cal_fit(c, 1360, 500, 3, 'SEPTEMBER', str(yr), 'WAITING')
    if t >= K('n043', 'nine'): WG.tag(c, '9 YEARS', 1360, 860, ku(t, K('n043', 'nine'), .4), rot=4, size=46)

def cal_fit(c, x, y, rot, mon, day, dow):
    """calendar_page with every word fitted inside the card (SEPTEMBER and a 4-digit year were wider than the page)."""
    f = lambda txt, size, font, maxw: min(size, size * maxw / max(1, skia.Font(font, size).measureText(txt)))
    card(c, x, y, 360, 420, rot); c.drawRect(skia.Rect(0, 0, 360, 110), P(CORAL)); T(c, mon, 180, 76, f(mon, 52, F_TITLE, 300), '#FFFFFF', F_TITLE, 'center')
    for hx_ in (90, 270): c.drawCircle(hx_, -4, 14, P(GREY))
    T(c, day, 180, 305, f(day, 160, F_TITLE, 290), INK, F_TITLE, 'center'); T(c, dow, 180, 390, 40, GREY, F_LABEL, 'center'); c.restore()

# n044-n045 the forum post, ninety videos
T44 = K('n044', dt=-.1); FSCR = (190, 130, 1730, 950)
def _forum(c, t, t_tiles, z=1.0):
    c.save(); zoom_c(c, z); monitor(c, FSCR, t); forum(c, FSCR, t, t0=t_tiles, title='GTA 6 footage  -  90 videos'); c.restore()
@shot('E2 forum post', T44, trans='cut', beats=(T44,) + B('n044', 'September', 'fan', 'new'))
def e2_forum(c, t):
    _forum(c, t, K('n045', 'Ninety', -.3), 1.12 - .06 * ku(t, T44, 2.5))
    dtag(c, t, K('n044', 'September'), 'SEPT 18, 2022')
    if t >= K('n044', 'new', -.1): WG.tag(c, 'NEW POST', 1500, 230, ku(t, K('n044', 'new', -.1), .3), rot=5, size=44)
T45 = K('n045', dt=-.1)
@shot('E2 ninety videos', T45, trans='cut', beats=(T45,) + B('n045', 'Ninety', 'Unfinished', 'Never'))
def e2_ninety(c, t):
    _forum(c, t, K('n045', 'Ninety', -.3), 1.0 - .08 * ku(t, T45, 3))
    if t >= K('n045', 'Unfinished'): WG.tag(c, 'UNFINISHED', 480, 900, ku(t, K('n045', 'Unfinished'), .3), rot=-4, size=44)
    if t >= K('n045', 'Never'): WG.tag(c, 'NEVER MEANT TO BE SEEN', 1000, 905, ku(t, K('n045', 'Never'), .3), rot=3, size=40)

# n046 three tiles: diner, the woman lead, the Miami-like city
T46 = K('n046', dt=-.1)
@shot('E2 three clips', T46, trans='cut-in', beats=(T46,) + B('n046', 'diner', 'woman', 'Miami'))
def e2_clips(c, t):
    g(c, 0, 0, W, H, '#121826', '#0B1230')
    for i, (w, kind, x, r) in enumerate((('diner', 'diner', 420, -3), ('woman', 'lead', 960, 2), ('Miami', 'city', 1500, -2))):
        ti = T46 if i == 0 else K('n046', w, -.25)                          # the first clip is there from the first frame
        if t < ti: continue
        k_ = pop_k2(t, ti); c.save(); c.translate(x, 470); c.scale(k_, k_); clip_thumb(c, 0, 0, 500, kind, r, t); c.restore()
        lab = {'diner': 'A DINER ROBBERY', 'lead': 'A WOMAN IN THE LEAD', 'city': 'A MIAMI-LIKE CITY'}[kind]
        WG.tag(c, lab, x, 700, ku(t, ti + .2, .3), rot=(-3, 3, -2)[i], size=32)

# n047 signed: teapotuberhacker
T47 = K('n047', dt=-.1)
@shot('E2 signed', T47, trans='cut', beats=(T47,) + B('n047', 'Signed', 'teapotuberhacker'))
def e2_signed(c, t):
    c.save(); z = 1.0 + 1.4 * ku(t, T47, .5); zoom_c(c, z, 300, 200); monitor(c, FSCR, t); forum(c, FSCR, t, t0=-10, title='GTA 6 footage  -  90 videos'); c.restore()
    if t >= K('n047', 'teapotuberhacker', -.2):
        k_ = pop_k2(t, K('n047', 'teapotuberhacker', -.2)); c.save(); c.translate(960, 560); c.scale(k_, k_)
        rrect(c, -560, -110, 560, 110, 24, fp('#1B2130')); rrect(c, -560, -110, 560, 110, 24, kit.ink(4, GOLD))
        c.drawCircle(-450, 0, 70, fp('#3A4A6A'))                                 # the teapot avatar
        g(c, -495, -25, -405, 45, '#F4F1EA', '#C9C2B4', r=30); c.drawRect(skia.Rect(-470, -45, -430, -25), fp('#F4F1EA'))
        c.drawPath(path([(-405, 0), (-370, -30), (-362, -22), (-400, 18)]), fp('#F4F1EA')); c.drawCircle(-505, 10, 20, kit.ink(7, '#F4F1EA'))
        text(c, 'teapotuberhacker', 80, 24, 72, WHITE, F_LABEL, 'center'); c.restore()
        WG.tag(c, 'THE POSTER', 960, 760, ku(t, K('n047', 'teapotuberhacker'), .4), rot=-3, size=38)

# n048 the internet loses it: phones everywhere
T48 = K('n048', dt=-.1)
def _phone_hand(c, x, y, s, t, seed):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(math.sin(t * 2 + seed) * 4)
    c.drawPath(path([(-70, 160), (70, 160), (90, 420), (-90, 420)]), fp('#3A4170', 255))       # hand + arm silhouette
    rrect(c, -80, -150, 80, 170, 22, fp('#1A1C22')); clip_thumb(c, 0, 0, 140, ('city', 'diner', 'lead')[seed % 3], 0, t); c.restore()
@shot('E2 spreads', T48, trans='whip', beats=(T48,) + B('n048', 'internet', 'Clips', 'everywhere', 'hours'))
def e2_spread(c, t):
    g(c, 0, 0, W, H, '#1C2036', '#0B1230'); n = int(2 + 16 * clamp((t - K('n048', 'Clips', -.2)) / 1.4)); rnd = random.Random(3)
    pts = [(rnd.uniform(140, 1780), rnd.uniform(260, 820), rnd.uniform(1.0, 1.6)) for _ in range(18)]
    for i, (x, y, s) in enumerate(sorted(pts[:n], key=lambda p: p[2])): _phone_hand(c, x, y, s, t, i)
    if t >= K('n048', 'hours', -.2):                                           # takedown notices fly in and miss
        for i in range(3):
            u = clamp((t - K('n048', 'hours', -.2) - i * .15) / .6); x = -200 + 2300 * u; y = 300 + i * 220
            c.save(); c.translate(x, y); c.rotate(20 * u); card(c, 0, 0, 220, 150, 0); T(c, 'TAKEDOWN', 110, 80, 30, RED, F_TITLE, 'center'); c.restore(); c.restore()
    if t >= K('n048', 'everywhere'): WG.tag(c, 'EVERYWHERE IN HOURS', 960, 150, ku(t, K('n048', 'everywhere'), .4), rot=-2, size=44)

# n049 a developer watches his work picked apart
T49 = K('n049', dt=-.1)
@shot('E2 picked apart', T49, trans='cut', beats=(T49,) + B('n049', 'watch', 'unfinished', 'picked'))
def e2_dev(c, t):
    cam = cam_lerp(t, [(T49, dict(x=-640, y=60, zoom=1.5)), (L1('n049') + .2, dict(x=-640, y=80, zoom=1.75))])
    x, y = STUDIO_DESKS[0]; rub = t >= K('n049', 'picked', -.1)
    def scr(k, tt):
        studio_screens(k, tt, 'work')
        for j in (-1, 1):                                                       # comments scroll on his screens
            mx = x + j * 105; k.save(); k.clipRect(skia.Rect(mx - 86, y - 126, mx + 86, y - 28)); g(k, mx - 86, y - 126, mx + 86, y - 28, '#F4F6FA', '#E2E6EE')
            off = (tt * 40) % 30
            for r_ in range(8): yy = y - 120 + r_ * 15 - off; k.drawCircle(mx - 74, yy + 4, 5, fp('#9AA6B8')); k.drawRect(skia.Rect(mx - 64, yy, mx - 64 + 40 + (r_ * 37) % 90, yy + 7), fp('#5A6070'))
            k.restore()
    def act(k):
        contact(k, x + 250, 900, 60)
        kit.draw_char(k, x + 250, 900, .7, DEV, face=-.7, pupil=-.6, eyes='half' if rub else 'dot', mouth='frown', arms=('facepalm', 'hold') if rub else ('hold', 'hold'), brow=-.2)
    STUDIO.frame(c, t, cam, lives={'desks': scr}, actors=act)
    if t >= K('n049', 'unfinished'): WG.tag(c, 'YEARS OF WORK', 1280, 930, ku(t, K('n049', 'unfinished'), .4), rot=-3, size=40)

# n050 Monday: Take-Two stock drops
T50 = K('n050', dt=-.1)
@shot('E2 stock drop', T50, trans='whip', beats=(T50,) + B('n050', 'Monday', 'stock', 'drops', '6%'))
def e2_stock(c, t):
    g(c, 0, 0, W, H, '#0B1230', '#151B3A'); x0, y0, x1, y1 = 120, 110, 1400, 700
    g(c, x0 - 20, y0 - 20, x1 + 20, y1 + 20, '#1A1C22', '#0B0C10', r=12); g(c, x0, y0, x1, y1, '#07091A', '#0B1230')
    for gx in range(x0, x1, 100): c.drawLine(gx, y0, gx, y1, kit.ink(1, '#1E2A52'))
    text(c, 'TTWO', x0 + 40, y0 + 70, 56, WHITE, F_TITLE); text(c, 'TAKE-TWO INTERACTIVE', x0 + 260, y0 + 66, 32, '#9FB8F0', F_LABEL)
    pts = [(x0 + 50 + i * 48, y0 + 300 + 20 * math.sin(i * .9)) for i in range(16)]
    dr = ku(t, K('n050', 'drops', -.1), .6)
    pts += [(x0 + 50 + (16 + i) * 48, y0 + 300 + 20 * math.sin((16 + i) * .9) + 220 * dr * min(1, i / 3)) for i in range(9)]
    upto = int(clamp((t - T50) / 1.2) * len(pts)) or 1; p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:upto]: p.lineTo(*q)
    c.drawPath(p, kit.ink(8, '#9FB8F0' if dr < .1 else ORANGE))
    if t >= K('n050', '6%', -.1):
        lx, ly = pts[-1]; c.drawCircle(lx, ly, 14, fp(ORANGE)); WG.tag(c, '-6% BEFORE THE BELL', lx - 260, ly + 80, ku(t, K('n050', '6%', -.1), .4), rot=-4, size=40, color=ORANGE)
    dtag(c, t, K('n050', 'Monday'), 'MONDAY, SEPT 19')
    g(c, 0, 900, W, H, '#232A4E', '#161B38'); c.drawLine(0, 900, W, 900, kit.ink(3, '#2E3770'))   # a floor: he no longer floats
    contact(c, 1640, 960, 90); kit.draw_char(c, 1640, 960, .74, TRADER, face=-.3, eyes='wide' if dr > .3 else 'dot', mouth='o' if dr > .3 else 'flat',
                                               arms=('facepalm', 'facepalm') if dr > .3 else ('hold', 'down'), brow=.3 * dr)

# n051 Rockstar's statement
T51 = K('n051', dt=-.1)
@shot('E2 statement', T51, trans='cut', beats=(T51,) + B('n051', 'Rockstar', 'extremely', 'work'))
def e2_statement(c, t):
    c.save(); zoom_c(c, .84 + .03 * ku(t, T51, 3), 960, 300); ST.bg(c, 'cork', t)   # zoomed out: the board's bottom cards sat under the captions
    k_ = pop_k2(t, T51 + .05); c.save(); c.translate(960, 560); c.scale(k_, k_); card(c, 0, 0, 900, 600, -2)
    FG.rockstar_logo(c, 120, 110, .8); T(c, 'A MESSAGE FROM ROCKSTAR GAMES', 220, 120, 34, INK, F_TITLE)
    T(c, '"We are extremely', 90, 260, 52, INK, TYPE_FONT); T(c, 'disappointed..."', 90, 330, 52, INK, TYPE_FONT)
    if t >= K('n051', 'extremely', -.1):
        u = ku(t, K('n051', 'extremely', -.1), .5); c.drawRect(skia.Rect(90, 340, 90 + 560 * u, 352), fp(RED))
    bars(c, 90, 400, 780, 2, 10, seed=2)
    if t >= K('n051', 'work', -.1): T(c, 'WORK GOES ON.', 90, 530, 50, INK, F_TITLE)
    c.restore(); c.restore(); OF.pin(c, 960, 280); c.restore()

# n052 the arrest on the street, Sept 22
T52 = K('n052', dt=-.1)
@shot('E2 arrest 17', T52, trans='whip', beats=(T52,) + B('n052', 'Four', 'police', 'arrest', 'Oxfordshire'))
def e2_arrest(c, t):
    cam = cam_lerp(t, [(T52, dict(x=-200, y=-200, zoom=1.0)), (L1('n052') + .2, dict(x=-260, y=170, zoom=1.3))])
    on = ku(t, K('n052', 'police', -.2), .3); wk = clamp((t - K('n052', 'arrest', -.2)) / 2.0)
    def act(k):
        if t < K('n052', 'arrest', -.3): return
        x = 640 + 260 * wk
        for dx, sp_, kw in ((0, KUR, dict(hat=True, face=-.2, eyes='dot', mouth='flat', arms=('down', 'down'))), (90, POL, dict(hat=True, face=-.5, eyes='dot', mouth='flat', arms=('hold', 'down')))):
            contact(k, x + dx, 842, 28); kit.draw_char(k, x + dx, 842, .25, sp_, rim='#7FA2FF', legs=walk_legs(t) if 0 < wk < 1 else None, **kw)
    STREET.frame(c, t, cam, lives={'houses': street_life, 'fore': lambda k, tt: police(k, tt, on)}, actors=act)
    dtag(c, t, K('n052', 'Four', -.1), 'SEPT 22, 2022')
    name_tag(c, t, K('n052', 'arrest', .1), 'ARION KURTAJ', 'OXFORDSHIRE, AGE 17', K('n052', 'arrest', .1) + 2.4)
    if t >= K('n052', 'arrest'): WG.tag(c, 'ARRESTED AGAIN, AGE 17', 960, 150, ku(t, K('n052', 'arrest'), .4), rot=-2, size=42)

# n053 the charge sheet
T53 = K('n053', dt=-.1)
@shot('E2 charges', T53, trans='cut', beats=(T53,) + B('n053', 'charged', 'bail', 'computer'))
def e2_charges(c, t):
    desk_top(c, t, .7); c.save(); zoom_c(c, 1 + .06 * ku(t, T53, 3)); sl = ku(t, T53, .35)
    c.save(); c.translate(0, 700 * (1 - sl)); card(c, 960, 510, 860, 700, -2)
    T(c, 'CHARGE SHEET', 430, 110, 56, INK, F_TITLE, 'center'); T(c, 'THAMES VALLEY POLICE', 430, 160, 28, GREY, F_LABEL, 'center')
    c.drawLine(60, 200, 800, 200, kit.ink(3, INK))
    for i, (w, s) in enumerate((('bail', 'BREACH OF BAIL  x2'), ('computer', 'COMPUTER MISUSE  x2'))):
        if t >= K('n053', w, -.1):
            T(c, s, 90, 320 + i * 130, 54, INK, TYPE_FONT); c.drawRect(skia.Rect(80, 334 + i * 130, 80 + 680 * ku(t, K('n053', w, -.1), .4), 344 + i * 130), fp(GOLD, 200))
    bars(c, 90, 600, 760, 3, 10, seed=4); c.restore(); c.restore(); c.restore()

# n054 the cell door shuts
T54 = K('n054', dt=-.1)
def cell_door(c, x, y, w, shut=1.0):
    """A steel cell door (flat look): grey-green steel, rivets, a sliding hatch, a heavy lock; shut 0..1 swings it closed."""
    h = w * 2.05; g(c, x - w / 2 - 60, y - h - 40, x + w / 2 + 60, y + 30, '#8A8E96', '#5E626A')              # the frame / wall
    g(c, x - w / 2, y - h, x + w / 2, y, '#20232A', '#121418')                                                 # the dark cell beyond
    ww = w * (.15 + .85 * ease(shut)); g(c, x - w / 2, y - h, x - w / 2 + ww, y, '#6E7A78', '#4E5856', r=4)
    if shut > .9:
        for i in range(4):
            for j in range(2): c.drawCircle(x - w / 2 + 30 + j * (w - 60), y - h + 40 + i * (h - 80) / 3, 8, fp('#3E4644'))
        g(c, x - w * .25, y - h * .72, x + w * .25, y - h * .62, '#3E4644', '#2E3432', r=4); g(c, x + w * .3, y - h * .48, x + w * .44, y - h * .36, '#C9A462', '#8C6A36', r=6)
@shot('E2 locked up', T54, trans='cut', beats=(T54,) + B('n054', 'stays', 'locked'))
def e2_cell(c, t):
    g(c, 0, 0, W, H, '#6E747C', '#4A4E56'); g(c, 0, 900, W, H, '#5A5E66', '#3A3E46')
    c.save(); zoom_c(c, 1 + .1 * ku(t, K('n054', 'locked'), .4), 960, 500); cell_door(c, 960, 960, 440, ku(t, K('n054', 'locked', -.3), .3)); c.restore()
    dtag(c, t, T54, 'SEPT 2022')
    if t >= K('n054', 'locked'): WG.tag(c, 'NO BAIL THIS TIME', 1400, 300, ku(t, K('n054', 'locked'), .4), rot=4, size=40)

# n055 the detective at the board: EXHIBIT 2, the empty envelope
T55 = K('n055', dt=-.1)
def envelope(c, x, y, w, rot=0, empty=True, label='RANSOM'):
    h = w * .6; c.save(); c.translate(x, y); c.rotate(rot); shadow(c, -w / 2, -h / 2, w / 2, h / 2, 110, 12)
    g(c, -w / 2, -h / 2, w / 2, h / 2, '#E8D9B5', '#CDB98C', r=6); c.drawPath(path([(-w / 2, -h / 2), (0, h * .08), (w / 2, -h / 2)]), kit.ink(4, '#A8956A'))
    text(c, label, 0, h * .32, w * .09, '#6A5A3A', TYPE_FONT, 'center')
    if empty: text(c, 'EMPTY', 0, h * .1 + w * .02, w * .07, RED, F_LABEL, 'center')
    c.restore()
BOARD_PINS = {}
def board_items(k, t, upto):
    """The case's own evidence board (office25d cork, frame coords). upto = how many exhibits are pinned."""
    from hk_props import game_photo as gp
    if upto >= 1: k.save(); card(k, 240, 330, 170, 200, -4, col='#FFFFFF'); g(k, 12, 12, 158, 150, '#2E3770', '#1E2350'); g(k, 40, 90, 130, 140, '#F6F6F9', '#D2D6E2'); text(k, 'EXHIBIT 1', 85, 185, 18, INK, TYPE_FONT, 'center'); k.restore(); k.restore(); OF.pin(k, 240, 240)
    if upto >= 2: k.save(); card(k, 460, 300, 200, 150, 3, col='#FFFFFF'); g(k, 10, 10, 190, 110, '#1B2130', '#121826')
    if upto >= 2:
        for i in range(30): k.drawRect(skia.Rect(16 + (i % 10) * 17, 20 + (i // 10) * 28, 29 + (i % 10) * 17, 40 + (i // 10) * 28), fp('#3A4A6A'))
        text(k, 'EXHIBIT 2', 100, 135, 18, INK, TYPE_FONT, 'center'); k.restore(); k.restore(); OF.pin(k, 460, 232)
    if upto >= 2: p = skia.Path(); p.moveTo(240, 240); p.quadTo(350, 290, 460, 232); k.drawPath(p, kit.ink(4, RED))
@shot('E2 detective envelope', T55, trans='cut', beats=(T55,) + B('n055', 'Ninety', 'Zero', 'paying'))
def e2_det(c, t):
    cam = cam_lerp(t, [(T55, dict(x=-380, y=-180, zoom=2.0)), (K('n055', 'Zero', -.3), dict(x=-200, y=-60, zoom=1.45)), (L1('n055') + .3, dict(x=-170, y=-50, zoom=1.4))])
    def act(k):
        if t < K('n055', 'Zero', -.4): return
        det(k, t, 980, 1015, 1.0, ['n055'], 'suspicious', arms=('present', 'point'))
        if t >= K('n055', 'Zero', -.2): envelope(k, 1180, 640, 200, -8)
    OF.frame(c, t, cam, actors=act, mid_live=lambda k, tt: board_items(k, t, 1 if t < K('n055', 'Ninety', .2) else 2))
    if t >= K('n055', 'Zero'): WG.tag(c, '$0 PAID', 1500, 300, ku(t, K('n055', 'Zero'), .4), rot=5, size=46)

# n056 Dec 2023: the real trailer switches on
T56 = K('n056', dt=-.1)
def big_screen(c, t, on, views=0, frame_=None):
    g(c, 0, 0, W, H, '#07091A', '#0B1230'); x0, y0, x1, y1 = 260, 130, 1660, 918
    glow(c, 960, 520, 1100, '#FF9A5A', int(50 * on)); g(c, x0 - 20, y0 - 20, x1 + 20, y1 + 20, '#16181E', '#0B0C10', r=12)
    if on > 0:
        c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1)); c.saveLayerAlpha(None, int(255 * on)); FG.cover_art(c, x0, y0, x1, y1)
        c.restore(); c.restore()
    if views: WG.counter(c, 0, 0, 0, views, 1.0, unit='', size=70, suffix=' VIEWS', panel=True, box=(x0 + 300, y1 - 150, x1 - 300, y1 - 30))
@shot('E2 trailer', T56, trans='whip', beats=(T56,) + B('n056', 'December', 'trailer'))
def e2_trailer(c, t):
    c.save(); zoom_c(c, 1.16 - .14 * ku(t, T56, 5)); big_screen(c, t, max(.4 * ku(t, T56, 2.8), ku(t, K('n056', 'trailer', -.3), .4)))
    pr = clamp((t - K('n056', 'trailer', -.1)) / 3.2); rrect(c, 260, 944, 1660, 954, 5, fp('#3A4256')); rrect(c, 260, 944, 260 + 1400 * pr, 954, 5, fp(RED)); c.drawCircle(260 + 1400 * pr, 949, 13, fp('#FFFFFF')); c.restore()
    dtag(c, t, K('n056', 'December'), 'DEC 5, 2023')

# n057 that trailer leaks too: phone + clock back + POSTED EARLY
T57 = K('n057', dt=-.1)
@shot('E2 trailer leaks', T57, trans='cut', beats=(T57,) + B('n057', 'leaks', 'post', 'night'))
def e2_tleak(c, t):
    g(c, 0, 0, W, H, '#1C2036', '#0B1230')
    k_ = pop_k2(t, K('n057', 'leaks', -.2)); c.save(); c.translate(560, 560); c.scale(k_, k_); rrect(c, -170, -320, 170, 320, 34, fp('#1A1C22'))
    clip_thumb(c, 0, -40, 300, 'city', 0, t); text(c, 'LEAKED', 0, 200, 44, '#FF5A5A', F_TITLE, 'center'); c.restore()
    hr = 9 - 15 * ku(t, K('n057', 'night', -.3), .8)                              # the wall clock spins back from 9 AM to 6 PM the day before
    x, y, r = 1360, 420, 230; shadow(c, x - r, y - r, x + r, y + r, 120, 18, r=r); c.drawCircle(x, y, r, fp('#F4F1EA')); c.drawCircle(x, y, r, kit.ink(12, '#1A1C22'))
    for i in range(12): a = i / 12 * 2 * math.pi; c.drawLine(x + math.sin(a) * r * .8, y - math.cos(a) * r * .8, x + math.sin(a) * r * .9, y - math.cos(a) * r * .9, kit.ink(6, '#1A1C22'))
    a = hr / 12 * 2 * math.pi; c.drawLine(x, y, x + math.sin(a) * r * .5, y - math.cos(a) * r * .5, kit.ink(12, '#1A1C22')); c.drawLine(x, y, x, y - r * .75, kit.ink(7, '#1A1C22'))
    if t >= K('n057', 'post', -.1):
        k2 = pop_k2(t, K('n057', 'post', -.1)); c.save(); c.translate(1100, 800); c.scale(k2, k2); card(c, 0, 0, 520, 170, -3)
        FG.rockstar_logo(c, 62, 85, .5); T(c, 'POSTED EARLY', 320, 100, 40, RED, F_TITLE, 'center'); c.restore(); c.restore()
    if t >= K('n057', 'night'): WG.tag(c, 'THE NIGHT BEFORE', 1360, 120, ku(t, K('n057', 'night'), .4), rot=-3, size=40)

# n058 ninety million views
T58 = K('n058', dt=-.1)
@shot('E2 90M views', T58, trans='cut', beats=(T58,) + B('n058', 'Ninety', '24', 'world'))
def e2_views(c, t):
    v = 9e7 * ease_out(clamp((t - K('n058', 'Ninety', -.1)) / 1.0)) if t > K('n058', 'Ninety', -.1) else 0
    c.save(); zoom_c(c, 1.0 + .06 * ku(t, T58, 3)); big_screen(c, t, 1.0, v); c.restore()
    if t >= K('n058', '24'): WG.tag(c, 'IN 24 HOURS', 1500, 120, ku(t, K('n058', '24'), .4), rot=4, size=40)
    typed(c, 'A WORLD RECORD', t, K('n058', 'world', -.1), .6, y=110, size=60, gold_words=('RECORD',))

# n059-n066 the courtroom
def crown(c, t, cam, judge_kw=None, dock=True, lives=None):
    def act(k):
        kj = dict(hat=True, face=0, eyes='half', mouth='flat', arms=('down', 'down')); kj.update(judge_kw or {})
        kit.draw_char(k, 960, 560, .5, JUDGE, **kj)
        if dock:
            kit.draw_char(k, 1640, 860, .42, CAST['ukguard'], face=-.5)
            kit.draw_char(k, 1820, 860, .42, KUR, hat=True, face=-.6, pupil=-.8, eyes='dot', mouth='flat')
    CROWN.frame(c, t, cam, actors=act, lives=lives or {})
T59 = K('n059', dt=-.1)
@shot('E2 sentencing court', T59, trans='cut', beats=(T59,) + B('n059', 'Two', 'court', 'sentenced'))
def e2_court(c, t):
    cam = cam_lerp(t, [(T59, dict(x=200, y=-120, zoom=1.0)), (L1('n059') + .3, dict(x=270, y=-70, zoom=1.12))])
    crown(c, t, cam)
    if t >= K('n059', 'Two'): WG.tag(c, '2 WEEKS LATER', 360, 140, ku(t, K('n059', 'Two'), .4), rot=-4, size=40)
    if t >= K('n059', 'sentenced'): WG.tag(c, 'SENTENCING HEARING', 760, 900, ku(t, K('n059', 'sentenced'), .4), rot=2, size=40)
T60 = K('n060', dt=-.1)
@shot('E2 unfit + jury', T60, trans='cut', beats=(T60,) + B('n060', 'doctors', 'fit', 'jury', 'yes'))
def e2_jury(c, t):
    t_j = K('n060', 'jury', -.3)
    if t < t_j:                                                                  # two doctors' reports on the bench, UNFIT stamp
        desk_top(c, t, .6); c.save(); zoom_c(c, 1 + .16 * ku(t, T60, 4.5))
        for i, x in enumerate((700, 1220)):
            card(c, x, 540, 460, 620, (-4, 3)[i]); T(c, 'MEDICAL REPORT', 230, 90, 36, INK, F_TITLE, 'center'); T(c, f'DOCTOR {"AB"[i]}', 230, 140, 28, GREY, F_LABEL, 'center')
            bars(c, 40, 200, 420, 8, 10, seed=i + 3); c.restore()
        if t >= K('n060', 'fit', -.1): round_stamp(c, 'AUG 2023', 'UNFIT FOR TRIAL', 960, 760, 170, rot=-10)
        c.restore(); dtag(c, t, K('n060', 'August', -.1), 'AUG 2023')
    else:                                                                        # the jury: silhouettes, the foreperson stands, PROVED
        cam = cam_lerp(t, [(t_j, dict(x=-620, y=60, zoom=1.6)), (L1('n060') + .3, dict(x=-480, y=100, zoom=1.8))])
        def jurors(k):
            for i in range(12):
                x, y = 20 + (i % 6) * 58, 780 - (i // 6) * 40; up = i == 2 and t >= K('n060', 'yes', -.5)
                sil(k, x, y - 40 * ku(t, K('n060', 'yes', -.5), .3) * up, 190, seed=i, a=235)
        CROWN_J.frame(c, t, cam, actors=jurors)
        if t >= K('n060', 'yes', -.2):
            k_ = pop_k2(t, K('n060', 'yes', -.2)); c.save(); c.translate(1300, 520); c.scale(k_, k_); card(c, 0, 0, 480, 280, 3)
            T(c, 'DID HE DO IT?', 240, 90, 40, INK, TYPE_FONT, 'center'); T(c, 'PROVED', 240, 200, 80, RED, F_TITLE, 'center'); c.restore(); c.restore()
        if t >= K('n060', 'jury'): WG.tag(c, 'THE JURY', 520, 940, ku(t, K('n060', 'jury'), .4), rot=-3, size=40)
T61 = K('n061', dt=-.1)
@shot('E2 twelve offenses', T61, trans='cut', beats=(T61,) + B('n061', 'Twelve', 'hotel'))
def e2_twelve(c, t):
    desk_top(c, t, .7); c.save(); zoom_c(c, 1 + .06 * ku(t, T61, 3))
    tally_sheet(c, 860, 560, 560, int(12 * clamp((t - K('n061', 'Twelve', -.2)) / .9)), -2)
    if t >= K('n061', 'hotel', -.2):
        k_ = pop_k2(t, K('n061', 'hotel', -.2)); c.save(); c.translate(1380, 420); c.scale(k_, k_); card(c, 0, 0, 280, 330, 6, col='#FFFFFF')
        g(c, 16, 16, 264, 250, '#2E3770', '#1E2350'); g(c, 60, 160, 220, 240, '#F6F6F9', '#D2D6E2'); g(c, 30, 60, 90, 150, '#0E1020', '#1C2036')
        text(c, 'HOTEL HACK', 140, 300, 30, INK, TYPE_FONT, 'center'); c.restore(); c.restore()
    c.restore()
    if t >= K('n061', 'Twelve'): WG.tag(c, '12 OFFENSES', 520, 150, ku(t, K('n061', 'Twelve'), .4), rot=-3, size=46)
T62 = K('n062', dt=-.1)
@shot('E2 defense trailer', T62, trans='cut', beats=(T62,) + B('n062', 'side', 'trailer', 'Look', 'harm'))
def e2_defense(c, t):
    cam = cam_lerp(t, [(T62, dict(x=300, y=-60, zoom=1.35)), (L1('n062') + .3, dict(x=200, y=-70, zoom=1.25))])
    roll = ku(t, K('n062', 'trailer', -.4), .8)
    crown(c, t, cam, judge_kw=dict(eyes='half', brow=-.1), lives={'back': lambda k, tt: None})
    sx, sy = to_screen(2400 - 1400 * roll, 1000, dict(cam, y=cam['y'] + 120), 1.0); c.save()   # cart stays where it was on screen
    c.translate(sx, sy); c.scale(1.35, 1.35); trailer_cart(c, 0, 0, 300, 90000000, t); c.restore()
    if t >= K('n062', 'side'): WG.tag(c, 'HIS LAWYERS', 360, 150, ku(t, K('n062', 'side'), .4), rot=-4, size=40)
    typed(c, 'WHERE\'S THE HARM?', t, K('n062', 'harm', -.2), .6, y=110, size=56)
T63 = K('n063', dt=-.1)
@shot('E2 leak defense', T63, trans='cut', beats=(T63,) + B('n063', 'leak', 'defense'))
def e2_leakdef(c, t):
    c.save(); zoom_c(c, 1.0 + .12 * ku(t, T63, 2)); g(c, 0, 0, W, H, '#C99A62', '#8A5E34'); trailer_cart(c, 960, 1000, 620, 90000000, t); c.restore()
    typed(c, 'THE LEAK BECAME HIS DEFENSE.', t, K('n063', 'leak', -.2), .9, y=90, size=56, gold_words=('DEFENSE.',))
T64 = K('n064', dt=-.1)
@shot('E2 judge rejects', T64, trans='cut', beats=(T64,) + B('n064', 'doesn', 'Real', 'hurt'))
def e2_reject(c, t):
    cam = cam_lerp(t, [(T64, dict(x=0, y=-210, zoom=1.85)), (L1('n064') + .3, dict(x=0, y=-190, zoom=1.95))])
    sh = math.sin((t - K('n064', 'doesn')) * 12) * .5 if K('n064', 'doesn') <= t < K('n064', 'doesn') + 1.2 else 0
    crown(c, t, cam, judge_kw=dict(face=sh, eyes='half', mouth='frown', brow=-.3, arms=('push', 'down') if t >= K('n064', 'Real', -.2) else ('down', 'down')))
    if t >= K('n064', 'hurt', -.2): WG.tag(c, 'REAL PEOPLE GOT HURT', 960, 940, ku(t, K('n064', 'hurt', -.2), .4), rot=-2, size=44)
T65 = K('n065', dt=-.1)
def gauge(c, x, y, r, v):
    card(c, x, y, r * 2.4, r * 1.7, 2); cx, cy = r * 1.2, r * 1.25
    for i, colr in enumerate(('#7FB3E0', '#F2C230', ORANGE, RED)):
        p = skia.Path(); p.addArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), 180 + i * 45, 45); c.drawPath(p, kit.ink(r * .22, colr))
    a = math.pi * (1 - v); c.drawLine(cx, cy, cx + math.cos(a) * r * .85, cy - math.sin(a) * r * .85, kit.ink(10, INK)); c.drawCircle(cx, cy, 14, fp(INK))
    T(c, 'RISK TO THE PUBLIC', cx, r * .3, r * .16, INK, F_TITLE, 'center'); T(c, 'HIGH' if v > .7 else '', cx, cy + r * .4, r * .22, RED, F_TITLE, 'center'); c.restore()
@shot('E2 high risk', T65, trans='cut', beats=(T65,) + B('n065', 'skills', 'drive', 'high'))
def e2_risk(c, t):
    cam = cam_lerp(t, [(T65, dict(x=-60, y=-100, zoom=1.5)), (L1('n065') + .3, dict(x=-60, y=-60, zoom=1.7))]); tap = t >= K('n065', 'skills', -.1) and int((t - K('n065', 'skills', -.1)) * 3) % 2 == 0
    crown(c, t, cam, judge_kw=dict(face=-.3, eyes='half', mouth='flat', brow=-.2, arms=('point', 'down') if tap else ('hold', 'down')))
    k_ = pop_k2(t, K('n065', 'skills', -.2)); c.save(); c.translate(1500, 600); c.scale(k_, k_); gauge(c, 0, 0, 230, .15 + .8 * ku(t, K('n065', 'high', -.3), .6)); c.restore()
T66 = K('n066', dt=-.1)
@shot('E2 asap', T66, trans='cut', beats=(T66,) + B('n066', 'doctors', 'hacking', 'soon'))
def e2_asap(c, t):
    desk_top(c, t, .6); c.save(); zoom_c(c, 1 + .07 * ku(t, T66, 3)); sl = ku(t, K('n066', 'doctors', -.2), .35)
    c.save(); c.translate(0, 700 * (1 - sl)); card(c, 960, 540, 900, 800, -2); T(c, 'MEDICAL REPORT', 450, 100, 52, INK, F_TITLE, 'center')
    bars(c, 80, 180, 820, 4, 10, seed=7); T(c, 'He wants to go back to hacking', 80, 440, 42, INK, TYPE_FONT)
    if t >= K('n066', 'soon', -.3):
        u = ku(t, K('n066', 'soon', -.3), .4); c.drawRect(skia.Rect(70, 476, 70 + 520 * u, 540), fp(GOLD, 150))
    T(c, '"as soon as possible"', 80, 520, 48, INK, TYPE_FONT); bars(c, 80, 600, 820, 3, 10, seed=9); c.restore(); c.restore(); c.restore()

# n067 the 17-year-old partner: black bar, 18-month youth order
T67 = K('n067', dt=-.1)
@shot('E2 partner', T67, trans='whip', beats=(T67,) + B('n067', 'partner', 'named', '18-month'))
def e2_partner(c, t):
    wk = clamp((t - T67) / 3.5); cam = dict(x=0, y=120, zoom=1.7)   # the coat of arms stays in frame
    def act(k):
        x = 900 + 300 * wk; contact(k, x, 790, 20); kit.draw_char(k, x, 790, .22, CAST['customer'], legs=walk_legs(t), face=.4, eyes='dot', mouth='flat', rim=RIM_WARM)
    COURT.frame(c, t, cam, actors=act)
    sx, sy = to_screen(900 + 300 * wk, 790 - 100, cam, .9)
    if t >= K('n067', 'named', -.3): c.drawRect(skia.Rect(sx - 60, sy - 40, sx + 60, sy - 6), fp('#000000'))     # the black bar over his eyes
    if t >= K('n067', 'partner'): WG.tag(c, 'HIS PARTNER, 17 - CAN\'T BE NAMED', 960, 140, ku(t, K('n067', 'partner'), .4), rot=-2, size=38)
    if t >= K('n067', '18-month'): WG.tag(c, '18-MONTH YOUTH ORDER', 960, 940, ku(t, K('n067', '18-month'), .4), rot=2, size=42)

# n068 not a calendar: the pages go blank, the doctor's clipboard
T68 = K('n068', dt=-.1)
@shot('E2 no calendar', T68, trans='cut', beats=(T68,) + B('n068', 'hospital', 'doctors', 'calendar'))
def e2_nocal(c, t):
    g(c, 0, 0, W, H, '#DCE3E8', '#B8C2CA'); glow(c, 960, 300, 900, '#FFFFFF', 60)
    blank = ku(t, K('n068', 'calendar', -.3), .4)
    c.save(); c.translate(660, 520); calendar_page(c, 0, 0, -2, mon='RELEASE' if blank < .5 else ' ', day=' ' if blank > .5 else '?', dow='NO DATE' if blank > .5 else ' '); c.restore()
    if t >= K('n068', 'doctors', -.2):                                          # the clipboard hangs where the date should be
        k_ = ku(t, K('n068', 'doctors', -.2), .4); c.save(); c.translate(1320, 520 - 300 * (1 - k_)); g(c, -170, -230, 170, 230, '#8A5E34', '#6A4426', r=14)
        g(c, -60, -250, 60, -210, '#B8BEC6', '#8A9098', r=6); card(c, 0, 20, 290, 380, 0); T(c, 'DOCTORS', 145, 70, 36, INK, F_TITLE, 'center'); T(c, 'DECIDE', 145, 120, 36, INK, F_TITLE, 'center')
        bars(c, 30, 170, 260, 4, 10, seed=1); c.restore(); c.restore()
    if t >= K('n068', 'hospital'): WG.tag(c, 'HOSPITAL ORDER', 960, 140, ku(t, K('n068', 'hospital'), .4), rot=-2, size=42)

# n069 the detective beside the locked hospital door
T69 = K('n069', dt=-.1)
@shot('E2 detective hospital', T69, trans='cut', beats=(T69,) + B('n069', 'prison', 'secure', 'end'))
def e2_hosp(c, t):
    cam = cam_lerp(t, [(T69, dict(x=0, y=-60, zoom=1.0)), (L1('n069') + .3, dict(x=-80, y=-20, zoom=1.2))])
    def act(k):
        det(k, t, 640, 1000, 1.0, ['n069'], 'thinking' if t < K('n069', 'end', -.4) else 'suspicious', arms=('hold', 'point'), rim='#EAF6FF')
        if t >= K('n069', 'end', -.3):
            k.save(); k.translate(1120, 560); k.rotate(-8); card(k, 0, 0, 220, 150, 0, kind='lined'); T(k, 'NO END', 30, 70, 34, RED, TYPE_FONT); T(k, 'DATE', 30, 116, 34, RED, TYPE_FONT); k.restore(); k.restore()
    HOSPITAL.frame(c, t, cam, actors=act)
    if t >= K('n069', 'secure'): WG.tag(c, 'SECURE HOSPITAL', 1250, 220, ku(t, K('n069', 'secure'), .4), rot=3, size=42)
    if t >= K('n069', 'prison'): WG.tag(c, 'NOT PRISON', 1300, 900, ku(t, K('n069', 'prison'), .4), rot=-3, size=40)
