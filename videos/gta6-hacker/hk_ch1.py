"""EXHIBIT 1: The Hotel Room (n008-n030) - shots per shot_plan.md. Every element lands on its word (K(line, word))."""
from hk_core import *                                            # noqa: F401,F403
from engine import stages as ST
from engine.paper import card, T, bars, round_stamp, INK, GREY
from hk_places import HOTEL, stick, STICK
from hk_places2 import STREET, street_life, police, STREET_BLUE, BEDROOM, screens, door_open, sit_char, CHAIR_X, DESK_SCREENS
from hk_places3 import SHOP, SERVER, rack_alert
from hk_props import keyboard, game_photo
from hk_props2 import logo_strip, ransom_note, gpu, phones_row, btc_chest, badge_roll
from engine.props import nvidia_logo
from engine.cast import CAST
import office25d as OF
POL = CAST['ukpolice']

def B(lid, *ws): return tuple(K(lid, w) for w in ws)
def kur_seat(c, t, face=.6, pupil=.9, eyes='half', mouth='flat', arms=('hold', 'hold'), **kw):
    sit_char(c, CHAIR_X, 846, .95, KUR, hat=True, rim='#BFE4FF', face=face, pupil=pupil, eyes=eyes, mouth=mouth, arms=arms, **kw)

chapter('n008', 1, 'The Hotel Room')

# n008 street at night (chapter card over the first 3.6 s)
@shot('E1 street', K('n008', dt=-.15), trans='dissolve', beats=B('n008', '2021', 'Oxfordshire'))
def e1_street(c, t):
    t0 = K('n008', dt=-.15); t1 = L1('n008') + .2
    cam = cam_lerp(t, [(t0, dict(x=0, y=-120, zoom=1.15)), (t1, dict(x=STREET_BLUE[0] - 960, y=STREET_BLUE[1] - 540, zoom=1.7))])
    STREET.frame(c, t, cam, lives={'houses': street_life})
    dtag(c, t, K('n008', '2021'), '2021')
    if t >= K('n008', 'Oxfordshire'): WG.tag(c, 'OXFORDSHIRE, ENGLAND', 960, 960, ku(t, K('n008', 'Oxfordshire'), .4), rot=-3, size=40)

# n009 through the blue window into the bedroom
T9 = K('n009', dt=-.1)
@shot('E1 bedroom', T9, trans='through', beats=(T9,) + B('n009', 'Arion'))
def e1_bedroom(c, t):
    cam = cam_lerp(t, [(T9, dict(x=-190, y=-60, zoom=1.35)), (L1('n009') + .2, dict(x=-250, y=-20, zoom=1.15))])   # Kurtaj clear of his name tag
    BEDROOM.frame(c, t, cam, lives={'back': lambda k, tt: screens(k, tt)}, actors=lambda k: kur_seat(k, t, face=.5 + .1 * math.sin(t)))
    name_tag(c, t, K('n009', 'Arion', -.2), 'ARION KURTAJ', 'OXFORDSHIRE, 16')

# n010 the middle screen: chat, LAPSUS$
T10 = K('n010', dt=-.1); SCR = (220, 120, 1700, 900)
@shot('E1 lapsus chat', T10, trans='cut-in', beats=(T10,) + B('n010', 'hacking', 'calls'))
def e1_chat(c, t):
    z = 1 + .05 * ku(t, T10, 3); c.save(); zoom_c(c, z); monitor(c, SCR, t)
    x0, y0, x1, y1 = SCR; g(c, x0, y0, x1, y1, '#101A36', '#0B1230'); g(c, x0, y0, x1, y0 + 70, '#2A3A7A', '#22306A')
    text(c, 'group chat', x0 + 30, y0 + 48, 34, '#BFE4FF', F_LABEL)
    t_name = K('n010', 'calls'); nm = 'LAPSUS$'; shown = int(clamp((t - t_name) / .5) * len(nm))
    if shown: text(c, nm[:shown], (x0 + x1) / 2, y0 + 250, 160, WHITE, F_LABEL, 'center')   # Barlow: the slab $ read as 'LAPSUSS$'
    for i in range(6):                                                  # anonymous avatars pop in
        ti = K('n010', 'hacking') + i * .22
        if t >= ti:
            k = pop_k2(t, ti); cx = x0 + 260 + i * 200; cy = y0 + 520
            c.save(); c.translate(cx, cy); c.scale(k, k); c.drawCircle(0, 0, 64, fp('#2A3A7A')); c.drawCircle(0, -14, 24, fp('#0B1230'))
            c.drawPath(path([(-40, 44), (40, 44), (28, 12), (-28, 12)]), fp('#0B1230')); text(c, '?', 0, 24, 30, '#BFE4FF', F_TITLE, 'center'); c.restore()
            rrect(c, cx - 70, cy + 90, cx + 70, cy + 104, 6, fp('#3A4A8A'))
    c.restore()

