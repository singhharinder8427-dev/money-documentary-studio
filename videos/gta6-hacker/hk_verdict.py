"""THE VERDICT: who really paid? (n111-n120) on the BIG evidence board (hk_ch3), then CASE CLOSED and the end screen."""
from hk_core import *                                            # noqa: F401,F403
from hk_props import case_folder, slam_stamp
from hk_ch2 import B, det
from hk_ch3 import big_board, bcam
import office25d as OF

def vstate(**kw):
    """the board as Exhibit 4 left it: all four exhibits pinned and strung, the empty envelope in the middle."""
    st = dict(hotel=1, forum=1, s12=1, cost=1, s23=1, court=1, court7=1, courtrel=1, s34=1, bills=1, phones=1, cards=1, env=1); st.update(kw); return st
def mag(c, t, x, feet, s, lids, emotion, raise_t):
    arms = ('hold', 'present') if t >= raise_t else ('hold', 'down')
    det(c, t, x, feet, s, lids, emotion, arms=arms)
    if t >= raise_t: kit.magnifier(c, x, feet, s, arms, side=1, angle=-25, skin=DET['skin'])

# n111 the whole board: who really paid?
T111 = K('n111', dt=-.15)
@shot('V who paid', T111, trans='dissolve', beats=(T111,) + B('n111', 'who', 'paid'))
def v_who(c, t):
    big_board(c, t, bcam(t, [(T111, (1600, 800, 1.35)), (L1('n111') + .3, (1600, 900, 1.02))]), vstate(),
              actors=lambda k: mag(k, t, 1580, 1060, .9, ['n111'], 'suspicious', K('n111', 'paid', -.3)))
    typed(c, 'WHO REALLY PAID?', t, K('n111', 'who', -.1), .5, y=72, size=58, gold_words=('PAID?',))

# n112 the ransoms: the empty envelope, crossed out
T112 = K('n112', dt=-.1)
@shot('V ransoms', T112, trans='cut', beats=(T112,) + B('n112', 'ransoms', 'nobody', 'cent'))
def v_ransom(c, t):
    st = vstate(env_x=ku(t, K('n112', 'cent', -.2), .4))
    big_board(c, t, bcam(t, [(T112, (1600, 1000, 1.9)), (L1('n112') + .3, (1600, 1040, 2.2))]), st)
    if t >= K('n112', 'nobody'): WG.tag(c, '$0 IN RANSOMS', 1500, 180, ku(t, K('n112', 'nobody'), .4), rot=4, size=46)

# n113 Rockstar paid: money + staff hours (string from the cost sheet to the R)
T113 = K('n113', dt=-.1)
@shot('V rockstar paid', T113, trans='cut', beats=(T113,) + B('n113', 'Rockstar', 'money', 'hours'))
def v_rockstar(c, t):
    st = vstate(r=pop_k2(t, K('n113', 'Rockstar', -.2)), s_r=ku(t, K('n113', 'Rockstar'), .5))
    big_board(c, t, bcam(t, [(T113, (1500, 560, 1.9)), (K('n113', 'Rockstar', .2), (1350, 760, 1.6)), (L1('n113') + .3, (1300, 800, 1.65))]), st)
    if t >= K('n113', 'money'): WG.tag(c, 'PAID: $5 MILLION', 1450, 160, ku(t, K('n113', 'money'), .4), rot=4, size=42)
    if t >= K('n113', 'hours'): WG.tag(c, '+ THOUSANDS OF HOURS', 1450, 250, ku(t, K('n113', 'hours'), .4), rot=-3, size=40)

# n114 the companies and their customers
T114 = K('n114', dt=-.1)
@shot('V companies paid', T114, trans='cut', beats=(T114,) + B('n114', 'Uber', 'EE', 'Revolut', 'data'))
def v_companies(c, t):
    st = vstate(s_ph=ku(t, K('n114', 'customers', -.1), .5), s_cd=ku(t, K('n114', 'data', -.2), .5))
    big_board(c, t, bcam(t, [(T114, (2200, 600, 1.7)), (K('n114', 'Revolut'), (2450, 820, 1.45)), (L1('n114') + .3, (2500, 860, 1.4))]), st)
    if t >= K('n114', 'data'): WG.tag(c, "CUSTOMERS PAID WITH THEIR DATA", 960, 160, ku(t, K('n114', 'data'), .4), rot=-2, size=40)

# n115 the public: police, courts, hospital
T115 = K('n115', dt=-.1)
@shot('V public paid', T115, trans='cut', beats=(T115,) + B('n115', 'public', 'police', 'courts', 'hospital'))
def v_public(c, t):
    coins = tuple((t - K('n115', w, -.2)) / .5 if t >= K('n115', w, -.2) else -1 for w in ('police', 'courts', 'hospital'))
    st = vstate(mini=pop_k2(t, T115), coins=coins, s_mini=ku(t, K('n115', 'public', -.1), .5))
    big_board(c, t, bcam(t, [(T115, (1200, 1180, 1.6)), (L1('n115') + .3, (1000, 1240, 1.75))]), st)
    if t >= K('n115', 'public'): WG.tag(c, 'THE PUBLIC PAID', 1500, 160, ku(t, K('n115', 'public'), .4), rot=4, size=44)

