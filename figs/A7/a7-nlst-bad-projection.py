"""A7, Chapter 6, fig:nlst-bad-projection. The hyperbola xy = 1 projected in two directions.

Left: along vertical lines to the x-axis, with no point over x = 0. Right: in the coordinates u = x - y and y, where the
equation is y^2 + uy - 1 = 0, with exactly two real points over each u. The program checks that the change of
coordinates turns the one curve into the other, and counts the points over the marked values.
"""

import math

from mhb.figlib import FULL, figure, tint


def over_u(u):
    d = math.sqrt(u * u + 4)
    return [(-u + d) / 2, (-u - d) / 2]


YS = [0.4 * (2.5 / 0.4) ** (k / 60) for k in range(61)]
HYP = [[(s / y, s * y) for y in YS] for s in (1, -1)]
BENT = [[(x - y, y) for x, y in b] for b in HYP]
assert all(abs(x * y - 1) < 1e-12 for b in HYP for x, y in b)
assert all(abs(y * y + u * y - 1) < 1e-9 for b in BENT for u, y in b)
US = [-1.5, 0.0, 1.5]
assert all(u * u + 4 > 0 and abs(y * y + u * y - 1) < 1e-12 for u in US for y in over_u(u))
assert all(over_u(u)[0] > 0 > over_u(u)[1] for u in US)
XS = [-2.0, -1.0, 1.0, 2.0]   # over x = 0 the equation reads 0 y = 1

ALT = ("Two pictures. Left: the hyperbola xy = 1 over a horizontal line. Dashed vertical lines over four points of the line "
       "meet it once each, and the one over x = 0, a hollow point, meets nothing. Right: a curve with one branch above "
       "and one below the u-axis, over a horizontal line. The dashed vertical lines over three points, u = 0 among "
       "them, meet the curve twice each.")

COL = "accent"
Y0 = -3.2


def base(c, name):
    c.arrow((-2.8, Y0), (2.9, Y0), color=tint(COL, 0.45), width=1.4)
    c.label((2.9, Y0), name, pos="right", size="footnotesize")


@figure("a7-nlst-bad-projection", size=(FULL, 2.7), panels=2, alt=ALT)
def projections(left, right):
    base(left, "x")
    for b in HYP:
        left.curve(b, color=COL)
    for x in XS:
        left.segment((x, Y0), (x, max(1 / x, Y0)), color="muted", width=0.5, dash="dashed")
        left.point((x, 1 / x), color=COL)
        left.point((x, Y0), color="ink")
    left.segment((0, Y0), (0, 2.5), color="ink", width=0.6, dash="dashed")
    left.point((0, Y0), "0", pos="below", color="ink", hollow=True, size="footnotesize")
    left.label((0.75, 2.2), "xy = 1", pos="right", size="footnotesize")
    base(right, "u")
    for b in BENT:
        right.curve(b, color=COL)
    for u in US:
        right.segment((u, Y0), (u, max(over_u(u))), color="muted", width=0.5, dash="dashed")
        for y in over_u(u):
            right.point((u, y), color=COL)
        right.point((u, Y0), "0" if u == 0 else None, pos="below", color="ink", size="footnotesize")
    right.label((0.2, 2.2), "y^2 + uy - 1 = 0", pos="right", size="footnotesize")