# n011 corkboard: Samsung / Microsoft / Nvidia, red string
T11 = K('n011', dt=-.1)
@shot('E1 giants', T11, trans='whip', beats=(T11,) + B('n011', 'Samsung', 'Microsoft', 'Nvidia'))
def e1_giants(c, t):
    c.save(); zoom_c(c, 1.04 - .04 * ku(t, T11, 3)); ST.bg(c, 'cork', t)
    pins = []
    for i, (w, nm) in enumerate((('Samsung', 'samsung'), ('Microsoft', 'microsoft'), ('Nvidia', 'nvidia'))):
        ti = K('n011', w, -.1)
        if t < ti: continue
        x, y = 480 + i * 480, 520 + (40 if i == 1 else 0); k = pop_k2(t, ti)
        c.save(); c.translate(x, y); c.scale(k, k); c.rotate((-3, 2, -2)[i])
        card(c, 0, 0, 400, 280, 0); logo_strip(c, 200, 140, 150, [nm], 1.0); c.restore(); c.restore()
        OF.pin(c, x, y - 120); pins.append((x, y - 120))
    for (a, b), (cc_, d) in zip(pins, pins[1:]):
        p = skia.Path(); p.moveTo(a, b); p.quadTo((a + cc_) / 2, b + 60, cc_, d); c.drawPath(p, kit.ink(5, RED))
    text(c, 'LAPSUS$ TARGETS', 960, 364, 46, INK, TYPE_FONT, 'center')   # on the paper, under the stage's string
    c.restore()

# n012 the tricks: fake caller ID, SIM card, cash envelope
T12 = K('n012', dt=-.1)
def _icon_card(c, x, y, rot, kind, label, k):
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot); card(c, 0, 0, 380, 330, 0)
    if kind == 'call':
        rrect(c, 140, 40, 240, 220, 18, fp('#1B2340')); rrect(c, 150, 60, 230, 190, 8, fp('#BFE4FF'))
        text(c, 'BANK', 190, 110, 22, INK, F_LABEL, 'center'); text(c, 'calling...', 190, 140, 18, GREY, F_LABEL, 'center')
        c.drawCircle(170, 170, 10, fp('#3BB273')); c.drawCircle(210, 170, 10, fp(RED))
    elif kind == 'sim':
        c.drawPath(path([(130, 50), (230, 50), (260, 80), (260, 210), (130, 210)]), fp('#E9EDF2')); rrect(c, 160, 100, 230, 170, 8, fp('#D4AF37'))
        for k_ in range(3): c.drawLine(160, 115 + k_ * 20, 230, 115 + k_ * 20, kit.ink(3, '#A8862A'))
    else:
        g(c, 110, 70, 270, 190, '#E8D9B5', '#CDB98C', r=6); c.drawPath(path([(110, 70), (190, 130), (270, 70)]), kit.ink(3, '#A8956A'))
        for k_ in range(3): rrect(c, 140 + k_ * 12, 40 - k_ * 6, 250 + k_ * 12, 90 - k_ * 6, 4, fp('#6E9E62'))
    text(c, label, 190, 285, 34, INK, TYPE_FONT, 'center'); c.restore(); c.restore()
