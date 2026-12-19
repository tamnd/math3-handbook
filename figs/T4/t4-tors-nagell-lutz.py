"""T4, Chapter 3, fig:tors-nagell-lutz.

The Nagell-Lutz test on y^2 = x^3 + 1. Here 4a^3 + 27b^2 = 27, so a point of finite order has y = 0 or y^2 | 27,
that is y in {0, +-1, +-3}. The five horizontal lines y = 0, +-1, +-3 meet the curve, and the integer points on them
are (-1, 0), (0, +-1) and (2, +-3), the five affine points of finite order.

The method: the program lists the y with y = 0 or y^2 | 27, and for each the integer roots x of x^3 + 1 = y^2.
"""

import math

from mhb.figlib import FULL, figure

D = 27
YS = [0] + [s * y for y in range(1, 6) if D % (y * y) == 0 for s in (1, -1)]
assert sorted(YS) == [-3, -1, 0, 1, 3]
PTS = [(x, y) for y in YS for x in range(-5, 6) if x ** 3 + 1 == y * y]
assert sorted(PTS) == [(-1, 0), (0, -1), (0, 1), (2, -3), (2, 3)]


def branch(g, x0, x1, n=300):
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("A curve opening to the right from (-1, 0), crossed by five dashed horizontal lines at heights -3, -1, 0, 1 "
       "and 3. The five integer points where these lines meet the curve are marked: (-1, 0), (0, 1), (0, -1), "
       "(2, 3) and (2, -3).")


@figure("t4-tors-nagell-lutz", size=(FULL * 0.62, 2.9), alt=ALT)
def nl(c):
    c.view(-2.0, 3.3, -4.3, 4.3)
    c.axes(-1.8, 2.9, -4.0, 4.0, xticks=(1, 2), yticks=(), over=0.2)
    for y in YS:
        c.segment((-1.8, y), (2.9, y), color="muted", width=0.6, dash="dashed")
    c.curve(branch(lambda x: x ** 3 + 1, -1.0, 2.6))
    where = {(-1, 0): "above left", (0, 1): "above left", (0, -1): "below left", (2, 3): "above left",
             (2, -3): "below left"}
    for p in PTS:
        c.point(p, f"({p[0]}, {p[1]})", pos=where[p])
