"""Places batch 3 for the GTA 6 hacker video (flat-vector 2.5D, CLAUDE.md 3d / 3f). Company marks are rough 2D versions in the
companies' own colours (rule 3b; values + sources in sources.md). MEASUREMENTS in each docstring (SCALE_REFERENCE.md: s=1 -> 3.3 px/cm).

SHOP     - UK high-street mobile shop at dusk (n013-n014). Checklist: 3-storey brick terrace above, a shop fascia with the EE mark (yellow
           letters on teal), full glass front with phone posters + display tables, glass door, a SIM-deal poster, neighbouring cafe with an
           awning + a closed shutter, pavement + kerb, a bin, a bus-stop sign. 1.48 px/cm: a person on the pavement y=900 is s=.45.
SERVER   - data-centre aisle (n014-n015). Checklist: two rows of black racks converging to the far wall, blinking blue / green LEDs, perforated
           raised-floor tiles, yellow cable trays + bundles overhead, cold blue strip lights, a fire-suppression sign, an exit door at the end.
           Rack 2.0 m; a person at floor y gets s = .45 * (y - 520) / 250 (y=1000 -> s~.86). live: rack_alert(c, t, u) turns one rack red.
UBER     - Uber's San Francisco office at night (n031-n036). Checklist: open plan, a black feature wall with the white Uber wordmark, rows
           of white desks with monitors (live: uber_screens(c, t, off)), task chairs, plants, big windows with the SF skyline (Transamerica
           pyramid, Salesforce Tower, the Bay Bridge lights). 2.3 px/cm at the desk row y=860: a person there is s=.7.
STUDIO   - Rockstar's game studio at night (n037-n042, n049). Checklist: rows of desks with two monitors each (live: studio_screens),
           concept-art frames (palm trees, a neon city - generic, NOT game art), a glass meeting-room door with the rough yellow R* mark,
           desk lamps, headphones, a whiteboard, empty chairs (night). 2.3 px/cm at y=860 (s=.7)."""
import math, random, skia
from hk_lib import *                                             # noqa: F401,F403
from hk_places2 import BRICK, sit_char                           # noqa: F401
from hk_props import FG                                          # the locked rough Rockstar mark (GTA 6 video)
EE_TEAL, EE_YEL = '#0E7C7B', '#F2C230'        # third-party values (no official EE palette found) - sources.md
UBER_BLK = '#000000'                          # Uber brand black (Uber 2018 brand document)

def ee_mark(c, x, y, h, bg=True):
    """rough EE mark: two bold yellow E letters (blocky) on teal. h = mark height."""
    if bg: rrect(c, x - h * 1.1, y - h * .7, x + h * 1.1, y + h * .7, h * .12, fp(EE_TEAL))
    for k in (-1, 1):
        cx_ = x + k * h * .42; w_, t_ = h * .62, h * .17
        c.drawRect(skia.Rect(cx_ - w_ / 2, y - h / 2, cx_ - w_ / 2 + t_, y + h / 2), fp(EE_YEL))
        for yy in (-h / 2, -t_ / 2, h / 2 - t_): c.drawRect(skia.Rect(cx_ - w_ / 2, y + yy, cx_ + w_ / 2 - (h * .08 if yy == -t_ / 2 else 0), y + yy + t_), fp(EE_YEL))
def uber_mark(c, x, y, h, colr='#FFFFFF'):
    """rough Uber wordmark: the word 'Uber' in a bold geometric sans."""
    text(c, 'Uber', x, y + h * .36, h, colr, F_LABEL, 'center')

# ================================================================== SHOP
def _shop_sky(c):
    g(c, -OX, -OY, LW - OX, LH - OY, '#2A2E6A', '#5A4A8A')
    rnd = random.Random(2)
    for _ in range(40): c.drawCircle(rnd.uniform(-OX, LW - OX), rnd.uniform(-OY, 200), 1.4, fp('#FFFFFF', 120))
