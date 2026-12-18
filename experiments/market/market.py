import skia as s, random, math, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from contextlib import contextmanager
from pose import draw_detective
from engine import direction

random.seed(32)
R = random.randint
pick = random.choice
surface = s.Surface(3840, 2160)
c = surface.getCanvas()
c.scale(2, 2)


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


def line(x, y, u, v, f="302632", l=2):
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


ink = "18161b"
gold = "fca311"
skin = "e9b98f"


def edged(t, f, l=6):
    path(f, t)
    path(ink, t + " " + " ".join(t.split()[:2]), l)


def disk(x, y, u, f, l=6):
    dot(x, y, u, f)
    o(x, y, u, u, ink, l)


B = box
L = line
O = o
P = poly
D = dot
I = "30202a"
cream = "fff1c4"


def rect(x, y, w, h, f, r=0, k=3):
    B(x, y, w, h, f, r)
    B(x, y, w, h, I, r, k)


def label(x, y, t, size, f=cream):
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"
        if any(ord(j) > 2304 for j in t)
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        int(size * 2),
    )
    a, b, u, v = font.getbbox(t)
    im = Image.new("RGBA", (u - a + 8, v - b + 8))
    ImageDraw.Draw(im).text((4 - a, 4 - b), t, font=font, fill="#" + f)
    q = s.Image.frombytes(im.tobytes(), im.size, s.ColorType.kRGBA_8888_ColorType)
    c.drawImageRect(
        q,
        s.Rect.MakeXYWH(
            x - im.width / 4, y - im.height / 4, im.width / 2, im.height / 2
        ),
    )


def shade(x, y, w):
    O(x + w * 0.34, y, w, w * 0.11, "543f2536", 0, 4)


def leaf(x, y, k, a, f):
    with g(x, y, k, a):
        path(f, "0 0 Q5 -23 48 -9 Q22 12 0 0")
        L(1, 0, 30, -6, "627b9144", 2)


def fruit(x, y, k, kind=0):
    with g(x, y, k, R(-28, 28)):
        a, b, h = [
            ("ffdc39", "ee7a16", "a24320"),
            ("ff7451", "ca2822", "8e2c24"),
            ("c9db41", "659928", "4b712d"),
            ("ffb12a", "f45d15", "bd461c"),
        ][kind]
        O(0, 4, 30, 23, "66382326")
        O(0, 0, 29, 23, grad(-22, 19, a, b))
        O(0, 0, 29, 23, h, 2)
        O(-10, -12, 8, 4, "83fff9d4")
        if kind == 0:
            for _ in range(6):
                D(R(6, 20), R(-6, 8), 1, "97bd5422")
        if R(0, 2) == 1 or kind == 1:
            leaf(0, -19, 0.56, R(-40, 25), "438442")


def crowd(x, y, k, cloth, hair, act=0):
    with g(x, y, k):
        shade(0, 0, 65)
        sk = pick(["d8945c", "b86d47", "efb77e", "af643e"])
        for i in (-1, 1):
            L(i * 17, -72, i * 24, 0, I, 12)
            L(i * 24, 0, i * 33, 0, I, 14)
        rect(-41, -161, 82, 108, cloth, 12, 4)
        P("362a1430", 25, -158, 40, -150, 40, -56, -35, -56, 22, -69)
        if hair:
            D(39, -214, 28, I)
            L(-29, -154, 31, -65, "ffc453", 15)
            L(-24, -157, 36, -68, "d63e41", 6)
        else:
            for j in range(3):
                D(0, -134 + j * 26, 3, cream)
        for i in (-1, 1):
            a, b = (i * 78, -173) if act == i else (i * 54, -78)
            L(i * 38, -143, i * 58, -112, I, 5)
            L(i * 58, -112, a, b, I, 5)
            if act == i and cloth == "fff2cc":
                rect(a - 8, b - 22, 18, 23, "bb5426", 4, 2)
                path("adffffff", f"{a} {b - 24} Q{a - 12} {b - 37} {a} {b - 48}", 2)
            if i == 1 and act == 0:
                O(a, b + 19, 15, 22, I, 3)
                rect(a - 25, b + 21, 54, 54, "f4aa30", 6)
            disk(a, b, 8, sk, 3)
        rect(-53, -248, 106, 88, sk, 36, 4)
        B(-51, -249, 103, 37, sk, 8)
        path(
            I,
            "-54 -207 Q-68 -267 -23 -257 Q60 -273 54 -224 49 -200 28 -227 Q-4 -213 -38 -225",
        )
        for i in [-21, 16]:
            disk(i, -201, 10, "fffaf2", 2)
            D(i - 2, -201, 6, I)
            D(i - 4, -204, 2, "ffffff")
        O(-34, -183, 7, 4, "7fffffff")
        if hair:
            D(-3, -217, 4, "b32732")
        path(I, "-11 -180 Q0 -172 11 -181", 3)


