"""S24, Chapter 12, fig:rfc-ellipse (01-rfc-sketch.md).

The ellipse x^2/9 + y^2/4 = 1 from its pieces. It lies in the box -3 <= x <= 3, -2 <= y <= 2, it meets the axes at
(+-3, 0) and (0, +-2), and it is symmetric in both axes. The table y = (2/3) sqrt(9 - x^2) for x = 0, 1, 2, 2.5 gives
the dots in the first quarter; the mirror images give the rest. The foci are (+-sqrt 5, 0) = (+-2.24, 0).
"""
import math

from mhb.figlib import WIDE, figure

up = lambda x: 2 / 3 * math.sqrt(9 - x * x)
XS = [0, 1, 2, 2.5, 3]
assert abs(up(1) - 1.886) < 1e-3 and abs(up(2) - 1.491) < 1e-3 and abs(up(2.5) - 1.106) < 1e-3
C = math.sqrt(5)
assert abs(C * C - (9 - 4)) < 1e-12

ALT = ("An ellipse centred at the origin inside a dashed box from -3 to 3 across and from -2 to 2 up. Dark dots in "
       "the upper right quarter at x = 0, 1, 2, 2.5 and 3, with lighter dots at their mirror images in the axes. Two "
       "small crosses on the x-axis at about plus and minus 2.24 mark the foci.")


@figure("s24-rfc-ellipse", size=(WIDE, 2.3), aspect="equal", alt=ALT)
def ellipse(c):
    c.axes(-3.6, 3.6, -2.5, 2.5, xticks=[-2, -1, 1, 2], yticks=[-1, 1], over=0.3, zero="", halo=True)
    c.path([(-3, -2), (3, -2), (3, 2), (-3, 2)], closed=True, color="muted", dash="dashed", width=0.5)
    t = [2 * math.pi * k / 240 for k in range(241)]
    c.curve([(3 * math.cos(s), 2 * math.sin(s)) for s in t])
    for x in XS:
        c.point((x, up(x)), color="ink", r=1.6)
        for sx, sy in ((-1, 1), (1, -1), (-1, -1)):
            if (sx < 0 and x == 0) or (sy < 0 and x == 3):
                continue
            c.point((sx * x, sy * up(x)), color="muted", r=1.3)
    for p, t2, pos in (((3, 0), "3", "below right"), ((-3, 0), "-3", "below left"), ((0, 2), "2", "above left"),
                       ((0, -2), "-2", "below left")):
        c.label(p, t2, pos=pos, size="footnotesize")
    for sx in (-1, 1):
        c.label((sx * C, 0), "\\times", pos="center", color="accent")
    c.label((C, 0), "F", pos="above left", size="footnotesize", color="accent")
