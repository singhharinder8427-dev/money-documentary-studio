"""THE GTA 6 HACKER - the full video (hook S1-S7 here; Exhibits in hk_ch1..hk_ch4.py, verdict in hk_verdict.py; core in hk_core.py). THE DIRTY DOLLAR FILES, brand colours, flat-vector 2.5D, the detective.
Every shot is timed on WORDS (estimate at 155 wpm until the owner's ElevenLabs narration arrives -> timing.json re-times everything).
   python3 hk_video.py check            # draws every shot at many points (code errors only, no files)
   python3 hk_video.py qa               # QA stills: first / middle / last frame of every shot + every 1 s strip -> previews/qa/
   python3 hk_video.py still 3.2 ...    # single stills -> previews/still_<t>.png
   python3 hk_video.py render           # THE VIDEO - only with the owner's OK (needs audio/mix.wav) -> out/gta6_hacker.mp4
   python3 hk_video.py qa1 / qa2 / qa3 / qa4 / qav / qahook   # QA sheet for one part only
Shot plan (watch on mute, CLAUDE.md 4c):
 S1  office wide: the detective at his desk, eyes narrow                       -> muted: a detective is on a case
 S1b top-down desk: case file slides in, CASE FILE No. 002 stamp, opens: GTA VI box photo, $3.79B counter ON the photo, TAKE-TWO tag
 S2  Woolwich Crown Court: doors open, the hacker walks out, press flashes; date tag NOV 23, 2026; name tag ARION KURTAJ
 S3  the sentence paper: 7 YEARS stamp, then RELEASED stamp; the judge's hand puts the pen down   -> muted: 7 years, but released
 S4  2022 forum thread on a screen: 90 video tiles fill the page, '90 VIDEOS', GTA VI mark; date tag SEPT 2022
 S5  hotel room at night (reverse angle from the TV): the hacker on the bed with a keyboard; camera to the streaming stick in the TV,
     the detective's magnifier swings over it; tag TV STREAMING STICK
 S6  evidence board close-up: Rockstar's cost sheet pinned, the total types to $5,000,000 (orange = a loss), tag ROCKSTAR SAYS
 S7  pull back: the detective at the board pins the hotel photo, red string to a gold '?'"""
import sys
from hk_core import *                                            # noqa: F401,F403
from hk_core import _START                                       # noqa: F401
from hk_places import COURT, HOTEL, court_doors, press, stick, forum, STICK
from hk_props import case_folder, game_photo, court_paper, judge_hand, cost_sheet, keyboard, board_extra, FG

# S1: office wide (0 -> 1.0 s)
T_S1B = max(.9, K('n001', 'days', -.05))
@shot('S1 office', 0.0, beats=(0.0, .45))
def s1(c, t):
    cam = cam_lerp(t, [(0, dict(x=-40, y=-10, zoom=1.0)), (1.2, dict(x=20, y=10, zoom=1.12))])
    def act(c):
        c.drawOval(skia.Rect(870, 1000, 1050, 1028), fp('#000000', 110, blur=8))
        kit.draw_char(c, 960, 1015, 1.0, DET, hat=True, light=-1, rim=RIM_WARM, arms=('count', 'hold'), mouth=talking(t, ['n001']) or 'flat',
                      **{k: v for k, v in EMO['suspicious'].items() if k not in ('arms', 'mouth')})
    OF.frame(c, t, cam, actors=act)

