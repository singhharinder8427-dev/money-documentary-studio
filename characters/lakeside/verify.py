import skia as s, random as r
from contextlib import contextmanager
from PIL import Image
import numpy as np

R = r.uniform
pick = r.choice
ink = "302632"
w = "fff9e9"
red = "e43631"


def col(f):
    return int(f, 16) + (0xFF000000 if len(f) == 6 else 0)


def grad(y, z, *f):
    return s.GradientShader.MakeLinear([(0, y), (0, z)], [col(i) for i in f])


def p(f, l=0, b=0):
    q = s.Paint(AntiAlias=True)
    if isinstance(f, str):
        q.setColor(col(f))
    else:
        q.setShader(f)
    if l:
        q.setStyle(s.Paint.kStroke_Style)
        q.setStrokeWidth(l)
        q.setStrokeCap(s.Paint.kRound_Cap)
        q.setStrokeJoin(s.Paint.kRound_Join)
    if b:
        q.setMaskFilter(s.MaskFilter.MakeBlur(s.BlurStyle.kNormal_BlurStyle, b))
    return q


@contextmanager
def g(x, y, k=1, a=0):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.scale(k, k)
    yield
    c.restore()


def box(x, y, u, v, f, d=0, l=0, b=0):
    c.drawRoundRect(s.Rect.MakeXYWH(x, y, u, v), d, d, p(f, l, b))


def o(x, y, u, v, f, l=0, b=0):
    c.drawOval(s.Rect.MakeXYWH(x - u, y - v, u * 2, v * 2), p(f, l, b))


def dot(x, y, u, f):
    o(x, y, u, u, f)


def line(x, y, u, v, f=ink, l=2):
    c.drawLine(x, y, u, v, p(f, l))


def path(f, t, l=0):
    q = s.Path()
    it = iter(t.replace("C", "C ").replace("Q", "Q ").split())
    q.moveTo(float(next(it)), float(next(it)))
    for a in it:
        if a == "C":
            q.cubicTo(*[float(next(it)) for _ in range(6)])
        elif a == "Q":
            q.quadTo(*[float(next(it)) for _ in range(4)])
        else:
            q.lineTo(float(a), float(next(it)))
    if not l:
        q.close()
    c.drawPath(q, p(f, l))


def poly(f, *v):
    path(f, " ".join(map(str, v)))


def txt(x, y, t, z, f):
    a = s.Font(s.Typeface.MakeFromName("DejaVu Sans", s.FontStyle.Bold()), z)
    c.drawString(t, x - a.measureText(t) / 2, y, a, p(f))


def soften(k=2):
    im = sf.makeImageSnapshot()
    c.save()
    c.resetMatrix()
    c.drawImage(
        im,
        0,
        0,
        s.SamplingOptions(),
        s.Paint(ImageFilter=s.ImageFilters.Blur(k * 2, k * 2)),
    )
    c.restore()


def spring():
    box(0, 0, 960, 540, grad(0, 306, "85d5db", "fffbce"))
    for x, y in [(192, 121), (708, 92), (901, 175)]:
        for j in range(8):
            dot(x + R(-79, 74), y, R(22, 46), "fffbe3")
    for i in range(2):
        for x in range(-20, 1001, 82):
            o(x, 330, 134, R(75, 148) - i * 44, ["a3cda0", "67aa7c"][i])
    for x in range(0, 960, 18):
        dot(x, R(259, 281), R(17, 40), pick(["8fbb56", "508758", "97bc6d"]))
    soften(3)
    box(0, 283, 960, 260, grad(283, 540, "a7ddc9", "45afb0", "318584"))
    for _ in range(230):
        x = R(0, 960)
        y = R(285, 540)
        o(x, y, R(2, 27), R(0.35, 1.8), pick(["77fffbcb", "55397f75"]))
    path(
        "774d3d",
        "0 390 Q84 135 13 -42 60 -35 94 101 Q159 70 197 3 222 0 Q172 106 94 124 Q79 249 136 389",
    )
    for i in range(105):
        x = R(-100, 474)
        y = R(-122, 72) - x * 0.095
        dot(x, y, R(25, 69), pick(["e8878d", "fdabac", "ffcfbf", "ffded1"]))
    for i in range(120):
        x = R(0, 428)
        y = R(0, 85) - x * 0.12
        o(x, y, 6, 3, pick(["fff4db", "ff919f", "f17790"]))
    # pier
    box(0, 389, 146, 56, "774d3d")
    for x in [100, 672]:
        box(x, 472, 49, 86, "643d31")
        box(x + 2, 479, 10, 66, "986341")
        o(x + 23, 528, 65, 7, "9ae6d9", 1.6)
    poly("7e4534", 0, 403, 692, 403, 774, 477, 774, 500, 0, 500)
    for j in range(10):
        u = j * 70
        v = j * 84 - 66
        poly("e5a566", u, 403, u + 68, 403, v + 82, 477, v, 477)
        line(u, 404, v, 475, "f9c887", 1.8)
        for z in range(7):
            t = R(0.05, 0.85)
            dx = R(5, 62)
            x = u + (v - u) * t + dx
            y = 404 + 72 * t
            line(x, y, x + (v - u) * 0.12, y + 8, "49985436", 1)
        o(v + 15, 466, 2, 1.3, "744438")
    line(0, 477, 770, 477, "f6bb78", 3)
    for x, y, k in [(174, 456, 0.93), (661, 444, 0.72), (48, 509, 1.5)]:
        with g(x, y, k):
            o(0, 2, 49, 7, "494b342a")
            box(-22, -84, 44, 86, "80462d", 5)
            box(-18, -76, 10, 73, "a6643e", 3)
            o(0, -84, 22, 6, "e29d5b")
            o(0, -84, 14, 3, "a6603a", 1)
            for v in range(3):
                box(-24, -67 + v * 6, 48, 5, "f4ce90", 3)
    for _ in range(62):
        x = R(0, 960)
        y = R(0, 509)
        with g(x, y, R(0.43, 1), R(0, 175)):
            o(0, 0, 7, 3, pick(["ffb0b1", "ffd0cf", "ffe1d5"]))


from pathlib import Path
from detective import draw_detective

sf = s.Surface(2880, 1620)
c = sf.getCanvas()
c.scale(3, 3)
r.seed(2)
spring()
draw_detective(c, 467, 461, 0.515 * 810)
im = Image.fromarray(
    sf.makeImageSnapshot().toarray(colorType=s.kRGBA_8888_ColorType)[:, :, :3]
).resize((1920, 1080), Image.Resampling.LANCZOS)
reference = Image.open(Path(__file__).with_name("approved.png"))
if not np.array_equal(im, reference):
    raise SystemExit(
        "Pixel mismatch. Check the renderer and dependency versions before changing any reference."
    )
print("Approved lakeside still matches exactly.")