@shot('E1 tricks', T12, trans='cut', beats=(T12,) + B('n012', 'Fake', 'Stolen', 'insiders'))
def e1_tricks(c, t):
    c.save(); zoom_c(c, 1.0 + .05 * ku(t, T12, 4), 960, 560); ST.bg(c, 'cork', t)
    for i, (w, kind, lab) in enumerate((('Fake', 'call', 'FAKE CALLS'), ('Stolen', 'sim', 'STOLEN NUMBERS'), ('insiders', 'cash', 'PAID INSIDERS'))):
        ti = K('n012', w, -.1)
        if t >= ti: _icon_card(c, 470 + i * 490, 560, (-4, 2, -2)[i], kind, lab, pop_k2(t, ti)); OF.pin(c, 470 + i * 490, 420)
    c.restore()

# n013 the phone shop (EE / BT)
T13 = K('n013', dt=-.1)
@shot('E1 phone shop', T13, trans='whip', beats=(T13,) + B('n013', 'target', 'phone'))
def e1_shop(c, t):
    cam = cam_lerp(t, [(T13, dict(x=0, y=-40, zoom=1.0)), (L1('n013') + .1, dict(x=-120, y=-160, zoom=1.35))])
    SHOP.frame(c, t, cam, actors=lambda k: (contact(k, 1200, 900, 44), kit.draw_char(k, 1200, 900, .45, KUR, hat=True, rim=RIM_NIGHT, face=-.6, pupil=-.8, eyes='dot', mouth='flat',
                                                                                      legs=walk_legs(t) if t < K('n013', 'phone') else None)))
    if t >= K('n013', 'phone'): WG.tag(c, 'BT  /  EE', 1060, 860, ku(t, K('n013', 'phone'), .4), rot=-4, size=44)

# n014 through the shop door into the server aisle; two racks turn red
T14 = K('n014', dt=-.1)
@shot('E1 server', T14, trans='through', beats=(T14,) + B('n014', 'breaks', 'mobile', 'EE'))
def e1_server(c, t):
    cam = cam_lerp(t, [(T14, dict(zoom=1.0)), (L1('n014') + .3, dict(zoom=1.25, y=-20))])
    SERVER.frame(c, t, cam, lives={'back': lambda k, tt: rack_alert(k, tt, ku(t, K('n014', 'breaks'), .6))})
    if t >= K('n014', 'EE', -.1): WG.tag(c, 'BT  +  EE SYSTEMS', 960, 880, ku(t, K('n014', 'EE', -.1), .4), rot=-3, size=40)

# n015 phones row: SIMs fly out (match cut from the red rack lights)
T15 = K('n015', dt=-.1)
@shot('E1 hijacked phones', T15, trans='flash', beats=(T15,) + B('n015', 'Weeks', 'hijacked'))
def e1_phones(c, t):
    desk_top(c, t, .6); c.save(); zoom_c(c, 1.0 + .06 * ku(t, T15, 3))
    phones_row(c, 960, 560, 5, 170, clamp((t - K('n015', 'start')) / (K('n015', 'hijacked') + .6 - K('n015', 'start'))), t)
    c.restore()
    if t >= K('n015', 'Weeks'): WG.tag(c, 'WEEKS LATER', 300, 150, ku(t, K('n015', 'Weeks'), .4), rot=-4, size=38)
    if t >= K('n015', 'hijacked'): WG.tag(c, 'NUMBERS HIJACKED', 960, 930, ku(t, K('n015', 'hijacked'), .4), rot=3, size=44)

# n016 the dark phone gets the bank code
T16 = K('n016', dt=-.1)
@shot('E1 bank code', T16, trans='cut-in', beats=(T16,) + B('n016', 'controls', 'Including', 'bank'))
def e1_code(c, t):
    c.save(); zoom_c(c, 1.0 + .06 * ku(t, T16, 3)); ST.bg(c, 'phone', t)
    if t >= K('n016', 'Including', -.2):
        b = ST.bubble(c, 'YOUR BANK CODE: 4819', 60)
        c.save(); c.translate(960, 560); c.rotate(-4); c.translate(-960, -560)
        WG.text_card(c, 'YOUR BANK CODE: 4819', t - K('n016', 'Including', -.2), ('4819',), bg=None, size=60, color=NAVY, dur=1.0, box=b, edge=True)
        c.restore()
    c.restore()
    if t >= K('n016', 'controls'): WG.tag(c, 'HIS PHONE NOW', 1500, 260, ku(t, K('n016', 'controls'), .4), rot=5, size=38)

