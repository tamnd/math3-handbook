"""T4, Chapter 3, fig:tors-integer-points.

The integer points of y^2 = x^3 + 17 with x <= 60: x = -2, -1, 2, 4, 8, 43 and 52, each with both signs of y. Left:
the part with -3 <= x <= 9, which holds the first five values. Right: the part up to x = 60, where the points
(43, +-282) and (52, +-375) appear. The last integer point, (5234, +-378661), lies far outside both windows.

The method: the program searches x from -2 to 6000 for x^3 + 17 a perfect square and checks the list of eight x.
"""

import math

from mhb.figlib import FULL, figure

XS = [x for x in range(-2, 6001) if math.isqrt(x ** 3 + 17) ** 2 == x ** 3 + 17]
assert XS == [-2, -1, 2, 4, 8, 43, 52, 5234]
assert 5234 ** 3 + 17 == 378661 ** 2
C = -(17 ** (1 / 3))


def branch(x0, x1, n=400):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 + 17, 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("Two panels. Left: the curve from x = -2.6 to x = 9, with marked points at x = -2, -1, 2, 4 and 8 above and "
       "below the axis, with y = 3, 4, 5, 9 and 23. Right: the same curve from x = -2.6 to x = 58, with the points "
       "at x = 43 and 52 marked, at heights 282 and 375 above and below the axis.")


@figure("t4-tors-integer-points", size=(FULL, 2.7), panels=2, share=False, aspect="auto", alt=ALT)
def ip(a, b):
    a.view(-3.6, 10.4, -30, 30)
    a.axes(-3.3, 9.6, -28, 28, xticks=(4, 8), yticks=(-20, 20), over=0.3)
    a.curve(branch(C, 9.4))
    for x in XS[:5]:
        y = math.isqrt(x ** 3 + 17)
        a.point((x, y))
        a.point((x, -y))
    a.label((8, 23), "(8, 23)", pos="left")
    a.label((4, -9), "(4, -9)", pos="above right")
    a.label((-2, 3), "(-2, 3)", pos="above left")
    a.caption = r"$-3 \le x \le 9$"
    b.view(-6, 64, -470, 470)
    b.axes(-4, 60, -440, 440, xticks=(20, 40), yticks=(-300, 300), over=1.5, zero="")
    b.curve(branch(C, 58.5))
    for x in XS[:7]:
        y = math.isqrt(x ** 3 + 17)
        b.point((x, y), r=1.4)
        b.point((x, -y), r=1.4)
    b.label((43, 282), "(43, 282)", pos="below right")
    b.label((52, -375), "(52, -375)", pos="below left")
    b.caption = r"$x \le 60$"
