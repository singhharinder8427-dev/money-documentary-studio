"""File 07. Original vector layouts in a 960 x 540 design space. See README.md."""

import os, re, math, random as rr
from contextlib import contextmanager
from pathlib import Path
import skia as sk
from PIL import Image, ImageFilter
import numpy as np

out = None
S = int(os.getenv("RES", "3"))
R = rr.uniform
pick = rr.choice
rand = rr.random
inks = {}
K = "080e21"
D = "111933"
G = "ffc05a"
I = "fff2bf"
WHITE = "fffefa"


def color(h):
    if inks:
        h = h[:-6] + inks.get(h[-6:], h[-6:])
    return int(h, 16) | (0xFF000000 if len(h) == 6 else 0)


def alpha(h, a):
    return "%02x" % max(0, min(255, int(255 * a))) + h[-6:]


def lin(x, y, u, v, *hs):
    return sk.GradientShader.MakeLinear([(x, y), (u, v)], [color(a) for a in hs])


def V(y, v, *hs):
    return lin(0, y, 0, v, *hs)


def H(x, u, *hs):
    return lin(x, 0, u, 0, *hs)


def paint(h, w=0, blur=0):
    b = sk.Paint(AntiAlias=True)
    if isinstance(h, str):
        b.setColor(color(h))
    else:
        b.setShader(h)
    if w:
        b.setStyle(sk.Paint.kStroke_Style)
        b.setStrokeWidth(w)
        b.setStrokeJoin(sk.Paint.kRound_Join)
        b.setStrokeCap(sk.Paint.kRound_Cap)
    if blur:
        b.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, blur))
    return b


@contextmanager
def group(x=0, y=0, k=1, rot=0, ky=None):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k, k if ky is None else ky)
    try:
        yield
    finally:
        c.restore()


def rect(x, y, w, h, f, r=0, l=0, b=0):
    c.drawRoundRect(sk.Rect.MakeXYWH(x, y, w, h), r, r, paint(f, l, b))


def oval(x, y, w, h, f, l=0, b=0):
    c.drawOval(sk.Rect.MakeXYWH(x - w, y - h, w * 2, h * 2), paint(f, l, b))


def circ(x, y, r, f, l=0, b=0):
    c.drawCircle(x, y, r, paint(f, l, b))


def halo(x, y, w, h, f, opacity=1):
    with group(x, y, w, 0, h):
        a = sk.GradientShader.MakeRadial(
            (0, 0), 1, [color(alpha(f, opacity * t)) for t in [1, 0.55, 0.22, 0.055, 0]]
        )
        circ(0, 0, 1, a)


def line(x, y, a, b, f=K, w=1, z=0):
    c.drawLine(x, y, a, b, paint(f, w, z))


def path(points):
    q = sk.Path()
    if isinstance(points, str):
        it = iter(re.findall(r"[MLCQZ]|-?\d*\.?\d+", points))
        for v in it:
            if v == "Z":
                q.close()
                continue
            if v == "M":
                q.moveTo(float(next(it)), float(next(it)))
                continue
            if v in ["L", "C", "Q"]:
                t = float(next(it))
            else:
                t = float(v)
                v = "L"
            if v == "C":
                q.cubicTo(t, *[float(next(it)) for _ in range(5)])
            if v == "Q":
                q.quadTo(t, *[float(next(it)) for _ in range(3)])
            if v == "L":
                q.lineTo(t, float(next(it)))
    else:
        q.moveTo(*points[:2])
        for i in range(2, len(points), 2):
            q.lineTo(*points[i : i + 2])
    return q


def shape(h, seq, w=0, b=0, edge=None):
    q = path(seq)
    if edge or not w:
        q.close()
    c.drawPath(q, paint(h, w, b))
    if edge:
        c.drawPath(q, paint(*edge))


def poly(f, *v):
    shape(f, v)


@contextmanager
def clip(seq):
    q = path(seq)
    q.close()
    c.save()
    c.clipPath(q, True)
    yield
    c.restore()


def text(x, y, t, z, h, font="DejaVu Sans", width=None, l=0, slant=0):
    face = sk.Typeface.MakeFromName(font, sk.FontStyle.Bold())
    a = sk.Font(face, z)
    a.setSubpixel(True)
    a.setHinting(sk.FontHinting.kNone)
    a.setEdging(sk.Font.Edging.kAntiAlias)
    a.setSkewX(slant)
    u = a.measureText(t)
    with group(x, y, width / u if width else 1, 0, 1):
        c.drawString(t, -u / 2, 0, a, paint(h, l))


def star(x, y, k, h, rot=0):
    with group(x, y, k, rot):
        poly(
            h,
            0,
            -1,
            0.12,
            -0.19,
            0.74,
            0,
            0.12,
            0.16,
            0,
            1,
            -0.12,
            0.16,
            -0.74,
            0,
            -0.12,
            -0.19,
        )


def compass(x, y, k, h):
    star(x, y, k * 0.82, h, 45)
    star(x, y, k * 1.2, h)
    circ(x, y, k * 0.54, h, k * 0.06)


def light(x, y, h=G, r=3, span=28, o=0.8):
    halo(x, y, span, span, h, o)
    circ(x, y, r, h)
    circ(x, y, r * 0.66, "ffffda")


def field(x, y, w, h):
    z = rng.standard_normal((y, x), dtype=np.float32)
    return np.array(Image.fromarray(z).resize((w, h), Image.Resampling.BILINEAR))


def raster(ar, x=0, y=0, w=960, h=540):
    im = sk.Image.fromarray(
        np.ascontiguousarray(ar, dtype=np.uint8), colorType=sk.kRGBA_8888_ColorType
    )
    c.drawImageRect(
        im, sk.Rect.MakeXYWH(x, y, w, h), sk.SamplingOptions(sk.FilterMode.kLinear)
    )


def cloud(h, hue, density):
    w = 1920
    v = int(h * 2)
    a = sum(
        field(k, k * 2, w, v) * d
        for k, d in [(5, 1), (12, 0.65), (32, 0.31), (69, 0.14), (141, 0.058)]
    )
    rgba = np.empty((v, w, 4), np.uint8)
    rgba[:, :, :3] = bytesrgb(hue)
    rgba[:, :, 3] = np.clip((a - 0.05) * density, 0, 105)
    raster(rgba, 0, 0, 960, h)


def bytesrgb(f):
    return list(bytes.fromhex(f[-6:]))


def sky(y, xm, ym, m, palette, moon="fff5ce", fog="8ba1c4"):
    rect(0, 0, 960, 540, V(0, y, *palette))
    for i in range(165):
        x = R(0, 960)
        v = R(0, y * 0.74)
        k = R(0.15, 0.9)
        circ(x, v, k, alpha(WHITE, R(0.11, 0.8)))
        if i % 31 == 0:
            star(x, v, k * 4, "aaffffff")
    halo(xm, ym, 7 * m, 6 * m, moon, 0.33)
    halo(xm, ym, m * 2.35, m * 2.35, moon, 0.61)
    circ(xm, ym, m, V(ym - m, ym + m, "ffffec", moon))
    circ(xm, ym, m * 1.15, alpha(moon, 0.25), 0.6)
    for i in range(12):
        x = R(-0.8, 0.8)
        v = R(-0.6, 0.6)
        if x * x + v * v < 0.75:
            oval(
                xm + x * m, ym + v * m, m * R(0.04, 0.16), m * R(0.02, 0.09), "0a955966"
            )
    cloud(y, fog, 26)
    for i in range(13):
        x = R(0, 960)
        yy = R(32, y * 0.83)
        w = R(44, 269)
        h = R(3, 22)
        with group(x, yy, w, -4, h):
            shape(
                alpha(fog, R(0.08, 0.25)),
                "M-1 0 Q-.33 -.4 -.18 -.33 Q.02 -1 .32 -.4 Q.56 -.47 1 0 Q-.3 .24 -1 0",
            )


def buildings(y, unit, h, col, win, seed, sz=0.4):
    rng0 = rr.Random(seed)
    U = rng0.uniform
    x = -25
    while x < 970:
        w = U(0.65, 1.65) * unit
        v = y - h * U(0.3, 1)
        rect(x, v, w, y - v, col)
        if U(0, 1) > 0.4:
            rect(x + w * 0.23, v - w * 0.17, w * 0.6, w * 0.2, col)
            line(x + w * 0.65, v, x + w * 0.65, v - w * 0.56, col, 1.15)
            if U(0, 1) > 0.5:
                light(x + w * 0.65, v - w * 0.56, "ff5753", 1, 7, 0.7)
        if U(0, 1) > 0.5:
            rect(x + 1, v, 2, y - v, "1e90dcff")
        rect(x + w * 0.68, v, w * 0.32, y - v, "23020727")
        dx = U(5, 10) * max(0.6, unit / 43)
        dy = U(6, 10) * max(0.6, unit / 43)
        ww = dx * U(0.32, 0.78)
        wh = dy * U(0.2, 0.58)
        hue = rng0.choice(win)
        z = v + 4
        while z < y - 3:
            xx = x + 3
            on = U(0.06, sz * 1.6)
            while xx < x + w - ww - 2:
                if U(0, 1) < on:
                    rect(
                        xx,
                        z,
                        ww,
                        wh,
                        alpha(
                            hue if U(0, 1) < 0.77 else rng0.choice(win), U(0.11, 0.8)
                        ),
                    )
                xx += dx
            z += dy
        x += w + U(-2, 7)


def skyline(y, scheme, windows, n=1, scale=1):
    for i, (width, h) in enumerate([(21, 144), (36, 119), (62, 76)]):
        buildings(y, width, h * scale, scheme[i], windows, i + 500 * n, 0.28)


def reflect(y, depth=1, gain=0.7, chop=1, maxy=540, slope=0):
    # Displaced mirror of light actually present above the wet surface
    row = int(y * S)
    n = int((maxy - y) * S)
    w = 960 * S
    a = surf.makeImageSnapshot().toarray(colorType=sk.kRGBA_8888_ColorType)
    Y, X = np.mgrid[0:n, 0:w].astype(np.float32)
    t = Y / n
    rip = (
        field(21, 164, w, n) * 0.78
        + field(56, 287, w, n) * 0.5
        + field(9, 48, w, n) * 0.48
    )
    vx = field(30, 222, w, n) + field(10, 54, w, n) * 0.6
    xx = np.clip(X + vx * S * (1.1 + t * 4) * chop, 0, w - 1).astype(int)
    yy = np.clip(
        row - 1 + X * slope * (1 + depth) - Y * depth + S * rip * (2.1 + t * 10) * chop,
        0,
        row - 1,
    ).astype(int)
    res = a[yy, xx]
    lum = res[:, :, :3].max(axis=2) / 255
    res[:, :, 3] = np.clip(
        255 * gain * (0.4 + 0.76 * lum) * (0.93 - 0.42 * t + vx * 0.18), 0, 255
    )
    if slope:
        res[:, :, 3][Y < X * slope] = 0
    raster(res, 0, y, 960, maxy - y)


def wet(x, y, length, width, f, amp=0.6, count=118):
    halo(x, y + length * 0.38, width * 1.24, length * 0.85, f, amp * 0.36)
    for _ in range(count):
        t = rand()
        k = R(0.08, 1)
        u = x + rr.gauss(0, 1) * (0.16 + 0.4 * t) * width
        oval(
            u,
            y + length * t,
            width * R(0.03, 0.47),
            k * R(0.3, 2.2),
            alpha(f, amp * R(0.05, 1) * (1 - t) ** 0.61),
        )


def rain(d=1):
    for i in range(int(960 * d)):
        x = R(0, 990)
        y = R(-10, 540)
        k = 0.23 + rand() ** 4
        line(x, y, x - 7 * k, y + 19 * k, alpha("cbecff", R(0.04, 0.36)), k * 0.88)
    for i in range(int(80 * d)):
        x = R(0, 960)
        y = R(408, 540)
        w = R(1, 13)
        if 598 < x < 864 and y < 493:
            continue
        oval(x, y, w, w * 0.155, "35ace2ff", 0.55)
        if i % 4 == 0:
            line(x - 2, y - 2, x - 4, y - 6, "70ffffff", 0.65)
            line(x + 1, y - 1, x + 4, y - 5, "60cce7ff", 0.8)