# n017-n018 the ransom note: $4,000,000, then UNPAID
T17 = K('n017', dt=-.1)
@shot('E1 ransom 4M', T17, trans='whip', beats=(T17,) + B('n017', 'ransom', 'million') + B('n018', 'Nobody'))
def e1_ransom(c, t):
    desk_top(c, t); z = 1.0 + .08 * ku(t, T17, 3.5); c.save(); zoom_c(c, z)
    sl = ku(t, K('n017', 'ransom', -.25), .35); ransom_note(c, 960 + 900 * (1 - sl), 540, 500, -4, demand='', to='TO: BT / EE', u=1.0)
    v = 4e6 * ease_out(clamp((t - K('n017', 'million', -.5)) / .8)) if t > K('n017', 'million', -.5) else 0
    dx_ = 900 * (1 - sl); WG.counter(c, 0, 0, 0, v, 1.0, unit='$', loss=False, size=58, panel=False, box=(760 + dx_, 540, 1150 + dx_, 640))   # rides on the note
    if t >= K('n018', 'Nobody', -.05): round_stamp(c, 'RANSOM', 'UNPAID', 1050, 790, 105, rot=-14)
    c.restore()
    typed(c, 'NOBODY PAYS.', t, K('n018', 'Nobody'), .6, y=110, size=64, gold_words=('PAYS.',))

# n019 Nvidia: the glass door, the badge roll spills out
T19 = K('n019', dt=-.1)
SIGN_X, SIGN_S = 915, 1.0
@shot('E1 nvidia door', T19, trans='whip', beats=(T19,) + B('n019', 'February', 'Nvidia', 'Logins', '71,000'))
def e1_nvidia(c, t):
    cam = ku(t, T19, 4.5); c.save(); zoom_c(c, 1.0 + .12 * cam, 960, 420 + 260 * cam)
    g(c, 0, 0, W, 860, '#2A2F4A', '#1C2036'); g(c, 0, 860, W, H, '#3A3E58', '#24283E')
    g(c, 560, 300, 1360, 860, '#9FB8CC', '#6E8AA4'); c.drawRect(skia.Rect(950, 300, 970, 860), fp('#2A2F4A'))   # glass double door
    for x in (560, 960): c.drawLine(x + 60, 320, x + 200, 840, kit.ink(10, '#FFFFFF', 40))
    g(c, 540, 280, 1380, 300, '#3A3E58', '#2A2F4A')                                                              # door frame head
    shadow(c, 500, 110, 1420, 240, 60, 12); g(c, 500, 110, 1420, 240, '#14161E', '#0B0C12', r=10)                 # lit sign plate above the door (QA 13 Dec: the logo hung off the glass)
    glow(c, 960, 175, 520, '#76B900', 40)
    nvidia_logo(c, SIGN_X, 175, SIGN_S, 'NVIDIA', on_dark=True)
    if t >= K('n019', 'Logins', -.2): badge_roll(c, 960, 560, ku(t, K('n019', 'Logins', -.2), 1.4), 14, 100)   # smaller spill: stays above the captions
    c.restore()
    dtag(c, t, K('n019', 'February'), 'FEB 2022')
    if t >= K('n019', '71,000'):
        WG.counter(c, 960, 400, 0, 71000 * ease_out(clamp((t - K('n019', '71,000')) / .7)), 1.0, unit='', size=70, suffix='+ LOGINS')