# S1b + S1c: top-down desk - the case file (T_S1B -> n002); S1c = the camera dives onto the counter when it lands (new framing every 1.5 s, QA A9)
T_S1C = K('n001', 'billion', -.2)
def case_desk(c, t, zoom, cx=960, cy=540):
    tt = t - T_S1B; desk_top(c, t)
    t_open = K('n001', 'made', .05); t_tag = K('n001', 'billion', .0)
    c.save(); c.translate(960, 540); c.scale(zoom, zoom); c.translate(-cx, -cy)
    slide = ease(clamp(tt / .35)); fx = 960 + 700 * (1 - slide)
    def inner(k, w, h):
        r_ = game_photo(k, w * .32, h * .5, w * .44, rot=-4)
        v = 3.79e9 * ease_out(clamp((t - t_open - .15) / 1.1)) if t > t_open else 0
        WG.counter(k, 0, 0, 0, v, 1.0, unit='$', size=70, panel=True, box=(w * .56, h * .3, w * .96, h * .62))
        if t >= t_tag: WG.tag(k, 'TAKE-TWO', w * .76, h * .74, clamp((t - t_tag) / .5), rot=-4, size=30)
        WG.tag(k, 'DAY ONE SALES', w * .76, h * .2, 1.0 if t > t_open + .2 else 0, rot=3, size=28)
    case_folder(c, fx, 540, 1180, rot=-3 * slide, open_k=ease(clamp((t - t_open) / .35)), stamp_t=(tt - .3) if tt > .3 else -1, inner=inner)
    c.restore()
@shot('S1b case file', T_S1B, beats=(lambda: T_S1B, lambda: T_S1B + .3, lambda: K('n001', 'made', -.15), lambda: K('n001', 'made', .2)))
def s1b(c, t): case_desk(c, t, 1 + .06 * ease(clamp((t - T_S1B) / 2.5)))
@shot('S1c counter lands', T_S1C, beats=(lambda: T_S1C, lambda: K('n001', 'billion', .55)))
def s1c(c, t):
    k = ease(clamp((t - K('n001', 'billion', .55)) / .5))                       # dive onto the counter, then pull back to the whole file
    case_desk(c, t, 1.06 + .5 * (1 - k), 960 + 230 * (1 - k), 540 - 60 * (1 - k))

# S2: the court (n002)
T_S2 = K('n002', dt=-.1)
@shot('S2 court', T_S2, trans='whip', beats=(lambda: T_S2, lambda: K('n002', 'leaked', -.1), lambda: K('n002', 'walked'), lambda: K('n002', 'court')))
def s2(c, t):
    t_open = K('n002', 'leaked', -.2); t_walk = K('n002', 'walked', -.3); t_end = L1('n002') + .4
    cam = cam_lerp(t, [(T_S2, dict(x=0, y=100, zoom=2.0)), (t_walk, dict(x=0, y=100, zoom=2.05)), (t_end, dict(x=0, y=95, zoom=1.85))])
    k_open = ease(clamp((t - t_open) / .5)); wk = clamp((t - t_walk) / 1.6)
    fy, s_ = 760 + 40 * wk, .2 + .05 * wk
    def act(c):
        if t < t_open + .2: return
        a = clamp((t - t_open - .2) / .25); c.saveLayerAlpha(None, int(255 * a)); contact(c, 960, fy, 22 + 6 * wk)
        kit.draw_char(c, 960, fy, s_, KUR, hat=True, rim=RIM_WARM, legs=walk_legs(t - t_walk) if wk > 0 and wk < 1 else None,
                      eyes='dot', mouth='flat', brow=-.1, face=.15 * math.sin(t * 2), pupil=.5 * math.sin(t * 2.5)); c.restore()
    COURT.frame(c, t, cam, lives={'building': lambda k, tt: court_doors(k, tt, k_open), 'fore': lambda k, tt: press(k, tt, (K('n002', 'walked'), K('n002', 'court', -.1)))}, actors=act)
    dtag(c, t, T_S2 + .1, 'NOV 23, 2026', K('n002', 'walked', -.4))
    name_tag(c, t, K('n002', 'walked', -.2), 'ARION KURTAJ', 'GTA 6 HACKER, 21')

# S3: the sentence paper (n003)
T_S3 = K('n003', dt=-.12)
@shot('S3 sentence', T_S3, beats=(lambda: T_S3, lambda: K('n003', 'seven'), lambda: K('n003', 'same', -.1), lambda: K('n003', 'day', .25)))
def s3(c, t):
    g(c, 0, 0, W, H, '#4A2C18', '#2E1A0E')                                   # the judge's bench (dark wood)
    for k in range(30): c.drawLine(0, k * 38, W, k * 38 + 12, kit.ink(2, '#3A2212', 80))
    glow(c, 900, 400, 800, '#FFD58A', 40)
    z = 1.0 + .08 * ease(clamp((t - T_S3) / 2.6)); c.save(); c.translate(960, 520); c.scale(z, z); c.translate(-960, -520)
    s7 = t - K('n003', 'seven', -.05); sr = t - K('n003', 'same', -.1)
    court_paper(c, 900, 560, 780, rot=-2, s7=s7 if s7 >= 0 else -1, srel=sr if sr >= 0 else -1)
    pd = ease(clamp((t - K('n003', 'day', .15)) / .4)); judge_hand(c, 1560 - 40 * pd, 930 - 30 * pd, .9, pd)
    c.restore()