def finish(n):
    # Delicate edge falloff and lithographic grain
    a = surf.makeImageSnapshot().toarray(colorType=sk.kRGBA_8888_ColorType)
    im = Image.fromarray(a[:, :, :3]).resize((1920, 1080), Image.Resampling.LANCZOS)
    a = np.array(im, dtype=np.float32)
    bloom = (
        Image.fromarray((np.clip((a - 133) * 1.6, 0, 255)).astype("uint8"))
        .resize((960, 540))
        .filter(ImageFilter.GaussianBlur(7))
        .resize(im.size)
    )
    a += np.array(bloom, dtype=np.float32) * 0.14
    yy, xx = np.mgrid[-1:1:1080j, -1:1:1920j].astype("f")
    a *= (
        1
        - (0.25 if bright else 1)
        * np.minimum((xx * xx + yy * yy) ** 1.8, 0.36 / 0.11)[:, :, None]
        * 0.11
    )
    noise = (
        rng.standard_normal((1080, 1920)) * 2.65 + field(635, 370, 1920, 1080) * 1.05
    )
    a += noise[:, :, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
    im.save(out / f"{n}.png", compress_level=3)
    im.resize((960, 540), Image.Resampling.LANCZOS).save(
        out / f"v{n}.jpg", quality=96, subsampling=0
    )


# Recurring cast and physical props
def hat(rim, side):
    shape(
        lin(-50, -260, 48, -218, "aa6337", "68402e", "482533", "291d31"),
        "M-54 -219 L-46 -256 Q-43 -272 -26 -269 L-6 -265 Q0 -263 9 -266 L32 -269 Q44 -269 46 -257 L53 -217 Z",
        edge=(K, 3.4),
    )
    shape(
        "4b200f23",
        "M-41 -260 Q-32 -268 -8 -261 Q10 -259 37 -265 Q25 -256 5 -254 Q-30 -251 -41 -260",
    )
    shape("43150820", "M32 -261 Q41 -260 44 -246 L49 -219 26 -218 Q39 -240 32 -261")
    shape("51ffa84f", "M-45 -234 Q-40 -261 -32 -258 L-21 -252 -35 -231 Z")
    shape(
        H(-49, 51, "fff093", "ffad27", "dc741d", "a53d20"),
        "M-50 -233 Q-3 -238 50 -233 L52 -220 -52 -220 Z",
        edge=(K, 1.7),
    )
    shape(rim, "M-51 -224 L-45 -257 Q-43 -270 -28 -268 L-8 -264", 1.95)
    shape(side, "M25 -268 Q43 -271 45 -260 L52 -225", 1.55)
    shape(
        lin(-33, -229, -29, -207, "9d5e3b", "73362b", "211625"),
        "M-84 -218 C-77 -224 -30 -225 0 -225 C34 -225 79 -224 84 -219 Q85 -214 73 -212 Q-2 -201 -76 -213 Q-86 -215 -84 -218 Z",
        edge=(K, 3.1),
    )
    shape("392230", "M-79 -216 Q-5 -223 80 -217 Q51 -210 -5 -210 Q-65 -211 -79 -216")
    shape(rim, "M-82 -218 Q-72 -224 -26 -224 L-3 -224", 1.7)
    shape(side, "M57 -222 Q81 -221 83 -218", 1.2)


def face(rim, side, look, angle=0, back=False):
    with group(0, -152, 1, angle):
        c.translate(0, 152)
        skin = lin(-54, -216, 33, -153, "b96544", "f6af73", "ffd499")
        circ(0, -192, 57, skin)
        circ(0, -192, 58, K, 3)
        if back:
            shape(
                lin(-45, -200, 55, -161, "413045", "201d35", "0e1227"),
                "M-46 -218 L46 -220 Q71 -175 33 -146 Q20 -135 4 -135 Q-17 -134 -34 -145 L-41 -159 Q-31 -177 -49 -178 L-45 -196 Z",
                edge=(K, 2.7),
            )
            shape(
                "763c4261",
                "M-43 -202 Q-24 -192 -14 -197 L-19 -194 Q9 -193 24 -203 L53 -208 57 -191 Q48 -165 35 -160 L36 -167 Q21 -149 -10 -151 L-5 -154 Q-26 -154 -32 -164 Z",
            )
            shape("57191930", "M-53 -215 L53 -215 55 -197 Q0 -185 -54 -193 Z")
            rect(-60, -195, 9, 20, "cce8ff", 4)
            rect(-60, -195, 9, 20, K, 4, 3)
            line(-52, -191, -40, -186, K, 3.7)
            line(-57, -193, -57, -185, rim, 1.8)
            circ(-39, -177, 8, "e89c6b")
            circ(-39, -177, 8, K, 2)
            shape("994a41", "M-43 -178 Q-39 -183 -36 -177", 1.6)
        else:
            shape("50ad4e3a", "M-55 -189 Q-55 -158 -17 -142 Q-48 -158 -40 -180 Z")
            shape(
                V(-212, -177, "8a341829", "02311929"),
                "M-56 -217 L55 -217 57 -184 Q10 -174 -55 -180 Z",
            )
            for s in (-1, 1):
                x = s * 21 + look * 6
                rect(x - 19, -196, 38, 25, "74403a", 7, 3)
                rect(
                    x - 19, -198, 38, 25, V(-198, -173, "d88565", "ffe2b8", "fff3d5"), 7
                )
                rect(x - 19, -198, 38, 25, K, 7, 4.1)
                oval(x + look * 5, -185 + (1.8 if angle == 10 else 0), 4.25, 6.55, K)
                circ(x + look * 5 - 1.15, -187.9, 1.2, "fff4d5")
                shape(
                    "76ffffff", (x - 15, -190, x - 12, -195, x - 6, -195, x - 15, -183)
                )
                line(x - 11 * s, -201, x + 11 * s, -207, K, 3.65)
                line(x - 12, -199, x - 4, -199, rim, 1.15)
            line(-2 + look * 6, -188, 2 + look * 6, -188, K, 3.5)
            line(-54, -194, -40 + look * 6, -190, K, 3.1)
            line(40 + look * 6, -190, 55, -194, K, 3.1)
            line(look * 10 - 10, -157.5, look * 10 + 10, -159.2, K, 3.4)
            line(look * 10 - 5, -154, look * 10 + 5, -154.7, "77fff9d3", 1)
        shape(rim, "M-55 -204 Q-63 -174 -37 -151", 2.1)
        shape(side, "M55 -207 Q62 -181 46 -161", 1.6)
        hat(rim, side)


def sleeve(x, y, u, v, rim):
    line(x, y, u, v, K, 23)
    line(x, y, u, v, lin(x - 9, y, x + 8, y, "39486a", "172039"), 17)
    line(x - 8, y, u - 8, v, rim, 1.2)


def hand(x, y, rim, rot=0):
    with group(x, y, 1, rot):
        circ(0, 0, 9.6, V(-8, 10, "ffe2a9", "e69355"))
        circ(0, 0, 9.6, K, 2)
        shape(rim, "M-8 3 Q-11 -6 -2 -9", 1.6)


def folder():
    with group(-3, -77, 1, -13):
        shape("a4080c19", "M-31 -31 L-31 -40 -2 -40 2 -34 43 -34 43 29 -33 29 Z", 0, 3)
        shape(
            "c88740",
            "M-33 25 L-33 -37 Q-33 -41 -29 -41 L-9 -41 -4 -35 41 -35 41 25 Z",
            edge=(K, 1.4),
        )
        rect(-31, -33, 70, 20, "fff6da", 2)
        rect(-32, -31, 74, 58, lin(-15, -31, 24, 24, "ffd880", "e99940"), 2.2)
        rect(-32, -31, 74, 58, "864028", 2.2, 1.2)
        rect(-17, -14, 46, 18, "532e22", 1, 1)
        text(6, -1, "FILE 07", 11, "422127", width=40)
        line(-26, 21, 20, 21, "bd7435", 0.9)
        line(-26, 17, 1, 17, "bd7435", 0.8)
        shape(
            "5e5361",
            "M23 -25 L23 -32 C23 -38 29 -38 29 -32 L29 -20 C29 -15 25 -15 25 -20 L25 -28",
            1.3,
        )
        shape("fff2cb", "M24 -32 Q24 -36 28 -34", 0.85)


def detective(x, y, scale, rim, side, pose="file", look=-1, tilt=0):
    back = pose in ["road", "dock"]
    mirror = pose == "dock"
    with group(x, y, -scale if mirror else scale, 0, scale):
        if y < 540:
            oval(0, 0, 81, 8, "96030715", 0, 3)
            oval(0, 1, 42, 5, "db050914")
        for i in (-1, 1):
            with group(0, 0, i, 0, 1):
                shape(
                    V(-54, -8, K, "1b2438"),
                    "M5 -57 L21 -54 26 -9 9 -9 Z",
                    edge=(K, 2.6),
                )
                line(23, -32, 25, -14, side if i == 1 else rim, 1.3)
                shape(
                    "060b19",
                    "M7 -4 Q7 -16 18 -15 Q33 -15 34 -4 Q34 -1 30 -1 L8 -1 Z",
                    edge=(K, 2),
                )
                shape("435170", "M11 -12 Q23 -16 29 -10", 1.25)
        if pose != "alley":
            sleeve(-32, -124, -46, -77, rim)
            if pose != "dock":
                hand(-46, -70, rim)
        sleeve(32, -125, 46, (-84 if pose == "alley" else -77), side)
        if pose not in ("file", "alley"):
            hand(46, -70, side)
        flap = 12 if back else 1
        shape(
            H(-46, 53, "355071", "1d2942", "11172b"),
            (
                -32,
                -143,
                31,
                -143,
                34,
                -80,
                43 + flap,
                -39,
                8,
                -37,
                1,
                -46,
                -3,
                -37,
                -42,
                -39,
                -33,
                -83,
            ),
            edge=(K, 3.5),
        )
        shape("1a2139", (-26, -83, -16, -84, -16, -42, -38, -41))
        shape("162039", (7, -83, 26, -83, 37 + flap, -41, 15, -40))
        shape(rim, "M-40 -41 L-32 -82 -30 -123", 1.4)
        line(37, -73, 41 + flap, -41, side, 1.7)
        shape(
            "31415b",
            "M-31 -149 L-42 -143 -31 -120 0 -105 36 -121 43 -144 25 -149 Z",
            edge=(K, 2.4),
        )
        shape(rim, "M-41 -142 L-27 -148 -14 -145", 1.5)
        if not back:
            poly("e5e9e9", -21, -140, 0, -95, 22, -140)
            poly(K, -8, -138, 9, -138, 4, -125, 7, -109, 0, -98, -7, -109, -4, -125)
            for j in (-1, 1):
                with group(0, 0, j, 0, 1):
                    shape(
                        V(-145, -92, "50627b", "273955"),
                        "M17 -144 L41 -139 25 -126 33 -119 0 -95 Z",
                        edge=(K, 1.65),
                    )
                    line(27, -126, 39, -137, rim if j < 0 else side, 1)
                    circ(13, -65, 2.25, "818194")
                    circ(13, -51, 2.25, "818194")
        else:
            shape(
                "1a2943",
                "M-34 -128 Q-5 -115 34 -128 L34 -107 0 -99 -34 -107 Z",
                edge=(K, 1.6),
            )
            line(-30, -108, 0, -101, "4e6680", 1)
            line(1, -78, 2, -48, K, 1.2)
            line(-36, -129, -23, -124, rim, 1.25)
        rect(-36, -91, 72, 11, K, 1.5)
        rect(-8, -90, 16, 9, G, 1.5, 2)
        line(-7, -90, 4, -90, I, 1)
        if pose == "file":
            folder()
            sleeve(43, -83, 31, -71, side)
            hand(32, -72, side)
        if pose == "dock":
            sleeve(-45, -80, -61, -139, rim)
            with group(-64, -155, 1, -14):
                rect(-24, -6, 32, 13, K, 2)
                rect(-27, -10, 9, 21, D, 2)
                rect(-25, -9, 2, 19, rim)
                rect(-22, -2, 30, 12, "25304b", 2)
                rect(-26, 0, 8, 16, K, 1)
                line(-24, 1, -24, 14, "8befff", 2)
                hand(-9, 13, rim)
        face(rim, side, look, tilt, back)
        if pose == "alley":
            sleeve(-31, -125, -41, -87, rim)
            hand(-41, -80, rim)
            sleeve(45, -84, 65, -102, side)
            if bright:
                with group(67, -103, 1, 31):
                    rect(-5, -24, 10, 44, K, 4)
                    circ(0, -46, 25, K)
                    circ(0, -46, 22, G)
                    circ(0, -46, 19, K)
                    circ(0, -46, 17, V(-63, -29, "90d9dc", "e4fffa"))
                    shape("ffffff", "M-13 -47 Q-13 -57 -4 -59", 2.5)
                    hand(0, 4, I)
                return
            with group(67, -103, 1, 12):
                rect(-21, -7, 41, 14, K, 2)
                for i in range(7):
                    line(-16 + i * 4, -5, -16 + i * 4, 5, "29384e", 1.4)
                shape(
                    V(-12, 12, "9da9b0", "33405c", "12182a"),
                    (11, -6, 21, -12, 31, -12, 31, 12, 21, 12, 11, 6),
                    edge=(K, 1.7),
                )
                oval(31, 0, 4.4, 11, "fff8ba")
                hand(0, 5, I)


def lantern(x, y, k, flip, hue=G):
    with group(x, y, flip * k, 0, k):
        rect(-7, -38, 14, 38, K, 2)
        rect(-9, -6, 18, 6, K, 1)
        shape(
            K,
            "M-4 -17 L-2 -288 Q-2 -307 19 -312 L91 -326 91 -321 21 -307 Q3 -303 3 -286 L5 -17 Z",
        )
        shape("b77e48", "M4 -33 L2 -291 Q2 -301 15 -306 L86 -321", 1.45)
        line(0, -284, 41, -312, K, 1.6)
        rect(-4, -282, 9, 4, "384360")
        shape(K, "M65 -319 Q74 -332 101 -330 L111 -326 110 -319 Z")
        rect(70, -321, 38, 4, "fff9d4", 2)
        shape(
            V(-318, 4, alpha(hue, 0.49), alpha(hue, 0.14), alpha(hue, 0)),
            (71, -318, 108, -318, 272, 0, -70, 0),
            0,
            4,
        )
        halo(88, -310, 120, 124, hue, 0.49)
        halo(89, -319, 46, 27, hue, 0.89)
        rect(73, -322, 32, 4, WHITE, 2)


def coupe(x, y, k):
    with group(x, y, k):
        oval(1, -4, 134, 12, "e5010714", 0, 5)
        oval(4, -5, 113, 8, "ee000514")
        for xx in (-97, 87, 116):
            with group(xx, -4 if xx != 118 else -12):
                rect(-14, -42, 29, 44, "030714", 7)
                for j in range(-12, 14, 4):
                    line(j, -16, j, -2, "15182b", 1.3)
        shape(
            lin(20, -114, 35, -27, "67739b", "213859", "0e1832", "060e20"),
            "M-112 -42 L-112 -64 Q-107 -74 -98 -78 L-67 -109 Q-63 -115 -47 -115 L55 -115 Q72 -115 81 -108 L113 -78 Q134 -68 135 -55 L133 -27 101 -15 -109 -15 Z",
            edge=("060a1a", 2.7),
        )
        shape("16253e", "M63 -109 L76 -105 107 -77 94 -77 Z", edge=("6384ac", 1.5))
        shape("0b162a", "M99 -73 L128 -64 130 -54 105 -33 Z")
        line(120, -68, 126, -69, "ffc879", 1.7)
        shape("070f20", "M104 -73 Q105 -83 121 -82 L123 -76 108 -71")
        shape(
            V(-112, -74, "374469", "0e172c"),
            "M-92 -77 L-64 -106 Q-61 -111 -49 -111 L47 -111 Q56 -111 62 -106 L84 -77 Z",
            edge=("667795", 1.2),
        )
        poly("506a81", -83, -79, -62, -104, -54, -107, -2, -107, -44, -94)
        for i in range(4):
            line(-69 - i * 5, -99 + i * 6, 64 + i * 5, -99 + i * 6, "4d050d20", 1)
        for xx in [-47, 37]:
            rect(xx - 15, -91, 31, 17, "0c1427", 6)
        rect(-23, -82, 42, 4, "e74b53", 1)
        halo(-2, -80, 45, 16, "ff2428", 0.58)
        shape(V(-78, -61, "35466b", "132343"), "M-95 -76 L84 -76 104 -61 -111 -61 Z")
        line(-94, -75, 88, -75, "8bb0c9", 1.2)
        line(-110, -65, 103, -65, K, 4)
        line(-110, -67, 102, -67, "778595", 1)
        rect(-110, -61, 216, 31, "080c1a", 4)
        rect(-109, -35, 214, 13, V(-35, -22, "46536d", "18243b", "131425"), 3)
        line(-103, -31, 103, -31, "a2b4c0", 1.1)
        for u in [-69, 65]:
            rect(u - 35, -58, 70, 20, "560e24", 4)
            for j in [-21, 0, 21]:
                rect(u + j - 9, -55, 18, 14, "fa1f30", 2)
                rect(u + j - 7, -53, 14, 8, "ff9981", 2)
                rect(u + j - 7, -53, 14, 2, "ffe6b0")
            rect(u - 27, -31, 57, 1.8, "fe6860")
            halo(u, -48, 81, 62, "ff190e", 0.47)
            halo(u, -49, 102, 9, "ff1a20", 0.44)
            oval(u, -17, 10, 4, "7a8492")
            oval(u, -16, 8, 3, K)
        rect(-24, -42, 44, 17, "dbc99e", 2)
        text(-2, -30, "7K•407", 10, K, width=37)
        line(-14, -49, 10, -49, "b5c6cf", 1.6)
        line(-7, -46, 3, -46, "98b4ce", 1)
        shape(
            "ffc270",
            "M-65 -110 Q-61 -115 -35 -115 L51 -115 Q75 -115 85 -103 L108 -83",
            1.35,
        )
        shape("64c9ff", "M-111 -60 L-107 -74 -96 -78 -72 -102", 1.4)
        for _ in range(100):
            u = R(-89, 93)
            v = R(-75, -68)
            line(u, v, u + R(0.2, 3), v, "55d4e4ff", 0.6)


def highway():
    sky(277, 574, 90, 37, ["060f29", "254774", "866281", "f78e60"], "ffdf9e", "84a1c3")
    skyline(
        271, ["495980", "273863", "132443"], ["85deff", "ffb661", "ffef98"], 3, 1.24
    )
    for x, y, w in [(121, 87, 57), (654, 109, 35), (217, 128, 51), (842, 87, 68)]:
        rect(x, y, w, 270 - y, "152642")
        rect(x + 6, y - 11, w - 12, 14, "152642")
        line(x + w * 0.5, y, x + w * 0.5, y - 42, D, 2)
        light(x + w * 0.5, y - 42, "ff634d", 1.5, 11)
        for v in range(y + 3, 262, 7):
            for j in range(4):
                rect(
                    x + 3 + j * w / 4,
                    v,
                    w / 4 - 4,
                    2.7,
                    pick(["264d69", "20365a", "1e3961", "6094b1", "dd985a"]),
                )
        line(x + 2, y + 3, x + 2, 237, "a5b5e3", 1.2)
        line(x + 4, y - 2, x + w - 3, y - 2, "ff954f", 2)
    halo(450, 263, 520, 117, "77b6d7", 0.37)
    rect(0, 262, 960, 278, V(262, 540, "41566d", "182b4c", "0b1329"))
    reflect(263, 0.8, 0.47, 0.34)
    for _ in range(1900):
        x = R(0, 960)
        y = R(265, 540)
        oval(x, y, R(0.3, 5), R(0.13, 0.62), pick(["2390adc6", "4102081d", "1fc5d3e7"]))
    for sign in [-1, 1]:

        def P(dx, dy, t):
            return (445 + sign * dx * t, 260 + dy * t)

        if sign == 1:
            poly(
                V(281, 540, "485675", "202942", "11172a"),
                *P(290, 234, 0.05),
                *P(800, 234, 0.05),
                *P(800, 234, 1.4),
                *P(290, 234, 1.4),
            )
            for t in [0.18, 0.28, 0.44, 0.72, 1.16]:
                line(*P(290, 234, t), *P(610, 234, t), "8b081633", t * 2)
        for d in [282, 291] if sign == 1 else [492, 503]:
            poly(
                "b6bbd4d9",
                *P(d, 231, 0.04),
                *P(d + 5, 231, 0.04),
                *P(d + 5, 231, 1.42),
                *P(d, 231, 1.42),
            )
        for t in [0.045, 0.07, 0.12, 0.21, 0.37, 0.64, 1.1]:
            x, y = P(384, 230, t)
            wet(x, y, 176 * t, 32 * t, "ffb953", 0.63, 95)
        poly(
            V(260, 460, "314766", "0a1428"),
            *P(536, 188, 0.026),
            *P(536, 188, 1.26),
            *P(536, 242, 1.26),
            *P(536, 242, 0.026),
        )
        for j in [185, 216, 232]:
            poly(
                V(280, 488, "2e4b65", "101e32"),
                *P(536, j, 0.027),
                *P(536, j, 1.55),
                *P(536, j + 9, 1.55),
                *P(536, j + 9, 0.027),
            )
            line(*P(536, j, 0.033), *P(536, j, 1.55), "7893a4", 1.2)
        for t in [
            0.87,
            0.68,
            0.52,
            0.41,
            0.33,
            0.26,
            0.205,
            0.16,
            0.123,
            0.094,
            0.067,
            0.045,
            0.027,
        ]:
            x, y = P(536, 237, t)
            rect(x - 6 * t, y - 54 * t, 12 * t, 54 * t, K)
            rect(x - 5 * t, y - 46 * t, 10 * t, 8 * t, G)
        for t in [0.041, 0.068, 0.115, 0.2, 0.347, 0.61, 1.04]:
            x, y = P(532, 237, t)
            if x < 949 and x > 0:
                lantern(x, y, t * 1.27, -sign)
        for t in [0.052, 0.093, 0.16, 0.24]:
            x, y = P(229, 144, t)
            for m in [-1, 1]:
                light(
                    x + m * 38 * t,
                    y,
                    "ffe2a3" if sign == 1 else "ff312a",
                    1 + 6 * t,
                    16 + 76 * t,
                )
    for t in [0.04, 0.074, 0.13, 0.23, 0.41, 0.74, 1.32]:
        poly(
            V(260, 540, "fee9a2", "ffa733"),
            445 + 39 * t,
            260 + 217 * t,
            445 + 50 * t,
            260 + 217 * t,
            445 + 67 * t,
            260 + 300 * t,
            445 + 53 * t,
            260 + 300 * t,
        )
    for u in [208, 358]:
        wet(u, 374, 184, 55, "ff1623", 0.89, 370)
        wet(u, 383, 138, 31, "ff7142", 0.61, 150)
    halo(279, 303, 269, 52, "9fc7e9", 0.29)
    for x in [162, 402]:
        for j in range(85):
            oval(x + R(-48, 42), R(351, 391), R(0.5, 16), R(0.2, 3), "24a8d9ff", 0, 1.6)
    coupe(286, 389, 1.14)
    for x in [172, 386]:
        for j in range(78):
            xx = x + rr.gauss(0, 15)
            v = R(379, 399)
            line(xx, v, xx + R(-7, 1), v + R(-4, 0), "45b3ddfa", R(0.3, 0.97))
    # Near shoulder and the witness under the amber pool of light.
    lantern(930, 493, 1.47, -1, "ffb94a")
    wet(799, 427, 128, 116, "ffb54d", 0.52, 238)
    halo(796, 272, 176, 251, "ffca6b", 0.3)
    oval(775, 497, 100, 15, "99080d22", 0, 6)
    detective(771, 479, 1.22, "ffcd74", "ffa549", "road", tilt=-5)
    rain(1.12)


def palm(x, y, k, angle):
    with group(x, y, k, angle):
        shape("0a1328", "M-19 295 Q8 102 -7 0 L4 0 Q23 121 0 295")
        for i in range(9):
            with group(0, 0, pick([1, -1]) if i > 6 else (-1) ** i, R(-70, 53), 1):
                shape(
                    "0b1024",
                    "M-2 1 Q56 -70 128 7 Q104 -7 93 -8 L85 -16 88 -9 67 -13 54 -20 57 -12 33 -12 Q9 -7 0 4 Z",
                )
                for j in range(6):
                    u = 16 + j * 13
                    poly("0b1024", u, -19, u + 12, -21, u + 24, R(-9, 10))


def motel_sign():
    for x in [126, 190]:
        rect(x - 5, 90, 14, 322, H(x - 5, x + 9, K, "393042", K))
        line(x - 4, 179, x - 4, 347, "fa5052", 1.1)
        rect(x - 10, 385, 25, 24, "272035", 3)
    with group(157, 114, 1, -6):
        # midcentury roadside marquee
        poly("090e1f", -138, -47, 152, -57, 133, 51, -132, 57)
        shape("17203b", "M-145 -53 L153 -59 134 47 -136 47 Z", edge=("511933", 7))
        shape("ff3356", "M-140 -48 L147 -54 130 43 -131 43 Z", 7, 8)
        shape("ff5065", "M-140 -48 L147 -54 130 43 -131 43 Z", 4)
        shape("ffdbc4", "M-140 -48 L147 -54 130 43 -131 43 Z", 1.35)
        halo(0, 0, 214, 105, "ff2157", 0.56)
        text(0, 27, "MOTEL", 72, "c6184c", width=244, l=6)
        text(0, 25, "MOTEL", 72, "fff4dc", width=244)
        text(0, 25, "MOTEL", 72, "ffb59a", width=244, l=1.6)
        for i in range(14):
            x = i * 18 - 119
            light(x, 35, "ff9d48", 1.65, 7, 0.75)
            light(x, -40 - i * 0.38, "ff9064", 1.5, 7, 0.65)
        star(-89, -57, 48, "ff3567", 8)
        star(-89, -57, 30, G, 53)
        star(-89, -57, 37, "fffabc", 8)
        halo(-89, -57, 46, 46, "ff703c", 0.6)
        circ(-89, -57, 6, WHITE)
    with group(159, 191):
        rect(-95, -19, 190, 40, K, 6)
        rect(-91, -16, 182, 33, "2dc4c5", 4, 1.5)
        halo(0, 0, 131, 57, "18ffee", 0.27)
        text(0, 9, "VACANCY", 24, "85fff6", width=152)
        shape(
            "0a1022",
            "M-83 24 Q-46 68 57 48 L49 32 118 46 72 97 66 77 Q-51 92 -83 24 Z",
            edge=("ef2c58", 4),
        )
        shape(
            "ffcd95",
            "M-071 37 Q-35 72 61 53 L57 38 110 48 74 88 69 71 Q-40 88 -071 37 Z",
            1.7,
        )
        for i in range(11):
            u = -45 + i * 13
            light(u, 65 - (u - 25) ** 2 * 0.0028, "ff401f", 2.6, 13)
        halo(74, 59, 110, 49, "ff2155", 0.29)


def room(x, i):
    with group(x, 0):
        f = "ffa665" if i == 7 else "3d7290"
        rect(-205, 220, 168, 107, "131426", 2)
        rect(-200, 225, 158, 97, V(225, 322, f, "f9bf6a" if i == 7 else "314660"))
        if i == 7:
            halo(-127, 253, 138, 135, "ff8d3d", 0.33)
            circ(-134, 257, 16, "703444")
            shape(
                "733444",
                "M-164 318 L-161 283 Q-157 272 -139 271 L-126 270 Q-105 272 -100 289 L-97 318",
            )
            shape("723344", "M-153 254 L-146 236 -122 235 -115 254")
            oval(-134, 253, 26, 3, "6e3049")
        for j in range(11):
            y = 229 + j * 8
            if i == 7 and j in (3, 4, 5):
                line(-200, y, -42, y, "8b622038", 2)
            else:
                rect(-200, y, 158, 4, "88371836")
        rect(-115, 223, 6, 101, K)
        rect(-209, 323, 176, 7, "1b2137")
        rect(-202, 331, 80, 32, "141931")
        rect(-200, 332, 76, 27, "4b546d")
        for j in range(6):
            line(-195, 336 + 3 * j, -145, 336 + 3 * j, "17223b", 1.6)
        circ(-132, 342, 3, K)
        circ(-132, 351, 3, K)
        # Doors and light spilling through the gap
        rect(-11, 187, 106, 191, "12172b", 1)
        rect(-6, 191, 96, 186, "467889" if i == 7 else "253751")
        rect(
            -2,
            194,
            90,
            182,
            V(194, 377, "327e86", "134258", "102437")
            if i == 7
            else V(194, 377, "344d6a", "18192f"),
        )
        if i == 7:
            rect(83, 194, 5, 181, "ffda79")
            rect(-4, 372, 94, 5, I)
            halo(83, 292, 18, 155, "ffb339", 0.77)
            halo(45, 374, 98, 19, "ffbc45", 0.88)
        rect(10, 206, 62, 141, "182542", 2, 2)
        rect(17, 214, 48, 125, "6b57a4a5", 1, 1)
        text(40, 254, f"{i:02}", 31, "fff1bf", width=43)
        circ(40, 270, 2.7, K)
        circ(40, 269, 1, G)
        rect(65, 278, 10, 24, "071426", 2)
        circ(70, 293, 5, "e98a37")
        circ(69, 291, 3, I)
        rect(20, 166, 44, 16, K, 4)
        rect(25, 172, 34, 8, I, 3)
        poly(V(179, 314, "7effbc47", "00ffa34b"), 26, 179, 58, 179, 103, 314, -31, 314)
        halo(42, 177, 69, 71, "ffb644", 0.64)
        rect(26, 173, 32, 6, WHITE, 2)
        rect(118, 155, 18, 224, H(118, 136, K, "46405a", K))
        line(120, 165, 120, 373, "ea5470", 1)


def motel():
    sky(237, 357, 74, 33, ["0a1132", "59335d", "e47365"], "ffefab", "ff9d88")
    palm(47, 25, 1.19, -12)
    palm(296, 111, 0.57, 11)
    palm(430, 126, 0.5, 6)
    palm(925, 24, 0.85, -12)
    rect(0, 355, 960, 185, V(357, 540, "43304b", "201734", "101429"))
    with group():
        # perspective transform from the vanishing point on the left
        c.concat(
            sk.Matrix.MakeAll(
                0.705, 0, 0, -0.00048 * 282, 0.705, 282 * 0.295, -0.00048, 0, 1
            )
        )
        rect(0, 119, 890, 269, H(0, 850, "312641", "47435e", "152744"))
        for j in range(31):
            rect(0, 152 + 7.6 * j, 870, 0.8, "40040a1d")
        for i in range(4):
            room(-144 + 343 * i, 5 + i)
        rect(0, 377, 900, 21, V(377, 398, "8c6671", "58425a", "2d2439"))
        poly("cfffb84f", 540, 377, 627, 377, 611, 398, 498, 398)
        rect(0, 396, 900, 11, "0f1528")
        rect(0, 125, 900, 38, V(125, 163, "571833", "d02d4b", "681b35"))
        rect(0, 122, 900, 6, K)
        rect(0, 130, 900, 5, "ff8b77")
        rect(0, 134, 900, 1.5, "ffdd9b")
        rect(0, 156, 900, 3, "ff3764")
        rect(0, 158, 900, 1.2, "ffa480")
        rect(0, 162, 900, 13, "141225")
        rect(0, 143, 900, 15, "68ff0052", 0, 0, 15)
        for j in range(0, 900, 5):
            line(j, 149, j + 2, 149, "ff7793", 0.9)
        for j in range(40, 900, 103):
            rect(j, 161, 19, 7, "fff4ad", 3)
            halo(j + 10, 165, 60, 60, "ff7e42", 0.6)
        for j in range(0, 901, 22):
            rect(j, 91, 2.7, 30, "11172c")
        rect(0, 89, 900, 5, K)
        rect(0, 92, 900, 1.1, "ff8666")
    # Mirror in the parking lot
    reflect(370, 0.96, 0.64, 1.12, slope=0.06)
    poly(V(402, 509, "87ffb440", "00ffb440"), 466, 401, 606, 411, 555, 510, 243, 509)
    for x in [-129, 234, 640, 1150]:
        line(414 + (x - 414) * 0.49, 428, x, 564, "8abad2c8", 4)
    wet(428, 387, 168, 78, "ff9446", 0.77, 238)
    wet(499, 392, 137, 33, "ffd467", 0.62)
    wet(837, 428, 119, 40, "ff4b60", 0.7)
    for x in [64, 163, 224]:
        wet(x, 395, 163, 59, "ff2358", 0.73, 140)
    wet(168, 425, 96, 69, "1bfdfa", 0.55)
    motel_sign()
    for x in [133, 198]:
        oval(x, 410, 27, 3, "7f060819")
    halo(685, 221, 306, 291, "52c2c3", 0.19)
    detective(716, 496, 1.5, "ff9378", "76faf2", look=-1, tilt=-5)
    rain(0.7)


def crane(x, y, k, f):
    with group(x, y, k):
        for i in [0, 88]:
            line(i, 0, 37 + i * 0.36, -160, f, 8)
            rect(i - 10, -9, 29, 9, f)
            rect(i, -8, 11, 4, "79393c")
        rect(8, -75, 72, 12, f)
        rect(0, -167, 116, 18, f)
        line(46, -163, 47, -226, f, 7)
        rect(71, -182, 24, 15, f)
        rect(77, -180, 16, 7, "ffc872")
        for i in range(2):
            line(-121 + 41 * i, -163, 46, -225 + 14 * i, f, 2)
            line(47, -225, 124 - 14 * i, -163, f, 2)
        rect(-134, -163, 273, 4, f)
        rect(-134, -150, 273, 4, f)
        for i in range(-133, 139, 16):
            line(i, -162, i + 8, -150, f, 1.8)
            line(i + 8, -150, i + 16, -162, f, 1.8)
        line(-106, -149, -106, -74, f)
        line(-93, -149, -93, -74, f)
        rect(-111, -75, 24, 5, f)
        light(47, -227, "ff5321", 2, 13)


def freight(x, y, w, h, f, tag=False):
    with group(x, y, w / 106, 0, h / 43):
        rect(0, 0, 106, 43, K)
        rect(1, 1, 104, 41, f)
        for u in range(6, 104, 6):
            rect(u, 5, 2.8, 33, "4e060b22", 0.6)
            rect(u + 2, 5, 1, 33, "38fff6cb")
        rect(1, 2, 103, 2, "61ffffca")
        rect(1, 39, 103, 3, "62030922")
        for i in [2, 100]:
            for j in [2, 38]:
                rect(i, j, 4, 3, D)
        if tag:
            rect(18, 7, 70, 29, "ffc349", 1)
            compass(37, 21, 10, K)
            text(66, 31, "07", 26, K, width=31)
        else:
            rect(8, 8, 18, 4, "89ffeec7")
            rect(8, 14, 10, 1, "7ae9ffff")
            for j in range(5):
                line(86, 26 + 2 * j, 98, 26 + 2 * j, "75e5d6a3", 0.6)


def ship():
    # pilothouse, decking and navigation
    rect(370, 242, 144, 32, "192338")
    rect(399, 169, 79, 81, V(163, 244, "94bab5", "32607a"))
    rect(391, 157, 95, 23, K)
    for i in range(6):
        rect(395 + 15 * i, 162, 11, 12, V(162, 174, "fffdd1", "ffaf35"))
    rect(386, 153, 105, 6, "1a2439")
    for j in range(3):
        rect(391, 197 + 20 * j, 95, 5, "111a2b")
        for i in range(6):
            rect(402 + 13 * i, 186 + 20 * j, 7, 6, pick([K, "ffc45e", K]))
    for x in [391, 484]:
        line(x, 155, x, 237, "192d40", 2)
        for j in range(3):
            light(x, 204 + 20 * j, "ff9b2d", 1.65, 17)
    rect(374, 185, 20, 59, D)
    rect(374, 193, 20, 11, "b33e37")
    rect(374, 185, 20, 4, K)
    line(437, 154, 437, 110, K, 3)
    line(414, 146, 460, 146, K, 3)
    line(423, 128, 451, 128, K, 2)
    line(437, 117, 394, 152, D)
    line(437, 117, 480, 152, D)
    line(455, 146, 455, 133, D, 2)
    light(437, 109, "ff3322", 2, 13)
    light(415, 146, I, 2, 15)
    light(460, 146, I, 2, 15)
    halo(429, 166, 94, 30, "ffac35", 0.46)
    for j in range(2):
        for i in range(4 if j == 0 else 3):
            freight(
                492 + 94 * i,
                226 - 38 * j,
                94,
                38,
                ["245b68", "a5442e", "6c3337", "293d54", "2d526c", "783334", "216468"][
                    i + j * 4
                ],
            )
    freight(492, 150, 94, 38, "784345")
    # lifting harness, machinery and the marked crate
    for x in [615, 688]:
        line(x - 4, 40, x, 113, K, 1.2)
        line(x + 4, 40, x, 113, K, 1.2)
    rect(596, 110, 112, 6, K, 1)
    freight(597, 116, 110, 45, "ec8f1d", True)
    for x in [602, 702]:
        light(x, 113, G, 2, 18)
    halo(648, 137, 120, 76, "ff9725", 0.22)
    for i in range(8):
        x = 774 + i * 18
        line(x, 251 - i * 3, x, 234 - i * 3, D, 1.6)
    line(775, 234, 908, 211, D, 1.8)
    line(901, 216, 901, 163, K, 2)
    line(894, 175, 908, 175, D, 2)
    light(901, 163, "ffe5b5", 2.5, 22)
    hull = "M339 245 L407 249 757 249 Q855 242 931 219 Q902 260 895 287 L881 315 395 315 Q347 302 339 245 Z"
    shape(V(222, 318, "233051", "101c34", "061323"), hull, edge=(K, 2))
    with clip(hull):
        shape(
            V(283, 319, "b34c32", "4b2635"),
            "M339 293 Q747 319 917 277 L920 321 342 321",
        )
        shape("3b5563", "M335 246 L760 253 Q850 245 934 222", 2.6)
        poly("2702091b", 895, 220, 894, 294, 847, 299)
        for x in range(369, 890, 33):
            line(x, 255, x, 308, "4805061d", 0.5)
    for i in range(9):
        circ(386 + i * 14, 270, 2.8, "080e19")
        circ(386 + i * 14, 269, 1.8, pick([I, "3b5b75", "14203d"]))
    for x in [364, 491, 583, 739, 837, 876]:
        glowh = "ff782d"
        light(x, 249 - max(0, x - 753) * 0.14, glowh, 1.7, 15)
    rect(890, 242, 15, 8, K, 4)
    line(897, 245, 890, 256, "b0805f", 2)
    with group(787, 269, 1, -4):
        compass(-93, -6, 12, "ffbd5c")
        text(-2, 0, "NORTH STAR", 18, "ffefc3", width=139)


def port():
    if bright:
        rect(0, 0, 960, 540, V(0, 306, "76cacf", "faefbd"))
        circ(314, 86, 53, "ff6246")
        clouds()
    else:
        sky(
            275,
            312,
            92,
            49,
            ["03122b", "105673", "2299a1", "acc5a4"],
            "ffe6a7",
            "68b6be",
        )
    skyline(
        272,
        (["b6cbb2", "91b6a7", "5d928d"] if bright else ["358896", "266882", "154260"]),
        ["ffb454", "fae5a3", "75ffff"],
        2,
        0.76,
    )
    halo(256, 224, 320, 76, "48dbbc", 0.48)
    for x, k in [(102, 0.82), (547, 0.7), (810, 0.91), (953, 0.79)]:
        crane(x, 273, k, "154059")
    for i in range(4):
        with group(372 + i * 23, 85 + (i % 2) * 13, i * 0.15 + 0.54, -12 + i * 8):
            shape("0c2134", "M-12 -4 Q-3 -6 0 2 Q5 -4 10 -2 Q4 -2 0 6 Q-5 -2 -12 -4")
    # Foreground gantry
    for x in [759, 874]:
        line(x, 0, x - 33, 258, "0a2337", 12)
        line(x + 4, 1, x - 28, 258, "16415b", 2)
    rect(708, 66, 188, 12, "0b2234")
    line(768, -6, 547, 30, K, 3)
    line(800, -5, 683, 29, K, 2)
    rect(536, 30, 437, 6, K)
    rect(536, 48, 437, 5, K)
    for x in range(536, 955, 18):
        line(x, 35, x + 17, 48, K, 3)
        line(x, 49, x, 33, K, 1.5)
    rect(601, 38, 103, 14, K)
    rect(706, 52, 32, 20, "172d40")
    rect(708, 53, 17, 9, "ffba4a")
    for x in [543, 622, 700, 845, 939]:
        light(x, 53, "ffc56b", 2.6, 26)
    for x in [622, 700]:
        poly(
            V(54, 179, "6dfff09c", "00ffea80"),
            x - 4,
            54,
            x + 4,
            54,
            x + 52,
            179,
            x - 55,
            179,
        )
    for x in range(6, 960, 17):
        light(x, 266 + R(-5, 4), pick([G, "f7995d", "adffff"]), 1.4, 14)
    rect(0, 271, 960, 269, V(271, 540, "156379", "0c3854", "081427"))
    reflect(271, 0.96, 1.04, 1.44)
    wet(302, 271, 187, 47, "ffeb95", 0.95, 290)
    for x in [68, 152, 337, 945]:
        wet(x, 273, 157, 13, "ff9449", 0.75)
    ship()
    reflect(315, 0.66, 0.96, 1.15)
    for i in range(1600):
        x = R(0, 960)
        y = R(316, 540)
        u = (y - 291) / 240
        oval(
            x,
            y,
            R(1, 21) * u,
            R(0.25, 1.05) * u,
            pick(["57000316", "4511667b", "5443beba", "2b94ddeb"]),
        )
    for x in [393, 434, 488, 651, 842, 897]:
        wet(x, 318, R(112, 213), 23, "ff9736", 0.73, 121)
    for x in range(407, 889, 9):
        oval(x, 315 + R(-1, 3), R(1, 9), R(0.5, 1.7), "9e080f21")
    # Pier boards fading out over the water
    with clip((0, 344, 401, 344, 784, 540, 0, 540)):
        rect(0, 344, 790, 200, V(344, 540, "80624c", "352d36", "161523"))
        for i in range(11):
            y = 344 + 8 * i + i * i * 1.41
            line(0, y, 790, y, "110f1c", 1 + i * 0.34)
            line(0, y + 2, 789, y + 2, "aa986d56", 0.8)
            for j in range(50):
                xx = R(-36, 742)
                yy = y + R(2.5, 9 + 2.5 * i)
                line(
                    xx,
                    yy,
                    xx + R(3, 60),
                    yy,
                    pick(["38070c20", "403f1b12", "32644834", "4694705b"]),
                    R(0.5, 1.5),
                )
            for x in [42, 379 + (y - 344) * 1.93]:
                oval(x, y + 6, 2, 1.5, K)
        halo(315, 380, 187, 98, "ffa954", 0.37)
    line(401, 344, 784, 540, "efad60", 2)

    def bollard(x, y, k):
        with group(x, y, k):
            oval(0, 0, 41, 8, "7c000211")
            rect(-24, -8, 48, 11, K, 3)
            rect(-16, -67, 32, 62, H(-16, 16, "384156", "172134", K))
            rect(-23, -68, 46, 12, K, 4)
            oval(0, -68, 22, 5, "695043")
            oval(0, -69, 22, 4, "dda170", 1)
            for j in range(3):
                rect(
                    -17,
                    -45 + 5 * j,
                    34,
                    4,
                    H(-17, 17, "996646", "ffc56b", "aa6335"),
                    1.7,
                )

    shape(K, "M400 338 Q505 418 571 404", 7)
    shape("ad784c", "M400 336 Q505 416 571 402", 2.3)
    bollard(396, 369, 0.85)
    bollard(578, 451, 1.24)
    if bright:
        inks.clear()
    detective(213, 472, 1.23, "ffd687", "6ed7e2", "dock", tilt=4)
    shape(K, "M-30 510 Q38 475 90 397", 12)
    shape("875243", "M-30 508 Q38 473 89 395", 4)
    bollard(76, 446, 1.38)


def wall(right):
    with group(960 if right else 0, 0, -1 if right else 1, 0, 1):
        # Narrowing course of masonry, pipes and steel fire escapes
        with group():
            c.concat(
                sk.Matrix.MakeAll(496 * 0.003, 0, 0, 253 * 0.003, 1, 0, 0.003, 0, 1)
            )
            rect(0, -800, 1030, 1276, H(0, 1030, "0a1028", "21284a", "334472"))
            for j in range(-44, 29):
                y = j * 17
                for i in range(-1, 21):
                    u = 50 * i + 25 * (j % 2)
                    rect(
                        u,
                        y,
                        48,
                        15,
                        pick(
                            [
                                "10030b16",
                                "16070817",
                                "26040a24",
                                "1c904766",
                                "1124628c",
                                "240c0a33",
                            ]
                        ),
                        0.7,
                    )
            rect(0, 438, 1030, 42, "0c1635")
            rect(0, 430, 1030, 9, "273252")
            for x in [60, 362, 670, 964]:
                for y in [-371, -133, 96]:
                    window = pick(["253354", "254679", "0d172e", "f29b52"])
                    rect(x, y, 115, 168, K)
                    rect(x + 7, y + 8, 102, 151, V(y, y + 162, window, "2a3057"))
                    for j in range(8):
                        rect(x + 7, y + 10 + j * 8, 102, 4, "6711112a")
                    rect(x + 54, y, 7, 160, K)
                    rect(x, y + 75, 113, 7, K)
                    rect(x - 7, y + 162, 130, 9, "333458")
                    if window == "f29b52":
                        halo(x + 56, y + 40, 133, 158, "ff7929", 0.26)
            for x in [299, 867]:
                rect(x, -700, 24, 1161, H(x, x + 24, "14122f", "2b3d6a", K))
                for y in range(-635, 460, 119):
                    rect(x - 2, y, 28, 11, K)
                    rect(x - 2, y, 28, 2, "465376")
            for y in [318, 333, 338]:
                rect(0, y, 1030, 4, "090d21")
            if right:
                for x in (219, 245):
                    rect(x, -700, 12, 1174, "060b20")
                for x in range(515, 1031, 200):
                    rect(x, 189, 91, 102, "121833")
                    for i in range(9):
                        rect(x + 5, 195 + i * 10, 80, 4, "41496e")
                for y in (29, -218):
                    rect(35, y, 810, 20, "070c21")
                    for x in range(34, 840, 24):
                        rect(x, y - 106, 5, 110, "080f25")
                    rect(33, y - 112, 813, 7, "080d21")
                rect(91, 32, 7, 404, "0c1125")
                rect(168, 32, 7, 404, "090e23")
                for i in range(15):
                    rect(94, 45 + i * 27, 78, 6, "090e23")
            else:
                rect(13, 177, 99, 280, "101328")
                rect(25, 184, 81, 267, V(184, 445, "314462", "151834"))
                for y in [219, 345]:
                    rect(34, y, 61, 76, "0c162d", 2, 2)
                circ(88, 330, 7, "6a637b")
                for y in [115, 160]:
                    rect(116, y, 180, 8, "080d24")
        poly("070e21", 0, 468, 376, 306, 375, 317, 0, 498)
        line(0, 468, 375, 306, "475180", 2)
        line(0, 496, 375, 317, "242b49", 2)
        line(338, 0, 338, 328, K, 4)
        poly("101634", 326, 118, 400, 143, 400, 152, 326, 130)
        for x in range(330, 402, 9):
            line(x, 121 + (x - 330) * 0.32, x, 78 + (x - 330) * 0.47, "0b1324", 2)
        line(329, 78, 401, 111, "0b1324", 4)
        line(399, 144, 344, 189, "070e23", 5)


def cat(x, y):
    with group(x, y):
        shape(
            "05081a",
            "M-23 -1 Q-27 -6 -18 -10 Q-25 -35 -4 -50 L-5 -69 4 -62 Q11 -64 17 -62 L26 -70 23 -51 Q21 -43 15 -42 L17 -5 Q23 -4 22 0 Z",
        )
        shape("05081a", "M-13 -4 Q-37 -2 -40 -21 C-44 -41 -59 -33 -57 -24", 7)
        shape("547895", "M-18 -26 Q-16 -41 -5 -49 L-5 -68 4 -62", 1.2)
        for u in [4, 16]:
            oval(u, -54, 3, 1.8, "ffc869")
            halo(u, -54, 9, 8, "ffc440", 0.4)
            line(u, -55, u, -53, K, 0.9)


def alley():
    sky(310, 493, 71, 33, ["050f2d", "283d82", "6079ae", "ffa477"], "b2efff", "aebff3")
    skyline(307, ["3e528b", "243268", "172246"], ["5de5ff", "ffa955", "f8f6bd"], 1, 1)
    halo(483, 282, 191, 146, "80caff", 0.59)
    for x in [367, 614]:
        line(x, 313, x, 149, K, 7)
        line(x, 155, x + 25, 155, K, 5)
    for i in range(5):
        a = R(-45, 125)
        e = R(40, 135)
        shape("0b1022", (0, a, 80, a), 2)
        if i == 2:
            a = 13
            e = -40
        shape("0b1022", f"M130 {a} Q445 {R(110, 335)} 832 {e}", R(1.2, 3.3))
    for x in [398, 569, 603]:
        light(x, 279, G, 2, 18)
    with clip((330, 239, 627, 239, 627, 313, 330, 313)):
        for i in range(245, 704, 13):
            for k in [-1, 1]:
                line(i, 234, i + 62 * k, 313, "b00d1937", 0.8)
        for x in [382, 545, 599]:
            line(x, 227, x, 313, "151c39", 6)
        line(344, 237, 632, 237, "0d1e39", 3)
        line(346, 301, 632, 301, "121d44", 3)
    rect(0, 308, 960, 232, V(301, 540, "40547d", "1b2243", "0a1028"))
    reflect(308, 1, 0.53, 0.55)
    for x in [392, 573]:
        wet(x, 309, 147, 17, "ffae5b", 0.65, 63)
    wet(498, 309, 231, 38, "729df0", 0.56, 203)
    for x in [-730, -305, 130, 602, 960, 1270, 1745]:
        line(488 + (x - 488) * 0.23, 308, x, 540, "99091223", 1.3)
    for y in [319, 333, 359, 393, 456, 531]:
        line(0, y, 960, y, "850c0e20", 1.5)
    for i in range(490):
        x = R(111, 870)
        y = R(320, 540)
        oval(
            x,
            y,
            R(1, 9),
            R(0.2, 1.3),
            pick(["3e12152d", "332f527f", "30353e68", "24a5ade3"]),
        )
    wall(False)
    wall(True)
    halo(476, 274, 279, 148, "83b7fa", 0.22)
    # Cool projecting wayfinding sign and reflected light
    with group(97, 166, 0.9, -3):
        rect(-92, -31, 188, 68, K, 6)
        rect(-88, -27, 180, 58, "0a2735", 5)
        rect(-86, -25, 176, 53, "12d8d7", 4, 2)
        halo(0, 0, 226, 160, "00ffe1", 0.35)
        rect(-86, -25, 176, 53, "4cfdeb", 4, 1.4)
        text(-22, 16, "EXIT", 40, "bafffd", width=93)
        line(39, 1, 70, 1, "93ffeb", 5)
        shape("93ffeb", (58, -10, 71, 1, 58, 13), 5)
    halo(160, 263, 168, 197, "15dedc", 0.17)
    wet(126, 422, 143, 70, "0adbe5", 0.59, 161)
    # Bin against the wall, crates and a small witness
    with group(715, 346):
        poly("0d172a", -34, -74, 78, -90, 119, -77, 120, 21, 79, 28, -34, 0)
        poly(V(-71, 33, "233d52", "10142a"), -33, -70, 65, -53, 65, 25, -33, 0)
        for i in range(4):
            x = -25 + i * 24
            line(x, -61 + 4 * i, x, -9 + 5 * i, "111e36", 6)
        poly("090e1e", -41, -86, 72, -99, 128, -80, 66, -61, -41, -77)
        line(-40, -84, 66, -65, "627ba1", 2)
        rect(-40, -78, 6, 76, "2c3f62")
        rect(16, -35, 23, 11, "ab8144")
        rect(18, -34, 19, 3, K)
        cat(4, -83)
        for x in [-20, 60, 104]:
            circ(x, 7 + (x + 20) * 0.23, 7, K)
    for i in range(6):
        x = 840 + R(-29, 64)
        y = R(352, 410)
        oval(x, y, 35, 28, "070c1e")
        poly("070c1e", x - 9, y - 24, x + 13, y - 44, x - 6, y - 41, x + 6, y - 22)
        shape("2c3253", f"M{x - 32} {y} Q{x - 28} {y - 26} {x} {y - 27}", 1.7)
    # Footprints
    for i in range(7):
        u = i / 7
        with group(
            480 + 135 * u + (-1) ** i * 15 * u,
            322 + 106 * u,
            0.26 + u * 0.87,
            -18,
            0.11 + u * 0.48,
        ):
            rect(-7, -20, 15, 24, "99080614", 6)
            rect(-7, 8, 15, 10, "a8090b1a", 3)
            for j in range(3):
                line(-6, -12 + 5 * j, 5, -12 + 5 * j, "523e5680", 1)
    halo(306, 313, 195, 215, "6079bb", 0.28)
    detective(280, 480, 1.2, "5efaff", "ffbf52", "alley", 1, 10)
    # shaft tangent to the lit pool
    x = 280 + (67 + 31 * math.cos(math.radians(12))) * 1.2
    y = 480 + (-103 + 31 * math.sin(math.radians(12))) * 1.2
    shape(
        lin(x, y, 804, 477, "96ffe8a7", "28ffe6ae", "3effd58b"),
        (x, y - 11, x, y + 12, 679, 491, 851, 416),
        0,
        2,
    )
    halo(x, y, 76, 85, "ffdd75", 0.83)
    oval(x, y, 4, 12, "ffffce")
    with group(741, 453, 1, -6):
        halo(0, 0, 244, 93, "ffae31", 0.59)
        oval(0, 0, 152, 43, "84ffe093", 0, 5)
        oval(0, 0, 150, 41, "51fff4ad")
        oval(6, 6, 76, 27, "78190f23", 0, 6)
        with group(0, 0, 1, -4):
            poly("5e2425", -74, -30, 62, -30, 85, 28, -78, 29)
            shape(
                lin(-29, -24, 0, 42, "ffd068", "fff8c6"),
                (-73, -34, 64, -34, 84, 25, -78, 25),
                edge=("ffcf76", 2),
            )
            shape("ce7d37", (-76, 24, 0, -11, 81, 24, 0, -7))
            poly("c87835", -73, -33, -1, 13, 64, -33)
            poly("ffdf87", -73, -34, -2, 7, 64, -34)
            line(-72, -34, 63, -34, I, 2)
            oval(-1, 6, 15, 10, "9a3923")
            oval(-2, 3, 15, 10, "c32b20")
            oval(-2, 3, 11, 8, "881c22", 1.5)
            compass(-2, 3, 6.3, "ffb145")
    for i in range(70):
        u = R(0.04, 0.86)
        circ(
            x + u * 349, y + u * R(57, 115), R(0.1, 1.2), alpha("fff2bf", R(0.08, 0.7))
        )


def copter(x, y, k):
    with group(x, y, k, 7):
        poly(V(16, 248, "85ffebaf", "04ffdfad"), 19, 13, 27, 14, 246, 237, 112, 220)
        shape(
            K,
            "M-18 -7 Q-10 -17 6 -16 C28 -15 34 4 32 9 Q30 15 16 15 L-6 15 Q-14 15 -23 2 L-66 -5 -71 -21 -66 -20 -59 -11 Z",
        )
        shape("a26760", "M12 -11 Q22 -9 28 3 L13 2 Z")
        rect(-6, -10, 14, 11, "644258", 2)
        rect(-14, -18, 20, 4, K, 1)
        line(-3, -23, -3, -14, K, 2)
        oval(-3, -23, 68, 1.6, K)
        line(-70, -15, -59, -3, K, 2)
        line(-59, -15, -70, -3, K, 2)
        for u in [-6, 13]:
            line(u, 13, u + 4, 22, K, 2)
        shape(K, "M-15 22 L23 22 Q29 22 30 18", 2)
        light(-69, -19, "ff2927", 2.5, 14)
        light(24, 14, "ffc461", 2.7, 21)


def bridge():
    # Parallel suspension spans, alternating illumination of the road deck
    for shift in (-13, 0):
        with group(shift, 0):
            f = "45304b" if shift else "1a1833"
            for j, (x, y) in enumerate([(484, 73), (855, 99)]):
                rect(x - 23, 307, 46, 60, f, 3)
                rect(x - 16, 286, 32, 50, f)
                for u in [-11, 11]:
                    poly(f, x + u - 5, y, x + u + 4, y, x + u + 7, 331, x + u - 7, 331)
                    line(x + u + 3, y + 1, x + u + 6, 287, "9d4750", 1)
                    rect(x + u - 6, y, 12, 10, f)
                    rect(x + u - 7, y + 21, 14, 7, f)
                    if not shift:
                        light(x + u, y, "ff5836", 1.7, 12)
                for t in range(y + 13, 277, 35):
                    rect(x - 9, t, 18, 4, f)
                    line(x - 7, t, x + 7, t + 34, f, 2.9)
                    line(x + 7, t, x - 7, t + 34, f, 2.5)
            for x0, u0, x1, u1 in [
                (-66, 109, 484, 80),
                (484, 80, 855, 106),
                (855, 106, 1258, 128),
            ]:

                def wire(t):
                    return u0 + (u1 - u0) * t + 566 * t * (1 - t)

                for i in range(38):
                    t = i / 38
                    x = x0 + t * (x1 - x0)
                    y = wire(t)
                    line(x, y, x + (x1 - x0) / 38, wire(t + 1 / 38), f, 2.8)
                    line(x, y, x, 277, "ba231c37", 1.05)
                    if not shift:
                        light(x, y - 1, "ffb75d", 1.35, 7, 0.75)
    rect(0, 273, 960, 18, "171729")
    line(0, 274, 960, 274, "bb6655", 1.8)
    line(0, 288, 960, 288, "421f39", 2)
    for x in range(8, 960, 16):
        line(x, 276, x + 8, 286, "482845", 1.55)
        line(x + 8, 286, x + 16, 276, "482845", 1.55)
        if x % 48 == 8:
            line(x, 272, x, 260, K, 1.4)
            line(x, 260, x + 5, 260, K, 1)
            light(x + 5, 260, "ffac56", 1.6, 14)
        if rand() < 0.75:
            line(x, 271, x + R(2, 13), 271, pick([G, "ffedd1", "ff3f2e"]), 1.4)


def suitcase(x, y, k):
    with group(x, y, k):
        oval(0, 0, 182, 10, "c1060817", 0, 5)
        oval(0, 0, 145, 5, "fd04071b")
        for u in [-112, 112]:
            rect(u - 16, -10, 32, 12, K, 3)
        # Handle and dark leather grain
        rect(-53, -185, 106, 65, K, 12, 17)
        rect(-53, -185, 106, 65, "704448", 12, 9)
        rect(-52, -188, 104, 66, "ce8560", 12, 1.9)
        for u in [-53, 53]:
            rect(u - 13, -159, 26, 12, "090f20", 3)
            rect(u - 10, -160, 20, 4, G, 1)
        rect(-155, -151, 310, 149, K, 17)
        rect(
            -150,
            -148,
            300,
            142,
            V(-148, -9, "785060", "462e42", "201a32", "151127"),
            14,
        )
        rect(-146, -143, 292, 132, "cb8355", 11, 1.2)
        rect(-138, -136, 276, 117, "68414d", 9, 1)
        rect(-150, -109, 300, 8, "0a0a1b")
        line(-146, -101, 146, -101, "bd7054", 1.4)
        metal = V(-149, -9, "ffd48c", "eb9f47", "965338", "ffb74c")
        for sign in [-1, 1]:
            with group(0, 0, sign, 0, 1):
                shape(
                    metal,
                    "M119 -148 L139 -148 Q151 -147 151 -134 L151 -120 Q133 -119 119 -148 Z",
                    edge=(K, 1.8),
                )
                shape(
                    metal,
                    "M119 -9 Q133 -35 151 -35 L151 -20 Q149 -8 138 -8 Z",
                    edge=(K, 1.8),
                )
                for a in [-138, -20]:
                    circ(142, a, 2, "6c3836")
                rect(71, -145, 32, 135, "362233", 3)
                rect(75, -146, 23, 135, "6c3e43", 4)
                for j in range(16):
                    rect(78, -141 + 8 * j, 1.4, 4, "bc7753", 0.4)
                rect(66, -121, 42, 35, K, 4)
                rect(69, -120, 36, 31, V(-121, -87, "ffe69b", "e69a48", "a95733"), 3)
                rect(73, -117, 28, 13, "ffd379", 2)
                rect(75, -114, 24, 7, "513338", 2)
                for j in range(3):
                    line(79 + j * 8, -113, 79 + j * 8, -108, G, 1.8)
                circ(87, -97, 3.3, K)
                line(87, -98, 87, -93, K, 2.4)
        compass(0, -117, 13, "eaa55e")
        rect(-36, -89, 72, 54, "1f172a", 5)
        rect(-34, -87, 68, 50, "b8754e", 4, 1.7)
        text(0, -48, "07", 39, "f7b460", width=50)
        for i in range(64):
            x = R(-125, 125)
            v = R(-136, -18)
            line(x, v, x + R(1, 6), v - R(0.3, 1.4), "2bfac9a1", 0.67)


def contact():
    # Gloved courier entering from beyond frame
    with group(708, 314, 1, -16):
        shape(
            V(-54, 46, "37334b", "191936", "0a0d1e"),
            "M52 -29 Q148 -43 328 -57 L340 59 Q285 65 154 43 L57 34 Z",
            edge=("060916", 4),
        )
        shape("f39553", "M55 -28 Q143 -41 321 -56", 2.5)
        shape("201d33", "M78 33 L144 7 114 22 210 13 177 45 Z")
        rect(27, -25, 36, 54, V(-26, 30, "ffdda4", "dac0a8", "735c6d"), 4)
        line(55, -28, 55, 32, K, 5)
        for j in range(3):
            circ(70 + j * 13, 20, 4.7, K)
            circ(69 + j * 13, 19, 2, "bf835e")
        # rounded mitten consistent with the detective's hands
        rect(17, -20, 17, 43, K, 6)
        line(24, -18, 23, 19, "bd7855", 1.4)
        shape(
            V(-32, 32, "444059", "22263c", "101124"),
            "M38 -19 Q17 -40 -18 -26 Q-37 -17 -32 10 Q-28 33 2 33 Q26 33 38 18 L44 -12 Z",
            edge=("060a17", 3.5),
        )
        shape("f6a55b", "M40 -16 Q19 -40 -18 -25 L-25 -20", 2)
        shape(
            "171829", "M-28 1 Q-11 -9 1 1 Q6 7 -3 11 L-20 12 Q-34 10 -28 1", edge=(K, 2)
        )
        shape("786576", "M-24 0 Q-9 -5 -1 1", 1.3)


def handoff():
    sky(
        329,
        688,
        124,
        58,
        ["191339", "66335d", "d55458", "ffa755", "e88640"],
        "ffbf59",
        "fd9569",
    )
    skyline(
        337, ["aa4252", "643353", "30223f"], ["ffa64b", "ffe69a", "ff6d5f"], 4, 1.04
    )
    halo(641, 260, 472, 144, "ff8237", 0.44)
    bridge()
    copter(411, 52, 0.65)
    rect(0, 328, 960, 212, V(328, 540, "873447", "241d38", "090e23"))
    reflect(328, 1.08, 0.96, 1.15)
    for x in [89, 378, 533, 651, 781, 935]:
        wet(x, 329, 129, 24, "fc8037", 0.63, 120)
    # Out-of-focus background under the rooftop
    bg = surf.makeImageSnapshot()
    pp = sk.Paint(ImageFilter=sk.ImageFilters.Blur(0.84, 0.84))
    c.save()
    c.resetMatrix()
    c.drawImage(bg, 0, 0, sk.SamplingOptions(), pp)
    c.restore()
    rect(0, 411, 960, 129, V(411, 540, "572c46", "1e172c", "0c0f20"))
    rect(0, 411, 960, 8, "d57351")
    rect(0, 422, 960, 8, K)
    for x in range(-10, 961, 116):
        rect(x, 430, 4, 112, K)
    poly(
        V(443, 540, "864357", "372539", "161423"),
        406,
        439,
        960,
        439,
        960,
        540,
        295,
        540,
    )
    line(406, 439, 960, 439, "eb9566", 2)
    for j in range(315):
        x = R(435, 960)
        v = R(444, 540)
        oval(x, v, R(0.5, 3.5), R(0.3, 0.72), "45140d24")
    halo(647, 463, 271, 49, "ff984d", 0.33)
    suitcase(708, 503, 1)
    contact()
    detective(219, 653, 2.275, "fa945f", "ffcf77", "file", 1, 4)


@contextmanager
def palette(**colors):
    inks.update(colors)
    try:
        yield
    finally:
        inks.clear()


def clouds():
    for x, y, k in [
        (74, 64, 0.85),
        (378, 102, 0.66),
        (734, 38, 0.57),
        (905, 127, 0.94),
        (176, 149, 0.33),
    ]:
        with group(x, y, k):
            shape(
                "cafff7de",
                "M-122 19 Q-90 13 -70 12 Q-64 -4 -42 1 C-28 -37 24 -36 38 -3 Q67 -11 79 12 L134 18 Z",
            )
            line(-37, 26, 140, 26, "8ffffee1", 2)


def cactus(x, y, k):
    with group(x, y, k):
        for f, w in [("244c47", 18), ("448052", 12), ("8eb456", 4)]:
            line(0, 0, 0, -128, f, w)
            shape(f, "M-36 -98 L-36 -71 Q-36 -54 0 -54", w * 0.81)
            shape(f, "M33 -78 L33 -42 Q33 -29 2 -29", w * 0.72)
        for i in range(17):
            line(-8, -9 - i * 7, -11, -11 - i * 7, "234637", 1)


def canyon():
    rect(0, 0, 960, 540, V(0, 282, "23adae", "91dccc", "ffe99e"))
    circ(578, 114, 73, "fff4bd")
    clouds()
    for i in range(3):
        pts = [-15, 293]
        for x in range(-15, 1002, 44):
            pts.extend([x, R(163, 219) + i * 21])
        poly(["e9ab72", "d87b54", "bd5440"][i], *pts, 1000, 296)
    for x, y, k in [
        (40, 269, 1.22),
        (222, 277, 0.65),
        (840, 268, 1.3),
        (665, 273, 0.63),
    ]:
        with group(x, y, k):
            poly(
                "b94635",
                -177,
                0,
                -75,
                -54,
                -60,
                -89,
                -51,
                -99,
                -47,
                -155,
                28,
                -155,
                33,
                -146,
                48,
                -147,
                54,
                -79,
                73,
                -46,
                170,
                0,
            )
            poly(
                "f2773c",
                -177,
                0,
                -75,
                -54,
                -60,
                -89,
                -51,
                -99,
                -47,
                -155,
                28,
                -155,
                17,
                -144,
                6,
                -144,
                0,
                -88,
                -19,
                -65,
                -21,
                -29,
                -77,
                0,
            )
            for i in range(7):
                v = -139 + i * 10
                line(-43, v, R(-20, 4), v, "b7ffac57", R(0.8, 4))
            poly("8d3435", 32, -138, 42, -123, 45, -79, 66, -46, 40, -57)
    rect(0, 270, 960, 270, V(270, 540, "ffb751", "e6843b", "c64930"))
    for i in range(510):
        x = R(0, 960)
        y = R(274, 540)
        u = (y - 266) / 210
        oval(
            x,
            y,
            u * R(3, 32),
            u * R(0.3, 3),
            pick(["74ffce62", "69ae3e2c", "69fcd881"]),
        )
    for x, y, k in [
        (945, 402, 1.28),
        (97, 321, 0.61),
        (183, 311, 0.4),
        (654, 300, 0.32),
        (880, 356, 0.86),
        (37, 363, 0.89),
    ]:
        cactus(x, y, k)
    poly(
        V(270, 540, "ab7462", "704451", "3b3541"),
        409,
        269,
        458,
        269,
        885,
        540,
        -226,
        540,
    )
    for x in [-184, 768]:
        line(434, 270, x, 540, "f8cc95", 4)
    for t in [0.05, 0.1, 0.2, 0.38, 0.7, 1.28]:
        poly(
            "ffce65",
            433 + 7 * t,
            270 + 184 * t,
            433 + 21 * t,
            270 + 184 * t,
            433 + 30 * t,
            270 + 261 * t,
            433 + 9 * t,
            270 + 261 * t,
        )
    for t in [0.11, 0.18, 0.29, 0.47, 0.77, 1.25]:
        x = 435 - 421 * t
        y = 272 + 142 * t
        line(x, y, x, y - 325 * t, "58333a", 8 * t)
        line(x - 42 * t, y - 301 * t, x + 42 * t, y - 301 * t, "58333a", 7 * t)
        if t > 0.12:
            shape(
                "65393a",
                f"M{x} {y - 301 * t} Q{x + 98 * t} {y - 218 * t} {435 - 421 * t / 1.625} {272 - 159 * t / 1.625}",
                1.4,
            )
    for i in range(4):
        x = 535 + i * 78
        y = 284 + i * 44
        rect(x, y - 14 - i * 7, 4 + i, 18 + i * 7, "743138")
        rect(x, y - 14 - i * 7, 4 + i, 6, "fff2d0")
    for j in range(74):
        x = R(28, 421)
        y = R(352, 421)
        oval(x, y, R(10, 84), R(3, 19), "4affc171", 0, 3)
    with palette(
        **{
            "67739b": "ffaf3d",
            "213859": "f75c21",
            "0e1832": "902838",
            "132343": "d03523",
            "35466b": "f88329",
            "46536d": "ffc06d",
            "18243b": "ba4541",
            "374469": "51abb9",
        }
    ):
        coupe(270, 389, 1.13)
    poly("69612f41", 730, 465, 801, 463, 961, 508, 960, 538)
    detective(770, 476, 1.25, "ffe597", "ffac67", "road", tilt=-7)
    for x, y, k in [(47, 564, 1.08), (917, 566, 0.44)]:
        cactus(x, y, k)


def resort():
    rect(0, 0, 960, 540, V(0, 291, "42ccdd", "bcf1e5"))
    clouds()
    with palette(**{"0b1024": "167367", "0a1328": "345e53"}):
        palm(265, 55, 1, 11)
        palm(450, 105, 0.58, -7)
        palm(936, 42, 1.06, -12)
    rect(0, 355, 960, 185, V(370, 540, "ffd097", "f59c81"))
    with group():
        c.concat(
            sk.Matrix.MakeAll(
                0.705, 0, 0, -0.00048 * 282, 0.705, 282 * 0.295, -0.00048, 0, 1
            )
        )
        rect(0, 129, 900, 253, "ffb39c")
        for j in range(28):
            rect(0, 165 + j * 8, 900, 0.9, "65a34633")
        with palette(
            **{
                "12172b": "fff7dc",
                "253751": "05818b",
                "344d6a": "39c9b7",
                "18192f": "0d7494",
                "327e86": "4ec7b4",
                "134258": "05918a",
                "102437": "085f71",
                "131426": "fff0c4",
                "3d7290": "62ced7",
                "314660": "3a8eae",
                "1b2137": "fff7ea",
                "141931": "c98171",
                "4b546d": "ffeccb",
                "17223b": "af6155",
                "2a3057": "e77e53",
                "182542": "1a716f",
            }
        ):
            for i in range(4):
                room(-144 + 343 * i, 5 + i)
        rect(0, 376, 910, 17, "fff5ca")
        rect(0, 393, 910, 9, "b15c58")
        rect(0, 121, 930, 26, "ed495a")
        rect(0, 118, 930, 6, "fff7ca")
        rect(0, 147, 940, 38, "5e9f314b")
        for i in range(46):
            f = "fff7de" if i % 2 == 0 else "fa435a"
            u = i * 20
            poly(f, u, 130, u + 20, 130, u + 12, 165, u - 8, 165)
            oval(u + 2, 165, 10, 8, f)
    for u in range(0, 990, 114):
        line(u, 420, u + 91, 540, "65b44545", 1)
    for i in range(4):
        line(0, 381 + i * 29, 960, 459 + i * 29, "80a45a47", 1)
    oval(61, 546, 509, 114, "fff4cd")
    oval(62, 547, 494, 105, "097d93")
    oval(63, 552, 494, 105, "43d8d3")
    for j in range(130):
        x = R(0, 550)
        y = R(451, 540)
        if ((x - 63) / 494) ** 2 + ((y - 552) / 105) ** 2 < 0.94:
            oval(x, y, R(2, 31), R(0.35, 1.6), "87faffdc")
    for x in (335, 397):
        shape("644152", f"M{x} 472 L{x} 425 Q{x} 390 {x + 39} 419 L{x + 39} 449", 8)
        shape("fff8dc", f"M{x} 472 L{x} 425 Q{x} 390 {x + 39} 419 L{x + 39} 449", 4)
    for y in (436, 455, 469):
        line(335, y, 397, y, "644152", 7)
        line(335, y, 397, y, "fff6e1", 4)
    with palette(
        **{
            "17203b": "da3155",
            "090e1f": "854059",
            "511933": "fcffc8",
            "0a1022": "f65239",
            "080e21": "006e78",
            "393042": "417c74",
        }
    ):
        motel_sign()
    oval(757, 500, 131, 13, "70873d52")
    detective(716, 494, 1.49, "fff1a4", "7ffaff", look=-1, tilt=-6)


def print_port():
    with palette(
        **{
            "156379": "6fcac6",
            "0c3854": "139caa",
            "081427": "067180",
            "154059": "3d7074",
            "233051": "174f58",
            "101c34": "104758",
            "061323": "103544",
            "b34c32": "fa5833",
            "4b2635": "ba4330",
            "94bab5": "fffcc9",
            "32607a": "e6ce90",
            "245b68": "2ea0ac",
            "a5442e": "eb4a23",
            "6c3337": "f7c652",
            "293d54": "e46234",
            "2d526c": "639f90",
            "783334": "db3826",
            "216468": "40a199",
            "784345": "f89432",
            "80624c": "e5af62",
            "352d36": "c27a40",
            "161523": "6f4336",
            "0a2337": "1c525a",
            "172d40": "bd3c27",
        }
    ):
        port()
    for i in range(88):
        x = R(0, 960)
        y = R(319, 540)
        if x > 408 + 1.97 * (y - 344) and x > 615:
            line(x, y, x + R(4, 30), y, "a8fffdda", 1)


def courtyard():
    rect(0, 0, 960, 540, V(0, 280, "79cddd", "fff5bd"))
    clouds()
    for x, y, f in [
        (320, 151, "df905d"),
        (410, 181, "ffc761"),
        (524, 117, "efac86"),
        (604, 172, "cf7762"),
    ]:
        rect(x, y, 113, 166, f)
        poly("a64935", x - 8, y, x + 54, y - 37, x + 118, y)
        for u in [x + 15, x + 70]:
            for v in range(y + 17, 269, 55):
                rect(u, v, 26, 36, "326760", 3)
                rect(u - 3, v + 35, 31, 4, "fff3bd")
                for k in range(6):
                    rect(u + 2, v + 4 + 5 * k, 22, 2, "699c7c")
    rect(0, 286, 960, 254, V(280, 540, "ffe4a4", "db8c58"))
    for x in range(-700, 1850, 119):
        line(487 + (x - 487) * 30 / 284, 286, x, 540, "728f6353", 1.4)
    for y in [306, 319, 337, 362, 397, 445, 510]:
        line(0, y, 960, y, "66874738", 1.3)
    for side in [0, 1]:
        with group(960 if side else 0, 0, -1 if side else 1, 0, 1):
            with group():
                c.concat(
                    sk.Matrix.MakeAll(480 * 0.003, 0, 0, 256 * 0.003, 1, 0, 0.003, 0, 1)
                )
                rect(0, -900, 1780, 1340, "ffce62" if not side else "dc745d")
                rect(0, 383, 1780, 59, "a3463e")
                for j in range(330):
                    x = R(0, 1190)
                    y = R(-220, 431)
                    rect(x, y, R(3, 33), R(0.5, 5), "35fff6c4")
                for x in [28, 341, 650, 960, 1240]:
                    rect(x, -101, 140, 247, "fff2c0", 7)
                    rect(x + 10, -89, 120, 211, "215553")
                    for k in range(23):
                        rect(x + 14, -77 + 8 * k, 112, 3, "46816c")
                    rect(x + 67, -89, 5, 214, "142f39")
                    rect(x - 12, 129, 164, 16, "ffe7ab")
                    rect(x - 5, 145, 156, 17, "83452d37")
                    rect(x - 4, 198, 164, 243, "fff3be", 72)
                    rect(x + 9, 213, 137, 239, "185f62", 64)
                    rect(x + 9, 302, 137, 137, "185f62")
                    for u in range(7):
                        rect(x + 16 + 19 * u, 271, 3, 165, "144b50")
                    rect(x + 8, 416, 141, 24, "ffdb9b")
                    circ(x + 118, 346, 7, "ffc558")
                    rect(x - 8, 113, 155, 27, "b14436")
                    for i in range(61):
                        u = R(x - 8, x + 150)
                        v = R(68, 114)
                        oval(
                            u,
                            v,
                            10,
                            16,
                            pick(["20694c", "66862a", "778c3d", "e43347", "ec336b"]),
                        )
                rect(202, -270, 17, 684, "985244")
                rect(207, -270, 4, 684, "ffd38e")
            line(0, 444, 399, 286, "ffecb1", 4)
    poly("552d244d", 0, 440, 396, 286, 515, 286, 297, 540, 0, 540)
    for i in range(2):
        yy = 21 + i * 78
        shape("6b3c2c", f"M0 {yy} Q439 {yy + 120} 960 {yy - 14}", 2)
        for j in range(18):
            t = j / 18
            x = 878 * t + 82 * t * t
            y = yy + 240 * t * (1 - t) - 14 * t * t
            poly(
                pick(["fffcce", "de3443", "008875", "fa9d27"]),
                x,
                y,
                x + 41,
                y + (1 - 2 * t) * 10,
                x + 23,
                y + R(32, 58),
            )
    with group(89, 178):
        rect(-79, -22, 158, 44, "007369", 5)
        rect(-76, -19, 152, 38, I, 4, 2)
        text(-4, 10, "EXIT  →", 29, I)
    for x, y, k in [(733, 364, 0.84), (875, 442, 1.3), (90, 446, 1.05)]:
        with group(x, y, k):
            oval(9, 0, 56, 9, "69502927")
            for i in range(16):
                with group(0, -40, 1, R(-58, 58)):
                    shape(
                        pick(["0a6047", "488740", "79a832"]),
                        "M0 0 Q-18 -54 0 -104 Q20 -55 0 0",
                    )
            poly(H(-32, 31, "ff9960", "bd422e"), -36, -57, 36, -57, 25, 0, -26, 0)
            rect(-40, -65, 80, 13, "ee6235", 4)
    cat(645, 342)
    oval(319, 476, 138, 14, "704a3034")
    detective(282, 476, 1.2, "ffe587", "ffd197", "alley", 1, 10)
    with group(705, 443, 1.2, -11):
        rect(-68, -28, 141, 70, "88452922")
        rect(-70, -34, 140, 68, "ffedbd")
        poly("cf7439", -70, -34, 0, 17, 70, -34)
        poly("fffbdd", -70, -34, 0, 12, 70, -34)
        circ(0, 9, 13, "b5202d")
        compass(0, 9, 8, "ffc672")


def poster():
    rect(0, 0, 960, 540, "ffcb4c")
    for j in range(25):
        with group(681, 136, 1, 14.4 * j):
            poly("ff9b35", 0, 0, -64, 1100, 64, 1100)
    circ(681, 136, 101, "fff2be")
    for y in range(3, 334, 6):
        for x in range(y % 12, 960, 6):
            circ(x, y, 0.55 + y / 210, "56c43131")
    skyline(341, ["ee7860", "cc4845", "893245"], ["fff29a", "ffe39d"], 4, 1.05)
    with palette(
        **{
            "1a1833": "601f38",
            "45304b": "a42c35",
            "171729": "4b233a",
            "080e21": "542037",
        }
    ):
        bridge()
        copter(399, 63, 0.84)
    rect(0, 329, 960, 228, V(329, 540, "ffb04d", "fc5444"))
    reflect(329, 0.87, 0.61, 1.14)
    for j in range(80):
        x = R(0, 960)
        y = R(338, 414)
        line(x, y, x + R(2, 60), y, "a5ffe385", 1.7)
    rect(0, 408, 960, 132, "a62e40")
    rect(0, 412, 960, 8, "63203a")
    poly("ffac5a", 442, 433, 960, 433, 960, 540, 338, 540)
    for x in range(420, 960, 86):
        line(x, 540, x + 75, 434, "bf4e43", 1)
    suitcase(708, 503, 1)
    contact()
    detective(219, 653, 2.275, "ffa059", "fff4ac", "file", 1, 4)


def render(index, mode, directory):
    global out, c, bright, rng, surf
    out = directory
    out.mkdir(exist_ok=True, parents=True)
    bright = mode == "open"
    scenes = (
        [canyon, resort, print_port, courtyard, poster]
        if bright
        else [highway, motel, port, alley, handoff]
    )
    rr.seed(index * 2369)
    rng = np.random.default_rng(139 * index)
    surf = sk.Surface(960 * S, 540 * S)
    c = surf.getCanvas()
    c.scale(S, S)
    scenes[index - 1]()
    finish(index)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["open", "night"])
    parser.add_argument("output", type=Path)
    parser.add_argument("--scene", type=int, choices=range(1, 6))
    opt = parser.parse_args()
    for i in [opt.scene] if opt.scene else range(1, 6):
        render(i, opt.mode, opt.output)