# n020 the graphics card + the strange note
T20 = K('n020', dt=-.1)
@shot('E1 gpu note', T20, trans='cut', beats=(T20,) + B('n020', 'Unlock', 'crypto', 'strangest'))
def e1_gpu(c, t):
    desk_top(c, t); c.save(); zoom_c(c, 1.0 + .07 * ku(t, T20, 4))
    gpu(c, 900, 560, 760, -3, lock=1 - ku(t, K('n020', 'Unlock'), .5))
    if t >= K('n020', 'crypto', -.2):
        k = pop_k2(t, K('n020', 'crypto', -.2)); c.save(); c.translate(1340, 300); c.scale(k, k); card(c, 0, 0, 470, 220, 6, kind='lined')
        T(c, 'UNLOCK THE', 60, 100, 40, INK, TYPE_FONT); T(c, 'CARDS - OR ELSE', 60, 150, 40, INK, TYPE_FONT); c.restore(); c.restore()
        if k > .6: OF.pin(c, 1340, 200)
    c.restore()
    typed(c, 'THE STRANGEST RANSOM NOTE', t, K('n020', 'strangest', -.2), 1.0, y=940, size=56, gold_words=('STRANGEST',))

# n021 rival forum leak -> a red pin on a map of Oxford
T21 = K('n021', dt=-.1); MAP = (240, 130, 1680, 890)
@shot('E1 doxxed', T21, trans='cut', beats=(T21,) + B('n021', 'March', 'turn', 'name', 'address'))
def e1_dox(c, t):
    c.save(); zoom_c(c, 1.0 + .08 * ku(t, K('n021', 'name'), 2.5), 1120, 560); monitor(c, MAP, t)
    x0, y0, x1, y1 = MAP; m = ku(t, K('n021', 'name', -.2), .4)
    g(c, x0, y0, x1, y1, '#1B2130', '#121826')                                   # the rival forum
    text(c, 'FORUM', x0 + 40, y0 + 60, 40, WHITE, F_TITLE); text(c, 'NEW POST', x0 + 40, y0 + 130, 34, '#FF8A8A', F_LABEL)
    for i in range(7): rrect(c, x0 + 40, y0 + 180 + i * 46, x0 + 40 + (520 if i % 3 else 420), y0 + 204 + i * 46, 6, fp('#3A4A6A', 200))
    c.save(); c.clipRect(skia.Rect(x0 + 620, y0 + 40, x1 - 40, y1 - 40))
    g(c, x0 + 620, y0 + 40, x1 - 40, y1 - 40, '#E8E4D8', '#D8D2C2')             # the map of Oxford
    p = skia.Path(); p.moveTo(x0 + 700, y1); p.cubicTo(x0 + 900, y0 + 500, x0 + 760, y0 + 300, x1 - 300, y0 + 40); c.drawPath(p, kit.ink(26, '#9CC3E0'))
    rnd = random.Random(5)
    for _ in range(14):
        a_ = (rnd.uniform(x0 + 620, x1 - 40), rnd.uniform(y0 + 40, y1 - 40)); b_ = (rnd.uniform(x0 + 620, x1 - 40), rnd.uniform(y0 + 40, y1 - 40))
        c.drawLine(*a_, *b_, kit.ink(rnd.choice((4, 7)), '#FFFFFF'))
    text(c, 'OXFORD', x1 - 260, y0 + 120, 40, '#5A6A88', F_LABEL)
    c.restore()
    if t >= K('n021', 'address', -.1):                                       # the red pin drops
        k = ku(t, K('n021', 'address', -.1), .3); px, py = x0 + 1080, y0 + 430 - 200 * (1 - k)
        c.drawOval(skia.Rect(px - 18, y0 + 440, px + 18, y0 + 450), fp('#000000', int(90 * k))); c.drawCircle(px, py - 40, 30, fp(RED)); c.drawPath(path([(px - 22, py - 28), (px + 22, py - 28), (px, py + 8)]), fp(RED))
        c.drawCircle(px, py - 40, 11, fp('#FFFFFF'))
    if m: c.drawRect(skia.Rect(x0 + 40, y0 + 180, x0 + 580, y0 + 480), fp('#0B1230', int(200 * m))); text(c, 'NAME + HOME ADDRESS', x0 + 310, y0 + 340, 36, '#FF8A8A', F_LABEL, 'center')
    c.restore()
    dtag(c, t, K('n021', 'March'), 'MARCH 2022')
    if t >= K('n021', 'turn'): WG.tag(c, 'RIVAL HACKERS', 420, 960, ku(t, K('n021', 'turn'), .4), rot=-3, size=38)

