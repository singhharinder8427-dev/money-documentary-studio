"""Glitch finder: draws every frame at 30 fps (480x270, no render file) and measures frame-to-frame change.
 POP   = one frame changes far more than its neighbours (a prop / light / camera jumping)
 FLICK = frame i looks like i-2 but not like i-1 (flicker, A-B-A)
 Boundaries of shots / transitions / chapter cards are reported separately as info (JUMP)."""
import sys, json, pathlib
import numpy as np, skia
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import hk_video as V, hk_core as HC
SH = V.finish(); FPS = 30
def run(a, z):
    s = skia.Surface(480, 270); c = s.getCanvas(); prev = []; D1 = []; D2 = []; ts = []
    for i in range(int(a * FPS), int(z * FPS)):
        t = i / FPS; c.resetMatrix(); c.scale(.25, .25); HC.frame(c, t)
        f = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3].astype(np.int16)
        d1 = np.abs(f - prev[-1]).mean() if prev else 0; d2 = np.abs(f - prev[-2]).mean() if len(prev) > 1 else 0
        prev.append(f); prev = prev[-2:]; D1.append(d1); D2.append(d2); ts.append(t)
    return ts, D1, D2
if __name__ == '__main__':
    a, z = float(sys.argv[1]), float(sys.argv[2]); ts, D1, D2 = run(a, z)
    pathlib.Path(sys.argv[3]).write_text(json.dumps([ts, D1, D2]))
