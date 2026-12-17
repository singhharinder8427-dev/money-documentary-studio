"""Shared kit for the GTA 6 hacker video (THE DIRTY DOLLAR FILES, brand colours, flat-vector 2.5D).
Set25 = a place cut into depth layers (baked once at 2x so push-ins stay sharp), shown through a camera {x, y, zoom}: each layer
moves by its own depth factor -> real parallax. Same camera maths as office25d.py (the detective's office).
Helpers g / shadow / glow / path come from office25d so every place shares one look (no ink outlines, soft gradients)."""
import sys, math, random, pathlib
import skia
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import kit, brandvig, widgets as WG, paper as PP
from engine.core import GOLD, NAVY, WHITE, F_TITLE, F_LABEL, F_TYPE
from engine.kit import fp, sp, col, linear, radial, ease, ease_out
from office25d import g, shadow, glow, path, W, H, LW, LH, OX, OY

RED = '#C8102E'; ORANGE = '#F26B1D'; RIM_NIGHT = '#9FB8F0'; RIM_WARM = '#FFD58A'
SC = 2

def clamp(u): return min(max(u, 0.0), 1.0)
def u_(t, t0, d=.5): return ease(clamp((t - t0) / d))
def cam_apply(c, cam, k, front=1.0):
    z = 1 + (cam.get('zoom', 1.0) - 1) * k / front
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2 - cam.get('x', 0) * k, -H / 2 - cam.get('y', 0) * k)
def to_screen(x, y, cam, k):
    z = 1 + (cam.get('zoom', 1.0) - 1) * k
    return (W / 2 + (x - W / 2 - cam.get('x', 0) * k) * z, H / 2 + (y - H / 2 - cam.get('y', 0) * k) * z)
def cam_lerp(t, keys):
    """keys = [(t, {x, y, zoom}), ...] -> smooth camera at t (eased between keys, log-zoom)."""
    if t <= keys[0][0]: return dict(keys[0][1])
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            k = ease((t - t0) / max(1e-6, t1 - t0)); za, zb = a.get('zoom', 1), b.get('zoom', 1)
            return dict(x=a.get('x', 0) + (b.get('x', 0) - a.get('x', 0)) * k, y=a.get('y', 0) + (b.get('y', 0) - a.get('y', 0)) * k,
                        zoom=math.exp(math.log(za) + (math.log(zb) - math.log(za)) * k))
    return dict(keys[-1][1])

class Set25:
    """layers = [(name, depth, fn(c) drawing in frame coords)]; actors go after the layer named `actors_after`."""
    def __init__(self, name, layers, actors_after=None, subject=(960, 520)):
        self.name, self.layers, self.actors_after, self.subject, self.img = name, layers, actors_after, subject, None
    def bake(self):
        if self.img is None:
            self.img = {}
            for nm, k, fn in self.layers:
                s = skia.Surface(LW * SC, LH * SC); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT); c.scale(SC, SC); c.translate(OX, OY); fn(c)
                self.img[nm] = s.makeImageSnapshot()
        return self.img
    def drop(self): self.img = None
    def frame(self, c, t, cam=None, lives=None, actors=None, subject=None, skip=()):
        """lives = {layer: fn(c, t)} drawn in that layer's space; actors(c) drawn (depth .9) after `actors_after`."""
        cam = cam or {}; lives = lives or {}; img = self.bake(); bg_done = False
        c.saveLayer(None, None)
        for nm, k, _ in self.layers:
            if nm in skip: continue
            c.save(); cam_apply(c, cam, k); c.save(); c.translate(-OX, -OY); c.scale(1 / SC, 1 / SC); c.drawImage(img[nm], 0, 0); c.restore()
            if nm in getattr(self, 'always', {}): self.always[nm](c, t)
            if nm in lives: lives[nm](c, t)
            c.restore()
            if nm == self.actors_after:
                if brandvig.ON: brandvig.paint(c, *(subject or self.subject))
                c.restore(); bg_done = True                                          # end of the background group (vignetted)
                if actors: c.save(); cam_apply(c, cam, .9); actors(c); c.restore()
        if not bg_done:
            if brandvig.ON: brandvig.paint(c, *(subject or self.subject))
            c.restore()
            if actors: c.save(); cam_apply(c, cam, .9); actors(c); c.restore()

def edge_alpha(c, x0, y0, x1, y1, m=20):
    """0..1: fades a sign/word out as the camera starts to cut it (fully inside = 1, 10% cut = 0). QA 13 Dec v3."""
    r = c.getTotalMatrix().mapRect(skia.Rect(x0, y0, x1, y1))
    vis = max(0, min(r.right(), W - m) - max(r.left(), m)) * max(0, min(r.bottom(), H - m) - max(r.top(), m)) / max(1, r.width() * r.height())
    return clamp((vis - .9) / .1)

# ------------------------------------------------------------------ small drawing helpers
def text(c, s, x, y, size, colr, tf=F_LABEL, align='left', a=255):
    f = skia.Font(tf, size); w = f.measureText(s); x = x - w / 2 if align == 'center' else (x - w if align == 'right' else x)
    c.drawString(s, x, y, f, fp(colr, a)); return w
def rrect(c, x0, y0, x1, y1, r, paint): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r), paint)
def contact(c, x, y, w, a=120): c.drawOval(skia.Rect(x - w, y - w * .14, x + w, y + w * .14), fp('#000000', a, blur=w * .12 + 3))
def walk_legs(t, speed=2.2, amp=20):
    """kit.draw_char legs for a walk cycle: ((hip x, foot dx, foot lift), ...)."""
    p = math.sin(t * speed * math.pi); return ((-26, amp * p, max(0, -p) * 14), (26, -amp * p, max(0, p) * 14))
def sil(c, x, feet, h, seed=0, a=150, colr='#0B1230', arms_up=0.0):
    """Faceless person silhouette (translucent, one filled shape, arms + legs), contact shadow under the feet."""
    rnd = random.Random(seed); s = h / 100.0; wf = rnd.uniform(.9, 1.12)
    contact(c, x, feet, 16 * s * wf, 70)
    p = skia.Path(); p.addCircle(x, feet - 88 * s, 9 * s)
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - 13 * s * wf, feet - 78 * s, x + 13 * s * wf, feet - 40 * s), 7 * s, 7 * s))
    p = skia.Op(p, body, skia.PathOp.kUnion_PathOp)
    for sx in (-1, 1):
        lg = skia.Path(); lg.addRRect(skia.RRect.MakeRectXY(skia.Rect(x + (-10 * s if sx < 0 else 2 * s), feet - 44 * s, x + (-2 * s if sx < 0 else 10 * s), feet), 3 * s, 3 * s))
        p = skia.Op(p, lg, skia.PathOp.kUnion_PathOp)
        ar = skia.Path(); ax = x + sx * 14 * s * wf
        if arms_up and sx > 0: ar.addRRect(skia.RRect.MakeRectXY(skia.Rect(ax - 3 * s, feet - 100 * s, ax + 3 * s, feet - 70 * s), 3 * s, 3 * s))
        else: ar.addRRect(skia.RRect.MakeRectXY(skia.Rect(ax - 3 * s, feet - 76 * s, ax + 3 * s, feet - 46 * s), 3 * s, 3 * s))
        p = skia.Op(p, ar, skia.PathOp.kUnion_PathOp)
    c.drawPath(p, fp(colr, a)); return p