# n022-n023 the bitcoin chest: CLAIMED $14M?, then NEVER PROVEN
T22 = K('n022', dt=-.1)
@shot('E1 bitcoin chest', T22, trans='dissolve', beats=(T22,) + B('n022', '300', 'About') + B('n023', 'Nobody', 'proven'))
def e1_chest(c, t):
    desk_top(c, t, .8); c.save(); zoom_c(c, 1.0 + .08 * ku(t, T22, 5), 960, 620)
    btc_chest(c, 960, 900, 620, fill_=1.0, lid=ku(t, K('n022', '300', -.2), .5), t=t)
    if t >= K('n022', 'About'): WG.tag(c, 'CLAIMED: $14M?', 1380, 430, ku(t, K('n022', 'About'), .4), rot=6, size=46)
    if t >= K('n023', 'Nobody', -.1): WG.sticky(c, '?', 700, 420, ku(t, K('n023', 'Nobody', -.1), .3), rot=-8, w=200)
    c.restore()
    typed(c, 'NEVER PROVEN', t, K('n023', 'proven', -.4), .6, y=75, size=60)

# n024 the dad in the doorway
T24 = K('n024', dt=-.1)
@shot('E1 dad', T24, trans='cut', beats=(T24,) + B('n024', 'BBC', 'thought', 'video'))
def e1_dad(c, t):
    cam = cam_lerp(t, [(T24, dict(x=-380, y=0, zoom=1.35)), (L1('n024') + .3, dict(x=-300, y=20, zoom=1.45))])
    def act(k):
        kur_seat(k, t, face=.7, pupil=.9, eyes='half', mouth='flat')
        if t >= K('n024', 'video', -.2):                                      # the controller in his hands (the game he seems to play)
            k.save(); k.translate(CHAIR_X + 60, 640); k.rotate(-10); rrect(k, -60, -22, 60, 22, 20, fp('#1A1C22')); k.drawCircle(-30, 0, 8, fp('#3A3E48')); k.drawCircle(34, -4, 6, fp(RED)); k.restore()
    BEDROOM.frame(c, t, cam, lives={'back': lambda k, tt: (screens(k, tt), door_open(k, tt, ku(t, T24 + .1, .7)))}, actors=act)
    if t >= K('n024', 'BBC'): WG.tag(c, 'HIS DAD, TO THE BBC', 520, 930, ku(t, K('n024', 'BBC'), .4), rot=-3, size=38)

# n025 seven arrests: police lights + seven evidence tags
T25 = K('n025', dt=-.1)
@shot('E1 seven arrests', T25, trans='whip', beats=(T25,) + B('n025', 'police', 'seven', 'youngest'))
def e1_arrests(c, t):
    on = ku(t, K('n025', 'police', -.2), .3)
    STREET.frame(c, t, dict(x=-200, y=40, zoom=1.25), lives={'houses': street_life, 'fore': lambda k, tt: police(k, tt, on)})
    if t >= K('n025', 'seven', -.1):                                          # the hook board with seven evidence tags
        c.drawRect(skia.Rect(0, 0, W, H), fp('#0B1230', int(120 * ku(t, K('n025', 'seven', -.1), .3))))
        g(c, 360, 300, 1560, 340, '#6A4A30', '#4E3622', r=6)
        for i, age in enumerate((16, 17, 17, 18, 19, 20, 21)):
            ti = K('n025', 'seven', -.1) + i * .1
            if t < ti: continue
            x = 450 + i * 170; sw = math.sin((t - ti) * 6) * 6 * (1 - clamp((t - ti) / 1.2))
            c.save(); c.translate(x, 330); c.rotate(sw); kk = pop_k2(t, ti, .3); c.scale(kk, kk); c.drawLine(0, 0, 0, 60, kit.ink(3, '#D8D2C2'))
            young = age == 16 and t >= K('n025', 'youngest', -.1)
            card(c, 0, 150, 130, 190, 0, col='#FFF6D8' if young else '#F4EFE2'); T(c, 'LAPSUS$', 18, 60, 22, INK, TYPE_FONT); T(c, f'AGE {age}', 18, 120, 34, RED if young else INK, F_LABEL)
            c.restore(); c.restore(); c.drawCircle(x, 330, 8, fp(GOLD))
        if t >= K('n025', 'youngest'): WG.tag(c, 'YOUNGEST: 16', 450, 700, ku(t, K('n025', 'youngest'), .4), rot=-4, size=40)