# S4: the 2022 forum (n004)
T_S4 = K('n004', dt=-.1)
SCREEN = (190, 130, 1730, 950)
@shot('S4 forum', T_S4, trans='dissolve', beats=(lambda: T_S4, lambda: K('n004', '2022'), lambda: K('n004', 'stole'), lambda: K('n004', 'ninety'), lambda: K('n004', 'most')))
def s4(c, t):
    t_end = L1('n004') + .3
    cam = cam_lerp(t, [(T_S4, dict(zoom=1.03)), (K('n004', 'most'), dict(zoom=1.0)), (t_end, dict(zoom=.82))])
    c.save(); c.translate(960, 540); c.scale(cam['zoom'], cam['zoom']); c.translate(-960, -540)
    g(c, -400, -300, W + 400, H + 300, '#2E3770', '#222A5A')                  # the hotel wall around the TV (revealed on the pull-back)
    for x in range(-400, W + 400, 60): c.drawRect(skia.Rect(x, -300, x + 2, H + 300), fp('#39448A', 70))
    glow(c, 960, 520, 1100, '#BFE4FF', 50)
    g(c, SCREEN[0] - 26, SCREEN[1] - 26, SCREEN[2] + 26, SCREEN[3] + 40, '#16181E', '#0B0C10', r=14)   # TV bezel
    forum(c, SCREEN, t, t0=K('n004', 'stole', -.1), title='GTA 6 footage  -  leaked')
    if t >= K('n004', 'most', -.1):
        k = pop_k2(t, K('n004', 'most', -.1)); c.save(); c.translate(1560, 300); c.scale(k * .4, k * .4); FG.gta6_logo(c, 0, 0, 1.0); c.restore()
    c.restore()
    dtag(c, t, K('n004', '2022', -.1), 'SEPT 2022')

# S5: the hotel room (n005)
T_S5 = K('n005', dt=-.1)
@shot('S5 hotel', T_S5, trans='through', beats=(lambda: T_S5, lambda: K('n005', 'hotel'), lambda: K('n005', 'tv', -.2), lambda: K('n005', 'stick')))
def s5(c, t):
    t_push = K('n005', 'with', -.15); t_mag = K('n005', 'stick', -.35)
    sx_, sy_ = STICK
    cam = cam_lerp(t, [(T_S5, dict(x=40, y=0, zoom=1.0)), (t_push - .1, dict(x=10, y=0, zoom=1.05)), (t_push + .7, dict(x=-(960 - sx_ - 70) / 1.35 + 140, y=(sy_ - 540) / 1.35, zoom=1.95))])   # zoom 2.4 cut Kurtaj at the right edge
    flick = .75 + .25 * math.sin(t * 17) * math.sin(t * 5.3)
    def act(c):
        glow(c, 900, 700, 420, '#BFE4FF', int(70 * flick))
        kit.draw_char(c, 980, 845, .6, KUR, hat=True, rim='#BFE4FF', face=-.55, pupil=-.9, eyes='half', mouth='flat', brow=.05, arms=('hold', 'hold'))
        keyboard(c, 980, 845 - 270 * .6, 150)
    HOTEL.frame(c, t, cam, actors=act, lives={'tv': lambda k, tt: stick(k, tt), 'bed': lambda k, tt: glow(k, 940, 698, 40, '#BFE4FF', 120)})
    if t >= t_mag:                                                           # the detective's magnifier rises from the bottom onto the stick
        k = ease(clamp((t - t_mag) / .45)); lx, ly = to_screen(STICK[0] + 80, STICK[1], cam, 1.35); ly += 700 * (1 - k)
        c.save(); c.translate(lx, ly)
        g(c, -14, 150, 14, 420, '#6A4126', '#3E2414', r=10); c.drawRect(skia.Rect(-18, 140, 18, 160), fp(GOLD))
        c.drawCircle(0, 0, 150, fp('#BFE4FF', 45)); c.drawCircle(0, 0, 150, kit.ink(20, GOLD)); c.drawCircle(-50, -60, 30, fp('#FFFFFF', 80))
        c.restore()
    if t >= K('n005', 'stick', .1): WG.tag(c, 'TV STREAMING STICK', 960, 300, clamp((t - K('n005', 'stick', .1)) / .5), rot=-4, size=36)

