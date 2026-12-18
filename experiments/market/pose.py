"""Approved Money Detective. Coordinates anchor at the soles in canvas units."""

import skia as s
from contextlib import contextmanager


def draw_detective(c, x, y, height):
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

    def detective():
        o(815, 961, 144, 17, "690e0714", 0, 8)
        for xx in (747, 883):
            o(xx, 963, 39, 6, "840f0d16", 0, 3)
        for x in (747, 883):
            box(x - 18, 836, 36, 121, ink, 5)
            box(x - 12, 845, 24, 101, "26262c", 3)
            box(x - 27, 934, 54, 31, "18181c", 14)
            box(x - 27, 934, 54, 31, ink, 14, 5)
        box(706, 516, 218, 261, "2f2f36", 20)
        box(706, 516, 218, 261, ink, 20, 6)
        path("222228", "904 518 Q924 524 921 546 921 760 907 760")
        edged("706 717 924 717 942 878 688 878", "2f2f36")
        poly("222228", 907, 734, 921, 734, 938, 875, 693, 875, 696, 867, 920, 867)
        line(815, 732, 815, 875, ink, 5)
        line(725, 839, 761, 818, ink, 5)
        line(868, 818, 903, 839, ink, 5)
        box(705, 716, 218, 30, "1c1c21", 0, 5)
        box(706, 718, 217, 26, "1c1c21")
        box(799, 714, 32, 32, ink, 4, 9)
        box(799, 714, 32, 32, gold, 4, 5)
        line(838, 748, 855, 766, ink, 12)
        edged("758 490 873 490 815 641", "f4efe2", 4)
        edged("792 528 838 528 828 560 843 624 814 650 788 620 801 560", "14213d", 5)
        for sign in [-1, 1]:
            with g(815, 0):
                c.scale(sign, 1)
                edged("0 649 78 569 45 554 78 526 32 492", "3b3b44", 5)
                edged("27 486 57 490 69 522 38 534 17 528", "3b3b44", 5)
                line(53, 528, 69, 522, "7b93959f", 3)
                for y in [663, 694]:
                    disk(35, y, 8, "222228", 4)
        box(798, 489, 34, 28, "cc9a6e")
        # curved stick arms and investigative props
        path(ink, "741 586 Q638 635 568 573", 7)
        with g(487, 466, 1, -37):
            line(0, 49, 0, 134, ink, 22)
            line(0, 50, 0, 134, "64432d", 11)
            disk(0, 0, 59, gold)
            disk(0, 0, 45, grad(-43, 43, "c8e4fa", "94c2e5"), 5)
            path("ffffff", "-36 -3 Q-33 -30 -9 -35", 9)
            dot(18, 26, 5, "f5fbff")
        disk(568, 573, 17, skin)
        with g(856, 649, 1, 8):
            box(-55, -62, 110, 124, ink, 8)
            box(-49, -57, 98, 113, "f4efe2", 6)
            box(-50, -58, 101, 14, "14213d", 4)
            for i in range(5):
                line(-34, -24 + i * 16, 26, -24 + i * 16, "9da5bd", 3)
            line(36, -49, 36, 58, gold, 5)
        path(ink, "876 581 Q964 655 870 687", 7)
        disk(870, 687, 17, skin)
        # flat crown, rounded cheeks and under-chin shadow
        c.save()
        c.translate(815, 498)
        c.rotate(-8)
        c.translate(-815, -498)
        edged(
            "691 287 938 287 938 391 C938 454 892 498 830 498 801 498 C735 498 691 453 691 391",
            "cc9a6e",
        )
        path(
            skin,
            "694 293 927 293 927 374 C927 439 877 475 823 475 799 475 Q695 473 694 389",
        )
        path("b6c8e8", "695 344 704 338 704 393 Q705 438 736 469 Q694 441 695 386")
        o(733, 407, 19, 9, "52fff6ed", 0, 5)
        o(730, 404, 9, 4, "80ffffff", 0, 2)
        path("2a1a12", "694 295 937 291 936 339 900 309 869 299 760 304 694 347")
        for x in (766, 843):
            o(x, 361, 17, 21, "fffefa")
            o(x, 361, 17, 21, ink, 4)
            o(x - 6, 367, 9, 10, ink)
            dot(x - 3, 363, 3, "ffffff")
            box(x - 33, 335, 66, 54, "3bc9edff", 10)
            box(x - 33, 335, 66, 54, ink, 10, 7.5)
        line(797, 356, 812, 356, ink, 5)
        line(750, 312, 782, 318, ink, 5)
        line(826, 316, 859, 314, ink, 5)
        path(ink, "777 432 Q798 414 821 428", 5)
        # fedora
        o(815, 284, 189, 24, "4a3426")
        o(815, 284, 189, 24, ink, 6)
        edged(
            "705 276 718 183 Q721 156 755 156 Q792 155 815 174 Q834 154 879 156 Q909 155 914 184 927 276",
            "4a3426",
        )
        path(ink, "780 170 Q793 193 782 222", 4)
        path(ink, "845 220 Q835 195 849 170", 4)
        o(733, 211, 9, 43, "35fff5e4", 0, 7)
        edged("698 246 Q809 249 930 246 937 283 Q825 295 692 283", gold)

        c.restore()

    with g(x, y, height / 810):
        c.translate(-815, -963)
        detective()