# n026 the officer bags the laptop
T26 = K('n026', dt=-.1)
@shot('E1 laptop seized', T26, trans='cut', beats=(T26,) + B('n026', 'catch', 'charged', 'laptop'))
def e1_seized(c, t):
    cam = dict(x=180, y=-10, zoom=1.12); lift = ku(t, K('n026', 'laptop', -.3), .6)
    def act(k):
        kur_seat(k, t, face=.3, pupil=.6, eyes='wide' if t > K('n026', 'charged') else 'half', mouth='frown', arms=('down', 'down'))
        contact(k, 1380, 1000, 60)
        kit.draw_char(k, 1380, 1000, .95, POL, hat=True, rim='#BFE4FF', face=-.5, pupil=-.6, eyes='dot', mouth='flat', arms=('hold', 'down'))
        bx, by = 1240, 790 - 70 * lift                                        # the evidence bag with the laptop in his hand
        rrect(k, bx - 110, by - 80, bx + 110, by + 80, 10, fp('#E9F2F8', 170)); rrect(k, bx - 90, by - 50, bx + 90, by + 50, 6, fp('#3A3E48'))
        k.drawRect(skia.Rect(bx - 110, by - 80, bx + 110, by - 60), fp(RED, 200)); text(k, 'EVIDENCE', bx, by - 64, 16, WHITE, F_LABEL, 'center')
        if t >= K('n026', 'charged'): round_stamp(k, 'POLICE', 'CHARGED', bx + 40, by + 20, 70, rot=-12)
    BEDROOM.frame(c, t, cam, lives={'back': lambda k, tt: screens(k, tt, 'off')}, actors=act)
    if t >= K('n026', 'catch'): WG.tag(c, 'ARRESTED', 520, 930, ku(t, K('n026', 'catch'), .4), rot=-3, size=40)

# n027 the back seat of the police car at night
T27 = K('n027', dt=-.1)
@shot('E1 police car', T27, trans='whip', beats=(T27,) + B('n027', 'September', 'move', 'protection'))
def e1_car(c, t):
    g(c, 0, 0, W, H, '#0B1230', '#141A3E')                                     # car interior
    wx0, wy0, wx1, wy1 = 760, 220, 1700, 640                                   # the side window: street lights stream past
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(wx0, wy0, wx1, wy1), 40, 40))
    g(c, wx0, wy0, wx1, wy1, '#141838', '#3A2E6E')
    for i in range(8):
        x = wx1 + 300 - ((t * 900 + i * 260) % 1500); glow(c, x, wy0 + 120, 90, '#FFC060', 160); c.drawRect(skia.Rect(x - 4, wy0 + 120, x + 4, wy1), fp('#1A1E40'))
        g(c, x - 140, wy1 - 120 - (i * 37) % 80, x - 20, wy1, '#1E2350', '#141838')
    glow(c, wx0 + 100, wy0 + 300, 300, '#3C6BFF', int(70 * (math.sin(t * 14) > 0)))
    c.restore(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(wx0, wy0, wx1, wy1), 40, 40), kit.ink(22, '#0A0D22'))
    g(c, 200, 640, 1800, H + 20, '#22284E', '#141838', r=40)                   # the back seat
    sit_char(c, 640, 900, 1.0, KUR, hat=True, rim='#FFC060', face=.9, pupil=1.0, eyes='half', mouth='flat', arms=('down', 'down'))
    g(c, 0, 0, 260, H, '#0A0D22', '#060818')                                   # the seat pillar (front)
    dtag(c, t, K('n027', 'September'), 'SEPT 2022')
    if t >= K('n027', 'protection', -.2): WG.tag(c, 'POLICE PROTECTION', 1240, 760, ku(t, K('n027', 'protection', -.2), .4), rot=-3, size=40)

