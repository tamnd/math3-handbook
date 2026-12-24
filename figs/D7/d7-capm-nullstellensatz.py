"""D7, Chapter 9, fig:capm-nullstellensatz. The grid {-1, 0, 1}^2 and the zero set of f = (x^2 + y^2 - 1)(x^2 + y^2 - 2), two
circles. Checked: f is 0 at eight points of the grid and 2 at the origin, and the weighted sum of its values over the grid is
the coefficient 2 of x^2 y^2."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from fractions import Fraction  # noqa: E402

S = (-1, 0, 1)


def f(x, y):
    return (x * x + y * y - 1) * (x * x + y * y - 2)


def weight(a):
    w = Fraction(1)
    for b in S:
        if b != a:
            w /= a - b
    return w


assert [(x, y) for x in S for y in S if f(x, y) != 0] == [(0, 0)] and f(0, 0) == 2
assert sum(weight(x) * weight(y) * f(x, y) for x in S for y in S) == 2  # the coefficient of x^2 y^2

ALT = ("Nine points of a 3 by 3 grid with the middle point at the origin, and two circles around the origin. The small circle "
       "passes through the four points beside the origin and the large circle through the four corners. The origin lies on "
       "no circle.")


@figure("d7-capm-nullstellensatz", size=(FULL, 2.5), aspect="equal", alt=ALT)
def draw(c):
    c.segment((-2.6, 0), (2.6, 0), color="muted", width=style.CTRL)
    c.segment((0, -1.65), (0, 1.65), color="muted", width=style.CTRL)
    for r in (1.0, math.sqrt(2)):
        c.circle((0, 0), r, color="accent", width=style.CURVE)
    for x in S:
        for y in S:
            if (x, y) == (0, 0):
                c.point((x, y), color="ink", hollow=True, r=3.0)
            else:
                c.point((x, y), color="ink", r=2.2)
    c.label((0.08, 0.05), "f = 2", pos="above right", size="footnotesize")
    c.label((1.02, 1.05), "(1, 1)", pos="right", size="footnotesize")
    c.label((1.45, 0.0), r"f = 0", pos="above right", color="accent", size="footnotesize")