# n116 he paid with four years (the hotel photo + the stick, the hero object's last time)
T116 = K('n116', dt=-.1)
@shot('V four years', T116, trans='cut', beats=(T116,) + B('n116', 'paid', 'four'))
def v_four(c, t):
    st = vstate(stick=pop_k2(t, K('n116', 'paid', -.2)), s_stick=ku(t, T116, .6))
    big_board(c, t, bcam(t, [(T116, (700, 650, 1.7)), (L1('n116') + .3, (560, 620, 1.95))]), st)
    typed(c, 'FOUR YEARS OF HIS LIFE', t, K('n116', 'four', -.1), .6, y=72, size=56, gold_words=('FOUR', 'YEARS'))

# n117 the $14M bitcoin chest: still just a claim (callback n022)
T117 = K('n117', dt=-.1)
@shot('V bitcoin claim', T117, trans='cut', beats=(T117,) + B('n117', '$14', 'Still', 'claim'))
def v_chest(c, t):
    st = vstate(chest=pop_k2(t, T117), chest_fill=0.0, chest_lid=ku(t, K('n117', 'Still', -.2), .5), chest_q=ku(t, K('n117', 'claim', -.2), .4), s_chest=ku(t, T117, .6))
    big_board(c, t, bcam(t, [(T117, (800, 1150, 1.6)), (L1('n117') + .3, (560, 1280, 1.9))]), st)
    if t >= K('n117', '$14'): WG.tag(c, 'CLAIMED: $14M IN BITCOIN', 1400, 180, ku(t, K('n117', '$14'), .4), rot=4, size=40)
    if t >= K('n117', 'claim'): WG.tag(c, 'NEVER PROVEN', 1400, 280, ku(t, K('n117', 'claim'), .4), rot=-3, size=44, color=RED)

# n118 GTA 6 still made $3.79 billion in one day (the money photo swings to the top centre)
T118 = K('n118', dt=-.1)
@shot('V 3.79 billion', T118, trans='cut', beats=(T118,) + B('n118', '$3.79', 'one'))
def v_money(c, t):
    st = vstate(cost=0, money=1.8 * pop_k2(t, K('n118', '$3.79', -.3)), s_money=ku(t, K('n118', '$3.79'), .6), stick=1, s_stick=1, mini=1, s_mini=1, chest=1, chest_fill=0, chest_lid=1, s_chest=1, r=1, s_r=1, s_ph=1, s_cd=1, env_x=1)
    big_board(c, t, bcam(t, [(T118, (1600, 400, 1.8)), (K('n118', 'one'), (1600, 500, 1.35)), (L1('n118') + .3, (1600, 560, 1.25))]), st)
    if t >= K('n118', 'one'): WG.tag(c, 'IN ONE DAY', 1500, 140, ku(t, K('n118', 'one'), .4), rot=4, size=48)

# n119 the stopwatch: the whole $5M back in under two minutes ($3.79B / 86,400 s = about $43,900 a second -> 114 s)
T119 = K('n119', dt=-.1)
@shot('V two minutes', T119, trans='cut', beats=(T119,) + B('n119', 'pace', '$5', 'two'))
def v_watch(c, t):
    ts = K('n119', 'pace', -.1); secs = 114 * ease(clamp((t - ts) / max(K('n119', 'two') - ts, .5)))
    st = vstate(watch=.8 * pop_k2(t, T119), secs=secs, s_watch=ku(t, T119, .6), money=0, env_x=1)   # the big photo covered the cost sheet the watch sits on
    big_board(c, t, bcam(t, [(T119, (1750, 700, 1.4)), (L1('n119') + .3, (1760, 760, 1.5))]), st)
    if t >= K('n119', 'two', -.1): WG.tag(c, 'UNDER 2 MINUTES', 1340, 560, ku(t, K('n119', 'two', -.1), .4), rot=4, size=50)

# n120 the detective: the verdict, the file closes, CASE CLOSED
T120 = K('n120', dt=-.1)
@shot('V case closed', T120, trans='cut', beats=(T120,) + B('n120', 'leak', 'game', 'Case', 'closed'))
def v_closed(c, t):
    tc = K('n120', 'Case', -.25)
    if t < tc:
        cam = cam_lerp(t, [(T120, dict(x=-60, y=-20, zoom=1.25)), (tc, dict(x=-20, y=0, zoom=1.1))])
        OF.frame(c, t, cam, actors=lambda k: det(k, t, 960, 1015, 1.0, ['n120'], 'case closed', arms=('present', 'hold')))
        if t >= K('n120', 'leak'): WG.tag(c, 'THE LEAK: MILLIONS', 520, 220, ku(t, K('n120', 'leak'), .4), rot=-4, size=44, color=ORANGE)
        if t >= K('n120', 'game'): WG.tag(c, 'THE GAME: BILLIONS', 1400, 220, ku(t, K('n120', 'game'), .4), rot=4, size=44)
        return
    desk_top(c, t); c.save(); zoom_c(c, 1.0 + .05 * ku(t, tc, 3))
    case_folder(c, 960, 560, 1180, rot=-3, open_k=1 - ku(t, tc, .3), stamp_t=9)
    tz = K('n120', 'closed', -.05)
    if t >= tz: slam_stamp(c, 'CASE CLOSED', 960, 600, t - tz, RED, -8, 150)
    c.restore()