# n028-n029 the budget hotel room; n030 the detective
T28 = K('n028', dt=-.1)
def _hotel_kur(k, t, look=.2):
    contact(k, 980, 845, 120); kit.draw_char(k, 980, 845, .6, KUR, hat=True, rim='#FFD58A', face=look, pupil=look, eyes='half', mouth='flat', arms=('down', 'down'))
@shot('E1 hotel room', T28, trans='through', beats=(T28,) + B('n028', 'budget', 'Bicester', 'bed', 'TV'))
def e1_hotel(c, t):
    cam = cam_lerp(t, [(T28, dict(x=60, y=-20, zoom=1.08)), (L1('n028') + .2, dict(x=0, y=0, zoom=1.0))])
    drop = ku(t, K('n028', 'budget', -.1), .5)
    def act(k):
        _hotel_kur(k, t, -.3)
        bx, by = 1180, 560 + 140 * drop; k.save(); k.translate(bx, by); g(k, -90, -50, 90, 50, '#2A2F4A', '#14182E', r=14); rrect(k, -30, -70, 30, -46, 10, kit.ink(6, '#14182E')); k.restore()
    HOTEL.frame(c, t, cam, actors=act, lives={'tv': lambda k, tt: stick(k, tt, led=False)})
    if t >= K('n028', 'Bicester'): WG.tag(c, 'BICESTER, ENGLAND', 960, 120, ku(t, K('n028', 'Bicester'), .4), rot=-2, size=42)
    if t >= K('n028', 'bed'): WG.tag(c, 'ONE BED', 1180, 930, ku(t, K('n028', 'bed'), .3), rot=3, size=40)
    if t >= K('n028', 'TV'): WG.tag(c, 'ONE TV', 300, 300, ku(t, K('n028', 'TV'), .3), rot=-5, size=40)
T29 = K('n029', dt=-.1)
@shot('E1 hotel rules', T29, trans='cut', beats=(T29,) + B('n029', 'laptop', 'bail', 'police'))
def e1_rules(c, t):
    cam = cam_lerp(t, [(T29, dict(x=-260, y=0, zoom=1.15)), (L1('n029') + .2, dict(x=260, y=-20, zoom=1.15))])
    HOTEL.frame(c, t, cam, actors=lambda k: _hotel_kur(k, t, .4), lives={'tv': lambda k, tt: stick(k, tt, led=False)})
    for w, s, x, y, r in (('laptop', 'NO LAPTOP', 330, 640, -4), ('bail', 'ON BAIL', 960, 260, 3), ('police', 'POLICE PROTECTION', 1520, 360, -3)):
        if t >= K('n029', w, -.1):
            sx, sy = to_screen(x, y, cam, .45); WG.tag(c, s, sx, sy, ku(t, K('n029', w, -.1), .3), rot=r, size=40)
T30 = K('n030', dt=-.1)
@shot('E1 detective tv', T30, trans='cut', beats=(T30,) + B('n030', 'laptop', 'left', 'TV'))
def e1_det(c, t):
    cam = cam_lerp(t, [(T30, dict(x=200, y=0, zoom=1.0)), (K('n030', 'TV'), dict(x=100, y=10, zoom=1.1)), (L1('n030') + .3, dict(x=80, y=10, zoom=1.14))])
    def act(k):
        contact(k, 1600, 990, 90)
        emo = dict(EMO['suspicious']); emo.pop('arms', None); emo.pop('mouth', None)
        kit.draw_char(k, 1600, 990, .9, DET, hat=True, light=-1, rim=RIM_WARM, arms=('point', 'hold'), mouth=talking(t, ['n030']) or 'smirk', **emo)
    HOTEL.frame(c, t, cam, actors=act, lives={'tv': lambda k, tt: (stick(k, tt), glow(k, 470, 560, 120, '#BFE4FF', int(120 * ku(t, K('n030', 'TV', -.3), .3))))})
    typed(c, 'THEY LEFT HIM A TV.', t, K('n030', 'left', -.1), .8, y=150, size=64, gold_words=('TV.',))