def _shop_build(c):
    # brick terrace above (3 storeys) across the whole width
    g(c, -OX, -OY + 40, LW - OX, 430, *BRICK)
    for yy in range(-OY + 50, 430, 14): c.drawLine(-OX, yy, LW - OX, yy, kit.ink(1, '#5E2B1E', 60))
    for x in range(-OX + 60, LW - OX, 260):
        for y in (40, 230):
            g(c, x, y, x + 120, y + 150, '#D9D6CE', '#B9B5AA'); on = (x // 260 + y) % 3 == 0
            g(c, x + 8, y + 8, x + 112, y + 142, '#FFD58A' if on else '#22285A', '#E8A85A' if on else '#161A40')
            c.drawRect(skia.Rect(x + 8, y + 72, x + 112, y + 78), fp('#ECEEF2'))
    c.drawRect(skia.Rect(-OX, -OY + 30, LW - OX, -OY + 44), fp('#D9D6CE'))
    # neighbour left: cafe with striped awning; neighbour right: closed shutter
    g(c, -OX, 430, 420, 900, '#3A2E2A', '#2A201C'); g(c, -OX + 40, 520, 380, 880, '#FFD58A', '#E8A85A'); glow(c, 160, 700, 260, '#FFC060', 70)
    for tx in (0, 220):                                                                  # cafe tables + chairs + pendant lamps inside
        g(c, tx - 40, 770, tx + 60, 782, '#6A4426', '#4E321C'); c.drawRect(skia.Rect(tx + 6, 782, tx + 14, 860), fp('#4E321C'))   # round cafe table
        g(c, tx - 16, 856, tx + 36, 864, '#4E321C', '#3A2414'); c.drawCircle(tx + 10, 762, 9, fp('#F4F1E8')); c.drawCircle(tx + 10, 762, 5, fp('#6A4426'))   # base + a cup
        c.drawLine(tx + 10, 520, tx + 10, 600, kit.ink(2, '#3A2414')); c.drawCircle(tx + 10, 608, 14, fp('#FFE9B8')); glow(c, tx + 10, 610, 70, '#FFD58A', 90)
    g(c, 260, 560, 360, 640, '#2A201C', '#1E1714', r=4); text(c, 'OPEN', 310, 610, 22, '#FFC060', F_TITLE, 'center')
    for k in range(9): c.drawPath(path([(-OX + k * 75, 470), (-OX + k * 75 + 75, 470), (-OX + k * 75 + 75, 540), (-OX + k * 75, 540)]), fp('#C8102E' if k % 2 else '#F4F1E8'))
    g(c, -OX, 430, 420, 472, '#2A201C', '#1E1714'); text(c, 'CAFE', 100, 462, 30, '#F4E4C8', F_TITLE, 'center')
    g(c, 1560, 430, LW - OX, 900, '#5A5F70', '#3E4252')
    for yy in range(500, 900, 14): c.drawLine(1590, yy, LW - OX - 30, yy, kit.ink(2, '#6E7486'))
    g(c, 1560, 430, LW - OX, 480, '#2C3046', '#1C1F30')
    # THE PHONE SHOP: fascia with the EE mark, glass front, posters, display tables, door
    shadow(c, 420, 430, 1560, 470, 120, 10)
    g(c, 420, 430, 1560, 510, EE_TEAL, '#0A5E5D'); ee_mark(c, 560, 470, 56, bg=False); text(c, 'Shop', 1460, 486, 40, '#FFFFFF', F_LABEL, 'right')
    g(c, 440, 520, 1540, 900, '#BFE4FF', '#7FA6C9'); glow(c, 990, 700, 520, '#FFFFFF', 90)
    g(c, 440, 520, 1540, 560, '#F4F7FA', '#DDE6EE')                                     # ceiling lights inside
    for x in range(480, 1540, 140): c.drawRect(skia.Rect(x, 552, x + 90, 558), fp('#FFFFFF'))
    for (x0, lbl) in ((570, 'SIM ONLY'), (1300, '5G')):                                 # posters in the window
        shadow(c, x0 + 4, 584, x0 + 214, 824, 80, 8); g(c, x0, 580, x0 + 210, 820, EE_TEAL, '#0A5E5D')
        text(c, lbl, x0 + 105, 660, 36, EE_YEL, F_TITLE, 'center'); c.drawRect(skia.Rect(x0 + 75, 690, x0 + 135, 790), fp('#1A1C24'))   # a phone on the poster
        c.drawRect(skia.Rect(x0 + 81, 698, x0 + 129, 780), fp('#7FD0CC'))
    for x0 in (830, 1050):                                                               # display tables with phones on stands (15 cm = 22 px)
        g(c, x0, 780, x0 + 210, 800, '#F4F4F4', '#DADADA'); g(c, x0 + 18, 800, x0 + 192, 880, '#E2E2E2', '#C2C2C2'); contact(c, x0 + 105, 884, 115, 60)
        for k in range(4): g(c, x0 + 26 + k * 44, 756, x0 + 34 + k * 44, 780, '#1A1C24', '#0E0F14', r=2)
    for x in (440, 560, 800, 1280, 1540): c.drawRect(skia.Rect(x - 5, 520, x + 5, 900), fp('#2C3046'))          # mullions
    g(c, 460, 590, 556, 900, '#9FC8E8', '#6F98BA'); c.drawRect(skia.Rect(540, 720, 546, 780), fp('#C9CED6')); text(c, 'PUSH', 508, 760, 16, '#2C3046', F_LABEL, 'center')    # glass door (2.1 m = 311 px)
    c.drawLine(840, 540, 930, 880, kit.ink(10, '#FFFFFF', 50))
def _shop_fore(c):
    g(c, -OX, 900, LW - OX, 990, '#8A8E9E', '#6E7284')
    for x in range(-OX, LW - OX, 110): c.drawLine(x, 900, x - 30, 990, kit.ink(1.5, '#5E6272', 120))
    g(c, -OX, 990, LW - OX, 1004, '#B4B8C6', '#8E92A2'); g(c, -OX, 1004, LW - OX, LH - OY, '#3A3D4C', '#24262F')
    g(c, 1700, 560, 1712, 1000, '#3A3F55', '#242838'); rrect(c, 1660, 560, 1752, 640, 40, fp('#C8102E')); text(c, 'BUS', 1706, 612, 30, '#FFFFFF', F_TITLE, 'center')
    contact(c, 1706, 1000, 30); g(c, 300, 930, 350, 1000, '#2E3036', '#1A1B20', r=6); contact(c, 325, 1000, 34)       # litter bin
SHOP = Set25('shop', [('sky', .3, _shop_sky), ('build', .8, _shop_build), ('fore', 1.0, _shop_fore)], actors_after='fore', subject=(990, 640))

# ================================================================== SERVER
SVP = (960, 520)
def _srv_back(c):
    g(c, -OX, -OY, LW - OX, LH - OY, '#0E1430', '#0B1230')
    ex0, ey0, ex1, ey1 = 820, 400, 1100, 600                                             # far wall
    def quad(pts, a, b, y0, y1): c.drawPath(path(pts), sp(linear(0, y0, 0, y1, [col(a), col(b)])))
    quad([(-OX, LH - OY), (ex0, ey1), (ex1, ey1), (LW - OX, LH - OY)], '#2A3352', '#3A4670', ey1, LH - OY)     # raised floor
    for k in range(1, 12):                                                               # floor tile grid (perspective)
        u = k / 12; y = ey1 + (LH - OY - ey1) * u * u
        xl = ex0 + (-OX - ex0) * u * u; xr = ex1 + (LW - OX - ex1) * u * u; c.drawLine(xl, y, xr, y, kit.ink(1.5, '#4A5888', 140))
    for k in range(-6, 7):
        c.drawLine(960 + k * 22, ey1, 960 + k * 260, LH - OY, kit.ink(1.5, '#4A5888', 140))
    quad([(-OX, -OY), (ex0, ey0), (ex1, ey0), (LW - OX, -OY)], '#141A38', '#1E2648', -OY, ey0)                # ceiling
    g(c, ex0, ey0, ex1, ey1, '#1E2648', '#161C3A'); g(c, 920, 470, 1000, 600, '#3A4670', '#2A3352')           # far wall + exit door
    g(c, 930, 448, 990, 466, '#1E8A4A', '#146A38', r=2)
    for side in (-1, 1):                                                                 # two rows of racks
        for k in range(7):
            u0, u1 = (k / 7) ** 1.6, ((k + 1) / 7) ** 1.6
            def at(u, yy):                                                               # interpolate from far wall edge to frame edge
                xe = ex0 if side < 0 else ex1; xo = -OX - 200 if side < 0 else LW - OX + 200
                ye = ey0 + (yy - ey0) * 1.0; return (xe + (xo - xe) * u, ey0 - 20 + (yy) * 0 + (( -OY - 60) - (ey0 - 20)) * u if yy == 0 else ey1 + (LH - OY + 40 - ey1) * u)
            (xa, ta), (xb, tb) = at(u0, 0), at(u1, 0); (_, ba), (_, bb) = at(u0, 1), at(u1, 1)
            c.drawPath(path([(xa, ta), (xb, tb), (xb, bb), (xa, ba)]), sp(linear(0, min(ta, tb), 0, max(ba, bb), [col('#1A1E2C'), col('#0E1018')])))
            c.drawPath(path([(xa, ta), (xb, tb), (xb, bb), (xa, ba)]), kit.ink(2, '#2A3042'))
            rnd = random.Random(k * 13 + side)
            for r_ in range(10):                                                         # LED rows
                fy = .12 + r_ * .08
                for j in range(4):
                    fx = .2 + j * .18; xx = xa + (xb - xa) * fx; yy = (ta + (tb - ta) * fx) + ((ba + (bb - ba) * fx) - (ta + (tb - ta) * fx)) * fy
                    if rnd.random() < .7: c.drawCircle(xx, yy, 1.5 + 4 * u0, fp('#4FA8FF' if rnd.random() < .75 else '#5AD07A', 230))
    for k in range(4):                                                                   # yellow cable trays overhead
        u = (k + 1) / 5; y = ey0 - 10 - (ey0 + OY) * u * .7
        xl, xr = ex0 + (-OX - ex0) * u * .5, ex1 + (LW - OX - ex1) * u * .5
        c.drawLine(xl, y, xr, y, kit.ink(6 + 10 * u, '#C9A93A', 200))
        for xx in (xl + 40, (xl + xr) / 2, xr - 40): c.drawLine(xx, y, xx, -OY, kit.ink(2 + 2 * u, '#5A6070'))   # hanger rods to the ceiling
    for k in range(5):                                                                   # strip lights
        u = (k + 1) / 6; y = ey0 - (ey0 + OY) * u * .9; w_ = 60 + 400 * u
        c.drawRect(skia.Rect(960 - w_ / 2, y, 960 + w_ / 2, y + 4 + 6 * u), fp('#BFE4FF')); glow(c, 960, y, w_ * .6, '#8FC8FF', 40)
    text(c, 'FIRE SUPPRESSION ZONE', 960, 392, 16, '#E8EEF8', F_LABEL, 'center')
SERVER = Set25('server', [('back', .8, _srv_back)], actors_after='back', subject=SVP)
def rack_alert(c, t, u=1.0):
    """back layer: two right-hand racks (4th-5th from the far wall) flood red + blink (the network is breached). Same geometry as _srv_back."""
    if u <= 0: return
    on = (math.sin(t * 10) > 0); ex1, ey0, ey1 = 1100, 400, 600
    def at(v, top): return (ex1 + (LW - OX + 200 - ex1) * v, (ey0 - 20) + ((-OY - 60) - (ey0 - 20)) * v if top else ey1 + (LH - OY + 40 - ey1) * v)
    v0, v1 = (4 / 7) ** 1.6, (6 / 7) ** 1.6; (xa, ta), (xb, tb), (_, ba), (_, bb) = at(v0, 1), at(v1, 1), at(v0, 0), at(v1, 0)   # two racks, fully in frame
    c.drawPath(path([(xa, ta), (xb, tb), (xb, bb), (xa, ba)]), fp('#C8102E', int((110 if on else 60) * u)))
    glow(c, (xa + xb) / 2, (ta + ba) / 2, 520, '#FF3A3A', int(60 * u))

# ================================================================== UBER (SF office, night)
UBER_DESKS = [(x, 700) for x in (380, 900, 1420)]
def _uber_back(c):
    g(c, -OX, -OY, LW - OX, 640, '#0B1230', '#3A2E6E')                                  # window: SF night sky
    rnd = random.Random(5)
    for x in range(-OX, LW - OX, 70):                                                  # skyline blocks with lit windows
        h = rnd.uniform(120, 300); g(c, x, 640 - h, x + 62, 640, '#1A1E44', '#121530')
        for yy in range(int(640 - h) + 12, 630, 18):
            for xx in range(x + 8, x + 56, 14):
                if rnd.random() < .35: c.drawRect(skia.Rect(xx, yy, xx + 7, yy + 8), fp('#FFC060', 200))
    c.drawPath(path([(1210, 640), (1250, 200), (1290, 640)]), fp('#2A2E5A'))           # Transamerica pyramid
    c.drawLine(1250, 200, 1250, 170, kit.ink(3, '#FFC060'))
    rrect(c, 780, 180, 860, 640, 40, fp('#24285A'))                                    # Salesforce Tower (rounded top)
    for k in range(12): c.drawCircle(-OX + 100 + k * 60, 560 - 40 * math.sin(k / 11 * math.pi), 3, fp('#FFE9B8'))   # Bay Bridge lights
    for x in range(-OX, LW - OX, 300): c.drawRect(skia.Rect(x, -OY, x + 14, 660), fp('#2A2F44'))   # window mullions
    c.drawRect(skia.Rect(-OX, 640, LW - OX, 660), fp('#2A2F44'))
    # black feature wall (right) with the white Uber wordmark
    g(c, 1460, -OY, LW - OX, 900, '#111111', UBER_BLK)   # wordmark drawn live (uber_wall_mark): fades instead of being cut
    g(c, -OX, 660, LW - OX, LH - OY, '#4A4E5E', '#33364A')                              # floor
    # plants
    for px in (70, 1800):
        g(c, px - 40, 790, px + 40, 880, '#E4E2DA', '#BDB9AE', r=8); contact(c, px, 882, 50)
        for k in range(7): c.drawOval(skia.Rect(px - 70 + k * 18, 640 + (k % 3) * 30, px - 30 + k * 18, 800), fp('#2F6A44' if k % 2 else '#3E8A56'))
def _uber_desks(c):
    for (x, y) in UBER_DESKS:                                                            # white bench desks, 75 cm = 172 px at 2.3 px/cm
        shadow(c, x - 220, y + 170, x + 220, y + 190, 90, 10)
        g(c, x - 230, y, x + 230, y + 22, '#F6F6F4', '#DCDCD8'); g(c, x - 222, y + 22, x - 210, y + 172, '#BFC2CA', '#9EA2AA'); g(c, x + 210, y + 22, x + 222, y + 172, '#BFC2CA', '#9EA2AA')
        for k in (-1, 1):
            mx = x + k * 105; g(c, mx - 90, y - 130, mx + 90, y - 22, '#15161E', '#0B0C12', r=5); g(c, mx - 6, y - 22, mx + 6, y, '#2A2C36', '#1A1B22')
def uber_wall_mark(c, t=0):
    a = edge_alpha(c, 1580, 300, 1820, 420)
    if a > 0: c.saveLayerAlpha(None, int(255 * a)); uber_mark(c, 1700, 360, 130); c.restore()
UBER = Set25('uber', [('back', .6, _uber_back), ('desks', .85, _uber_desks)], actors_after='desks', subject=(960, 600)); UBER.always = {'back': uber_wall_mark}
def uber_screens(c, t, off=0.0):
    """desks layer: the chat on every monitor; off 0..1 = all screens go dark one after another (Uber shuts its chat down)."""
    for i, (x, y) in enumerate(UBER_DESKS):
        for j, k in enumerate((-1, 1)):
            mx = x + k * 105; dark = off * 6 > i * 2 + j
            if dark: g(c, mx - 84, y - 124, mx + 84, y - 28, '#0B0E1E', '#070912'); continue
            g(c, mx - 84, y - 124, mx + 84, y - 28, '#F4F6FA', '#E2E6EE'); c.drawRect(skia.Rect(mx - 84, y - 124, mx - 52, y - 28), fp('#2A2D3A'))
            rnd = random.Random(i * 10 + j + int(t * 2))
            for r_ in range(5): c.drawRect(skia.Rect(mx - 46, y - 116 + r_ * 17, mx - 46 + rnd.uniform(40, 120), y - 108 + r_ * 17), fp('#5A6070', 200))

# ================================================================== STUDIO (Rockstar, night)
STUDIO_DESKS = [(x, 720) for x in (300, 820, 1340)]
def _studio_back(c):
    g(c, -OX, -OY, LW - OX, 700, '#2E3770', '#262E60'); g(c, -OX, 700, LW - OX, LH - OY, '#3A3456', '#262238')
    for x in range(-OX, LW - OX, 80): c.drawLine(x, 700, x - 50, LH - OY, kit.ink(1, '#2C2746', 90))
    arts = [(60, 160, 360, 360, 'palm'), (440, 180, 700, 340, 'neon'), (1080, 160, 1380, 360, 'car')]
    for (x0, y0, x1, y1, kind) in arts:                                                   # concept-art frames (generic, not game art)
        shadow(c, x0 + 6, y0 + 8, x1 + 6, y1 + 8, 110, 10); g(c, x0 - 10, y0 - 10, x1 + 10, y1 + 10, '#15161E', '#0B0C12')
        g(c, x0, y0, x1, y1, '#FF8A5A' if kind == 'palm' else '#3A2E6E', '#C8506E' if kind == 'palm' else '#0B1230')
        if kind == 'palm':
            c.drawCircle((x0 + x1) / 2, y1 - 60, 50, fp('#FFD58A'))
            for k in (0, 1):
                bx = x0 + 70 + k * 160; c.drawLine(bx, y1, bx + 14, y0 + 60, kit.ink(8, '#2A1A2E'))
                for a in range(5): c.drawLine(bx + 14, y0 + 60, bx + 14 + 60 * math.cos(a * 1.25), y0 + 60 + 30 * math.sin(a * 1.25) + 10, kit.ink(6, '#2A1A2E'))
        elif kind == 'neon':
            for k in range(6): g(c, x0 + 10 + k * 42, y1 - 40 - (k * 37 % 90), x0 + 46 + k * 42, y1, '#1A1E44', '#121530')
            c.drawLine(x0 + 10, y1 - 8, x1 - 10, y1 - 8, kit.ink(4, '#FF4FA8')); c.drawLine(x0 + 30, y0 + 40, x0 + 140, y0 + 40, kit.ink(4, '#4FE0FF'))
        else:
            c.drawPath(path([(x0 + 40, y1 - 40), (x0 + 80, y1 - 90), (x1 - 90, y1 - 90), (x1 - 40, y1 - 50), (x1 - 40, y1 - 40)]), fp('#C8102E'))
            for wx in (x0 + 90, x1 - 90): c.drawCircle(wx, y1 - 38, 18, fp('#111111'))
    # glass meeting-room door with the rough Rockstar mark (right)
    g(c, 1520, 120, 1900, 700, '#3A4670', '#2A3352'); g(c, 1560, 160, 1860, 700, '#8FB8E0', '#5A7AA8')
    c.drawRect(skia.Rect(1708, 160, 1712, 700), fp('#2A3352')); FG.rockstar_logo(c, 1640, 300, .75); c.drawLine(1580, 200, 1640, 640, kit.ink(8, '#FFFFFF', 50))
    g(c, 1830, 400, 1840, 470, '#C9CED6', '#9AA0AE')                                     # door handle
    g(c, 760, 190, 1000, 340, '#F4F5F8', '#DADDE4'); c.drawRect(skia.Rect(760, 190, 1000, 340), kit.ink(4, '#9AA0AE'))   # whiteboard
    for k in range(3): c.drawLine(790, 230 + k * 30, 790 + 120 + k * 30, 230 + k * 30, kit.ink(3, '#2A5BD7', 170))
def _studio_desks(c):
    for (x, y) in STUDIO_DESKS:                                                            # dark desks with two monitors each, a lamp, headphones
        shadow(c, x - 220, y + 170, x + 220, y + 190, 100, 10)
        g(c, x - 230, y, x + 230, y + 22, '#3A3446', '#26222F'); g(c, x - 222, y + 22, x - 210, y + 172, '#26222F', '#15131A'); g(c, x + 210, y + 22, x + 222, y + 172, '#26222F', '#15131A')
        for k in (-1, 1):
            mx = x + k * 105; g(c, mx - 92, y - 132, mx + 92, y - 22, '#15161E', '#0B0C12', r=5); g(c, mx - 6, y - 22, mx + 6, y, '#2A2C36', '#1A1B22')
        g(c, x + 206, y - 6, x + 228, y, '#2A2C36', '#1A1B22', r=2); c.drawLine(x + 217, y - 4, x + 214, y - 96, kit.ink(4, '#2A2C36'))   # desk lamp at the desk's right end
        c.drawPath(path([(x + 198, y - 92), (x + 230, y - 104), (x + 236, y - 92), (x + 206, y - 82)]), fp('#2A2C36')); glow(c, x + 216, y - 60, 90, '#FFC060', 70)
        c.drawArc(skia.Rect(x - 226, y - 44, x - 186, y - 4), 180, 180, False, kit.ink(5, '#111111'))                       # headphones lying on the desk
        for hx_ in (x - 226, x - 186): rrect(c, hx_ - 7, y - 26, hx_ + 7, y - 2, 5, fp('#111111'))
STUDIO = Set25('studio', [('back', .6, _studio_back), ('desks', .85, _studio_desks)], actors_after='desks', subject=(960, 600))
def studio_screens(c, t, kind='work', msg_u=0.0):
    """desks layer: 'work' = engine / code / level views; 'msg' = the hacker's message box pops onto every screen (msg_u 0..1)."""
    for i, (x, y) in enumerate(STUDIO_DESKS):
        for j, k in enumerate((-1, 1)):
            mx = x + k * 105; x0, y0, x1, y1 = mx - 86, y - 126, mx + 86, y - 28
            g(c, x0, y0, x1, y1, '#101A36', '#0B1230')
            if j == 0:
                c.drawPath(path([(x0 + 10, y1 - 10), (x0 + 60, y0 + 40), (x0 + 110, y1 - 30), (x1 - 10, y0 + 30), (x1 - 10, y1 - 10)]), fp('#2A5B8A'))   # level wireframe
            else:
                rnd = random.Random(i * 5 + int(t * 2))
                for r_ in range(6): c.drawRect(skia.Rect(x0 + 10, y0 + 10 + r_ * 14, x0 + 10 + rnd.uniform(40, 140), y0 + 16 + r_ * 14), fp('#9FB8F0', 170))
            if kind == 'msg' and msg_u > i * .2:
                a = clamp((msg_u - i * .2) / .2)
                rrect(c, x0 + 14, y0 + 18, x1 - 14, y1 - 18, 6, fp('#FFFFFF', int(240 * a))); c.drawRect(skia.Rect(x0 + 14, y0 + 18, x1 - 14, y0 + 30), fp(RED, int(255 * a)))
                for r_ in range(3): c.drawRect(skia.Rect(x0 + 24, y0 + 38 + r_ * 12, x1 - 40 - r_ * 14, y0 + 44 + r_ * 12), fp('#2A2D3A', int(200 * a)))