# S6 + S7: the evidence board (n006 -> n007), one continuous office shot
T_S6 = K('n006', dt=-.1)
BOARD_CAM = dict(x=-470, y=-190, zoom=2.05)   # was zoom 2.25: the clock and photo were cut by the top edge
@shot('S6 cost sheet', T_S6, trans='whip', beats=(lambda: T_S6, lambda: K('n006', 'cost', -.1), lambda: K('n006', 'million', -.2)))
def s6(c, t): board_shot(c, t)
T_S7 = K('n007', dt=-.1)
@shot('S7 follow the money', T_S7, trans='cut-in', beats=(lambda: T_S7, lambda: K('n007', 'paid'), lambda: K('n007', 'follow'), lambda: K('n007', 'money')))
def s7(c, t): board_shot(c, t)
def board_shot(c, t):
    t_val = K('n006', 'cost', -.1); t_tag = K('n006', 'million', .05)
    cam = cam_lerp(t, [(T_S6, dict(BOARD_CAM)), (T_S7 - .2, dict(x=-430, y=-205, zoom=2.1)), (T_S7 + .7, dict(x=-170, y=-40, zoom=1.35)), (L1('n007') + .8, dict(x=-150, y=-50, zoom=1.42))])
    def act(c):
        if t < T_S7 + .45: return                                         # only once the camera has pulled back (no giant cropped head)
        a = clamp((t - T_S7 - .45) / .3); c.saveLayerAlpha(None, int(255 * a))
        c.drawOval(skia.Rect(890, 1000, 1070, 1028), fp('#000000', 110, blur=8))
        emo = dict(EMO['suspicious'] if t < K('n007', 'follow', -.1) else EMO['case closed']); emo.pop('arms', None); emo.pop('mouth', None)
        kit.draw_char(c, 980, 1015, 1.0, DET, hat=True, light=-1, rim=RIM_WARM, arms=('point', 'hold'), mouth=talking(t, ['n007']) or 'smirk', **emo)
        c.restore()
    def board(k, tt):
        v = 5e6 * ease_out(clamp((t - t_val) / 1.0)) if t > t_val else 0
        k.save(); k.translate(0, 0); cost_sheet(k, 560, 380, 300, rot=3, val=v, tag_u=clamp((t - t_tag) / .5) if t >= t_tag else -1); k.restore()
        OF.pin(k, 560, 222)
        k.save(); k.translate(0, 0); game_photo(k, 240, 250, 140, rot=-5); k.restore(); OF.pin(k, 240, 176)
        board_extra(k, t, K('n007', 'paid', -.3), K('n007', 'follow', -.2), K('n007', 'paid', .15))
    OF.frame(c, t, cam, actors=act, mid_live=board)

import hk_ch1, hk_ch2, hk_ch3, hk_ch4, hk_verdict                # noqa: E402,F401  (they register their shots)
finish()
PARTS = {'qahook': (0, 'n008'), 'qa1': ('n008', 'n031'), 'qa2': ('n031', 'n070'), 'qa3': ('n070', 'n085'), 'qa4': ('n085', 'n111'), 'qav': ('n111', None)}

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd in PARTS:
        a, z = PARTS[cmd]; qa(0 if a == 0 else L0(a) - .3, L0(z) - .3 if z else 1e9, cmd[2:])
    elif cmd == 'check': check(*(float(x) for x in sys.argv[2:4]))
    elif cmd == 'qa': qa()
    elif cmd == 'render': render()
    elif cmd == 'still': still(sys.argv[2:])
