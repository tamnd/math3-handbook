"""T2, Chapter 11, fig:padl-triangles. Three triangles with corners in Q and their sides in the 5-adic distance.

The side lengths are computed from the corners, and each triangle is drawn to its own scale with these lengths. The
program checks that the two longest sides are equal.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint


def size5(x):
    x, v = F(x), 0
    assert x
    while x.numerator % 5 == 0:
        x, v = x / 5, v + 1
    while x.denominator % 5 == 0:
        x, v = x * 5, v - 1
    return F(1, 5) ** v


# the corners (left, right, top); left and right are the ends of the shortest side
TRIANGLES = [(F(0), F(5), F(1)), (F(5), F(10), F(20)), (F(0), F(1), F(1, 5))]
SIDES = []
for a, b, t in TRIANGLES:
    s = size5(a - b), size5(a - t), size5(b - t)
    assert s[0] <= s[1] == s[2]
    SIDES.append(s)
assert SIDES == [(F(1, 5), 1, 1), (F(1, 5),) * 3, (1, 5, 5)]


def tex(x):
    return str(x) if x.denominator == 1 else rf"\tfrac{{{x.numerator}}}{{{x.denominator}}}"


ALT = ("Three triangles. The first is narrow, with corners 0, 5 and 1 and sides one fifth, 1 and 1. The second has "
       "three equal sides, with corners 5, 10 and 20 and all sides one fifth. The third is narrow, with corners 0, 1 "
       "and one fifth and sides 1, 5 and 5.")


@figure("t2-padl-triangles", size=(FULL, 2.2), alt=ALT)
def plot(c):
    c.view(-2.65, 2.65, -0.42, 1.78)
    for x0, high, (a, b, t), (s, u, _) in zip((-1.75, 0, 1.75), (1.4, 1.1, 1.4), TRIANGLES, SIDES):
        half = high * float(s) / math.sqrt(float(4 * u * u - s * s))
        assert math.isclose(math.hypot(half, high) / (2 * half), float(u / s))
        p, q, r = (x0 - half, 0), (x0 + half, 0), (x0, high)
        c.polygon([p, q, r], fill=tint("accent", 0.85), color="accent", width=1.0)
        c.label(((p[0] + q[0]) / 2, 0), tex(s), pos="below", size="footnotesize", color="accent")
        c.label(((p[0] + r[0]) / 2, high / 2), tex(F(u)), pos="left", size="footnotesize", color="accent", gap=3)
        c.label(((q[0] + r[0]) / 2, high / 2), tex(F(u)), pos="right", size="footnotesize", color="accent", gap=3)
        c.point(p, tex(a), pos="left", color="ink")
        c.point(q, tex(b), pos="right", color="ink")
        c.point(r, tex(t), pos="above", color="ink")