def auto(x, y, k):
    with g(x, y, k):
        shade(0, 0, 153)
        for i in [-96, 96, 0]:
            rect(i - 16, -66, 32, 67, I, 12)
        rect(-124, -215, 248, 164, "173947", 30, 6)
        rect(-110, -195, 220, 156, "127754", 22, 5)
        rect(-115, -209, 230, 121, "ffbc24", 26, 4)
        rect(-99, -190, 198, 85, "284652", 14, 5)
        P("527783", -91, -183, 10, -183, -43, -112, -91, -112)
        D(32, -154, 23, "b5744a")
        O(32, -169, 24, 9, I)
        for X in (23, 41):
            disk(X, -153, 5, "ffefce", 1)
            D(X, -153, 3, I)
        B(21, -143, 23, 4, I, 2)
        for X in [-78, -65]:
            L(X, -117, X + 35, -184, "55fffede", 4)
        O(32, -117, 41, 13, "d7b379")
        L(-5, -189, -5, -107, I, 6)
        for i in (-1, 1):
            L(i * 100, -134, i * 139, -162, I, 4)
            B(i * 140 - 10, -174, 20, 34, I, 7)
            disk(i * 74, -68, 17, cream, 5)
        rect(-29, -89, 58, 21, "ffd34c")
        label(0, -78, "DL 01", 13, I)
        B(-19, -37, 38, 39, I, 8)
        O(0, -37, 28, 13, "1c956b")


def awning(x, y, w, n, a, b, h):
    with g(x, y):
        for i in range(n):
            j = i * w / n
            f = [a, b][i % 2]
            P(f, j + 53, 0, j + 53 + w / n, 0, j + w / n, h, j, h)
            B(j, h - 2, w / n, 36, f, 14)
            B(j, h - 1, w / n, 17, f)
            L(j, h, j + w / n - 2, h, "58261222", 4)
            L(j + 55, 1, j + 2, h - 3, "30fff6b1", 3)


def building(x, y, w, h, col, trim):
    B(x, y, w, h, col)
    B(x + w * 0.83, y, w * 0.17, h, "40263446")
    for j in range(y + 24, y + h - 105, 125):
        for i in range(x + 18, x + w - 39, 69):
            B(i - 5, j - 4, 48, 80, trim)
            B(i, j, 38, 72, "39505c")
            L(i + 18, j, i + 18, j + 71, trim, 4)
            for l in range(3):
                B(i, j + 7 * l, 38, 3, "814f8485")
        B(x - 8, j + 83, w + 16, 10, trim)
        B(x, j + 93, w, 14, "43252541")
        L(x, j + 46, x + w, j + 46, "493e48", 4)
        for i in range(x, x + w, 14):
            L(i, j + 48, i, j + 82, "503e47", 2)
        for i in range(3):
            xx = x + R(15, w - 20)
            B(xx - 10, j + 66, 20, 15, "b45132")
            for _ in range(6):
                leaf(
                    xx, j + 66, 0.55, R(-180, -10), pick(["507435", "658642", "8fa74d"])
                )
    B(x - 8, y - 9, w + 16, 12, trim)
    B(x + 18, y - 48, 64, 39, "414651", 9)
    for i in range(4):
        L(x + 20, y - 41 + i * 8, x + 80, y - 41 + i * 8, "616067", 3)
    B(x, y + h - 107, w, 107, "452d38")
    awning(x - 10, y + h - 126, w, 7, "dc6042", cream, 29)


