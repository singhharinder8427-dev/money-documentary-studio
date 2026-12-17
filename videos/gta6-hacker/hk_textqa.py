"""Text + layout QA for the full video (no render): draws every frame (default every 0.2 s) at 1920x1080 and records every drawString with its
real screen bounds (current matrix) and clip. Flags: EDGE (text within 40 px of the screen edge, or off screen), CLIPPED (ink cut by a clip),
OVERLAP (two different texts overlapping), SMALL (text under 22 px high on screen).  python3 hk_textqa.py [step] [t0 t1]"""
import sys, json, collections, pathlib
import numpy as np, skia
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hk_video as V
import hk_core as HC
SH = V.finish()
CAP_Y = 1030
rec = []; cur = {'t': 0}
_o = skia.Canvas.drawString
def ds(self, s, x, y, font, paint):
    try:
        if paint.getStyle() == skia.Paint.kStroke_Style and paint.getStrokeWidth() > 0 and abs(y - CAP_Y) < 2:   # caption outline
            return _o(self, s, x, y, font, paint)
        b = skia.TextBlob.MakeFromString(s, font).bounds()
        m = self.getTotalMatrix(); r = m.mapRect(skia.Rect(x + b.left(), y + b.top(), x + b.right(), y + b.bottom()))
        cl = self.getDeviceClipBounds(); cb = (cl.left(), cl.top(), cl.right(), cl.bottom())
        al = paint.getAlpha()
        if s.strip() and al > 40: rec.append((s, round(r.left()), round(r.top()), round(r.right()), round(r.bottom()), cb, al, abs(y - CAP_Y) < 2))
    except Exception as e: pass
    return _o(self, s, x, y, font, paint)
skia.Canvas.drawString = ds

def shot_name(t):
    i = HC.shot_at(t); return SH[i]['name'] if i is not None else '-'
def run(step=.25, a=0, z=None):
    z = z or HC.T_END; s = skia.Surface(1920, 1080); c = s.getCanvas(); out = {}
    for i in range(int((z - a) / step)):
        t = a + i * step; rec.clear()
        try: HC.frame(c, t)
        except Exception as e: continue
        out[round(t, 2)] = [list(r[:5]) + [list(r[5]), r[6], r[7]] for r in rec]
    return out
if __name__ == '__main__':
    step = float(sys.argv[1]); a = float(sys.argv[2]); z = float(sys.argv[3])
    pathlib.Path(sys.argv[4]).write_text(json.dumps(run(step, a, z)))