def market(c, t):
    B(0, 0, 1920, 1080, grad(0, 590, "51c4d8", "ffefbc"))
    for x, y in [(864, 178), (1290, 124), (1070, 294)]:
        for i in range(13):
            O(x + i * 17, y - R(0, 17), R(32, 77), R(13, 35), "91fff9de")
    for x in range(480, 1900, 72):
        y = R(330, 452)
        B(x, y, 92, 620 - y, "b69d8e")
        for i in range(3):
            B(x + 13 + i * 23, y + 20, 13, 24, "90877e")
    B(0, 537, 1920, 543, grad(570, 1080, "ffdaa0", "cd8052"))
    for i in range(650):
        x = R(0, 1920)
        y = R(573, 1079)
        O(x, y, R(1, 19), R(1, 3), pick(["38fff3bd", "24873824"]))
    for x in range(-500, 2900, 270):
        L(1220, 546, x, 1080, "28964d35", 3)
    for x, y, w, h, col in [
        (935, 280, 166, 310, "fcbb69"),
        (1290, 274, 177, 320, "e89864"),
        (740, 182, 245, 427, "5eaea6"),
        (1390, 121, 245, 505, "f5b054"),
        (500, 79, 266, 565, "e87858"),
    ]:
        building(x, y, w, h, col, "ffe3a6")
    for i in range(25):
        crowd(
            R(670, 1660),
            R(602, 671),
            R(31, 51) / 100,
            pick(["da5142", "118b99", "f3c347", "72447f"]),
            i % 2,
        )
    B(0, 0, 1920, 680, grad(0, 680, "00ffedb8", "83ffecba"))
    P("422e2540", 1920, 600, 1510, 605, 1380, 683, 1550, 699, 1440, 728, 1920, 833)
    building(1570, -66, 360, 762, "ee8660", "ffce8e")
    rect(1504, 215, 440, 112, "15615c", 5, 6)
    label(1715, 269, "शर्मा चाय घर", 56)
    B(1510, 333, 411, 369, "432838")
    for j in range(3):
        for i in range(9):
            x = 1540 + i * 48
            B(x, 414 + j * 61, 29, 43, pick(["b37447", "975337", "ca963d"]), 6)
            B(x, 414 + j * 61, 29, 7, "e4bd6e")
            B(x + 2, 430 + j * 61, 25, 14, "ffe1a3")
        B(1510, 458 + j * 61, 412, 8, "805030")
    awning(1460, 324, 493, 10, "ef9231", "ffe0a0", 58)
    for i in range(5):
        x = 1518 + i * 96
        L(x, 405, x, 440, I, 3)
        D(x, 442, 10, "ffdd7b")
        O(x, 442, 24, 24, "60ffd25b", 0, 10)
    crowd(1710, 683, 0.83, "f8bd56", 0, -1)
    rect(1497, 573, 450, 150, "147577", 4)
    for i in range(13):
        B(1510 + 34 * i, 589, 5, 117, "195861")
    B(1490, 565, 430, 17, "bf6530")
    for i in range(5):
        rect(1531 + i * 29, 542, 19, 25, "c56835", 4, 2)
    for x in [1552, 1603, 1770]:
        path("85fffbee", f"{x} 542 Q{x - 18} 524 {x} 513 Q{x + 12} 498 {x} 480", 3)
    crowd(1370, 650, 0.56, "9f3e6b", 1)
    auto(1323, 695, 0.93)
    crowd(1500, 759, 0.99, "087e91", 1, -1)
    crowd(1850, 795, 1.25, "fff2cc", 0, -1)
    crowd(891, 647, 0.57, "db6734", 0, -1)
    crowd(752, 654, 0.59, "087e91", 0)
    crowd(1619, 707, 0.79, "eb7644", 0, -1)
    for x, y in [(799, 64), (1445, 156)]:
        L(x, y, x, 588, "513f3f", 10)
        L(x - 50, y + 11, x + 53, y + 11, I, 6)
        for dx in [-39, -13, 13, 39]:
            B(x + dx - 5, y - 4, 10, 14, I, 4)
    for y, z in [(0, 84), (9, 105), (17, 184), (120, 232), (127, 251)]:
        path(
            "4c3841",
            f"442 {y - 133} Q675 {y + 12} 799 {y + 64} Q1080 {z + 181} 1445 {z} Q1680 {z - 30} 1980 {z - 198}",
            R(2, 5),
        )
    for x in [915, 947, 1225]:
        u = (x - 799) / 646
        y = 64 * (1 - u) ** 2 + 530 * u * (1 - u) + 84 * u * u
        O(x, y - 9, 14, 9, "384355")
        D(x + 9, y - 18, 6, "384355")
        P("384355", x - 4, y - 8, x - 25, y - 2, x - 11, y - 13)
    for i in range(24):
        x = 584 + 47 * i
        y = 20 + 190 * math.sin(i / 23 * math.pi)
        P(
            pick(["ec5547", "ffb51a", "078c84", "f47580", "fbf0c0"]),
            x,
            y,
            x + 40,
            y + 25 * math.cos(i / 23 * math.pi),
            x + 12,
            y + R(41, 70),
        )
        if i:
            L(px, py, x, y, "59403e", 2)
        px, py = x, y
    # Shade, stall posts and a canvas awning
    P("68282037", 0, 1080, 0, 540, 615, 540, 945, 951, 512, 1080)
    B(0, 0, 573, 676, "5d302b")
    B(0, 0, 148, 703, "2b4041")
    for i in range(10):
        B(i * 60, 196, 6, 449, "6f4432")
    for j in range(3):
        for i in range(10):
            fruit(i * 53, 354 + j * 88 + R(-4, 3), R(76, 96) / 100, j + 1)
        B(0, 374 + j * 88, 551, 16, "97552e")
    rect(554, 50, 29, 689, "a76036")
    B(558, 70, 7, 606, "e89751")
    awning(-66, -4, 770, 10, "dc3b32", "ffedbb", 165)
    for i in range(18):
        x = i * 38
        y = 202 + 59 * math.sin(i * math.pi / 8.5)
        for j in range(7):
            D(x + R(-11, 11), y + R(-9, 10), 10, pick(["f38914", "fda20f", "ffcf19"]))
        if i % 4 == 0:
            leaf(x, y, 1, 90, "538439")
    with g(164, 240, 1, -5):
        for i in [-109, 109]:
            L(i, -26, i, -91, I, 4)
        rect(-145, -41, 290, 82, "16594b", 8, 5)
        B(-137, -33, 274, 66, "ebbc60", 4, 2)
        label(0, 0, "ताज़े फल", 51)
    # seller
    with g(383, 510):
        rect(-102, -18, 204, 204, "ffebbd", 19, 6)
        B(-70, -13, 44, 213, "1d9291", 7)
        for x in [-63, -55, -38]:
            L(x, 9, x, 178, "70cfac", 3)
        for y in [49, 83, 117]:
            disk(5, y, 5, "d9a153", 2)
        path(I, "87 34 Q168 70 187 -30", 8)
        disk(187, -30, 16, "c67d47", 5)
        fruit(185, -68, 1.44)
        leaf(182, -95, 1, 203, "368036")
        path(I, "-89 26 Q-177 87 -101 124", 8)
        disk(-101, 124, 15, "c67d47", 5)
        edged(
            "-112 -185 112 -185 112 -88 Q103 1 12 -1 -18 -1 Q-112 -5 -112 -93", "b96c40"
        )
        path(
            "df9355",
            "-108 -179 102 -179 102 -95 Q95 -17 15 -14 -23 -14 Q-105 -17 -108 -99",
        )
        O(-80, -66, 16, 7, "88fff0d2", 0, 3)
        for x in [-37, 42]:
            O(x, -97, 16, 21, "fffefa")
            O(x, -97, 16, 21, I, 4)
            D(x + 6, -96, 10, I)
            D(x + 4, -102, 3, "ffffff")
            L(x - 17, -131, x + 16, -134, I, 6)
        path(
            I,
            "4 -63 Q-13 -76 -35 -59 Q-55 -46 -64 -63 Q-56 -26 4 -50 Q63 -26 72 -63 Q54 -46 41 -59 Q21 -75 4 -63",
        )
        path(I, "-11 -39 Q6 -20 22 -42", 5)
        rect(-119, -215, 233, 65, "e53e33", 24, 5)
        with g(0, -189, 1, 8):
            rect(-116, -28, 235, 57, "f25939", 20, 5)
            B(-108, -17, 220, 8, "ffc355", 4)
        with g(-31, -181, 1, -19):
            rect(-104, -21, 198, 49, "e53834", 17, 5)
            B(-99, -11, 187, 7, "ffb643")
    # wooden handcart
    shade(409, 974, 405)
    for x in [76, 621]:
        disk(x, 860, 119, "4a3936", 9)
        disk(x, 860, 101, "b16c43", 5)
        D(x, 860, 92, "49383a")
        for i in range(16):
            a = i * math.pi / 8
            L(x, 860, x + 91 * math.cos(a), 860 + 91 * math.sin(a), "c18a61", 5)
        disk(x, 860, 21, "d49953")
        disk(x, 860, 8, "6e594b", 3)
    rect(-12, 676, 769, 142, "087572", 5, 6)
    for y in [715, 756, 799]:
        L(0, y, 740, y, "104448", 4)
        L(0, y + 5, 744, y + 5, "40a992", 2)
    for x in [16, 245, 482, 705]:
        rect(x, 687, 23, 139, "b16536", 4)
        for y in [706, 809]:
            disk(x + 11, y, 4, "ffe6a8", 2)
    c.save()
    c.clipRect(s.Rect.MakeXYWH(0, 500, 790, 210))
    for j in range(4):
        for i in range(15):
            x = i * 53 + R(-7, 8)
            y = 573 + j * 35 + abs(7 - i) * 6 + R(-7, 7)
            fruit(x, y, R(89, 119) / 100, 1 if i < 4 else 2 if i < 7 else 0)
    c.restore()
    rect(-15, 692, 803, 32, "bf6332", 5, 5)
    B(-10, 696, 793, 7, "ffb852")
    for x in range(0, 788, 66):
        D(x, 710, 4, "743525")
    with g(650, 571, 1, -6):
        rect(-9, 44, 18, 95, "74452c")
        rect(-100, -69, 200, 138, "27514a", 6, 9)
        B(-96, -65, 192, 130, "de914a", 3, 7)
        label(0, -36, "₹80", 39)
        L(-47, -19, 48, -52, "ff644d", 6)
        label(-19, 22, "₹120", 51, "fff3b5")
        label(64, 29, "/kg", 23, "fff3b5")
    # Painted motifs
    for x in [125, 363, 593]:
        for i in range(8):
            with g(x, 759, 1, 45 * i):
                O(0, 15, 4, 9, "ffae32")
        disk(x, 759, 7, cream, 2)
        for sign in [-1, 1]:
            with g(x, 759):
                c.scale(sign, 1)
                path("fff3b7", "29 0 Q46 -22 65 -6 Q77 5 88 -7", 3)
                leaf(36, 5, 0.63, 27, "86c658")
    # eye line and glass
    for _ in range(25):
        x = R(715, 1720)
        y = R(806, 1065)
        leaf(x, y, R(22, 60) / 100, R(0, 360), pick(["a59541", "d27227", "889d49"]))
    shade(1092, 960, 173)
    draw_detective(c, 1092, 960, 690)
    # dozing dog
    with g(1427, 877):
        shade(-25, 5, 135)
        path("ae5728", "33 -23 Q112 1 125 -70", 17)
        O(0, -28, 92, 42, "aa5528")
        O(-4, -38, 88, 37, "dd8740")
        O(-47, -23, 52, 32, "ffe4b0")
        O(29, -15, 45, 26, "ba652b")
        for i in [-11, 4]:
            O(-94, i, 61, 10, "ffdfae")
        with g(-97, -42, 1, 7):
            O(0, 0, 48, 38, "df8540")
            P("8d4227", -19, -21, -58, -38, -38, 6)
            O(32, -6, 17, 32, "803e29")
            O(-13, 17, 32, 19, "ffdfae")
            O(-27, 9, 11, 7, I)
            for x in [-30, 5]:
                path(I, f"{x - 5} -7 Q{x} -1 {x + 8} -8", 3)
    # parked turquoise scooter
    with g(1796, 1024, 1.25):
        shade(0, 0, 169)
        disk(-74, -4, 62, "302530")
        disk(-74, -4, 39, "a6a599")
        disk(-74, -4, 19, "444351")
        L(-72, -7, -19, -171, "484349", 20)
        edged("-142 -35 Q-86 -117 -14 -43 -11 -22 -142 -27", "159999", 5)
        edged(
            "-34 -177 Q-85 -158 -69 -99 -55 -77 -31 -31 -21 -12 82 -11 113 -46 18 -49 4 -160",
            "1fa7ab",
            6,
        )
        path("86ead8", "-49 -152 Q-75 -118 -37 -74", 7)
        rect(46, -119, 185, 104, "088389", 31, 5)
        rect(31, -138, 192, 33, "392e35", 16, 5)
        L(-103, -176, 55, -176, I, 14)
        for x in [-93, 45]:
            L(x, -177, x - 18, -241, I, 5)
            O(x - 18, -241, 21, 16, "b7e6dc")
            O(x - 18, -241, 21, 16, I, 4)
        rect(-76, -203, 97, 60, "25a7a3", 24, 5)
        disk(-46, -174, 29, "f7ce84", 5)
        D(-49, -177, 20, "ffefbe")
        for j in range(3):
            B(77, -93 + 10 * j, 47, 5, "00515d", 3)
    for j in range(3):
        for i in range(8):
            fruit(i * 61 - 7, 963 + 40 * j + i * 15 + R(-9, 13), 1.5, 3)
    for i in range(12):
        leaf(R(0, 380), R(971, 1080), R(9, 17) / 10, R(-196, -22), "336b39")


root = Path(__file__).parent
direction.check(
    root,
    json.loads((root / "script.json").read_text()),
    [dict(draw=market, action="Examine the revised price", beats=[], dur=1 / 30)],
    30,
)
market(c, 0)
import sys

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
im = Image.fromarray(
    surface.makeImageSnapshot().toarray(colorType=s.ColorType.kRGBA_8888_ColorType)
).convert("RGB")
im.resize((1920, 1080), Image.Resampling.LANCZOS).save(out / "1.png")
im.resize((1120, 630), Image.Resampling.LANCZOS).save(out / "preview.jpg", quality=95)
