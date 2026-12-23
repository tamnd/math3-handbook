"""T5, Chapter 1, fig:labs-triangles. Three triangles in nonarchimedean valued fields with their side lengths.

The corners are 0, 4, 6 in Q with the 2-adic distance, 0, 1, 2 in Q with the 3-adic distance, and 0, 1, 1 + t in
F_3((t)) with the distance 3^-ord. The lengths are computed from the corners, and each triangle is drawn to its own
scale with these lengths. The program checks that the two longest sides are equal.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint


def size(p):
    def f(x, y):
        n, k = x - y, 0
        while n % p == 0:
            n, k = n // p, k + 1
        return F(1, p) ** k
    return f


def series(x, y):
    """The distance of two polynomials over F_3, given by their coefficients."""
    return F(1, 3) ** next(i for i in range(2) if (x[i] - y[i]) % 3)


# the corners (left, right, top) with their names; left and right are the ends of the shortest side
TRIANGLES = [(size(2), (0, 4, 6), ("0", "4", "6")), (size(3), (0, 1, 2), ("0", "1", "2")),
             (series, ((1, 0), (1, 1), (0, 0)), ("1", "1 + t", "0"))]
SIDES = []
for dist, (a, b, t), _ in TRIANGLES:
    s = dist(a, b), dist(a, t), dist(b, t)
    assert s[0] <= s[1] == s[2]
    SIDES.append(s[:2])
assert SIDES == [(F(1, 4), F(1, 2)), (1, 1), (F(1, 3), 1)]


def tex(x):
    return str(x) if x.denominator == 1 else rf"\tfrac{{{x.numerator}}}{{{x.denominator}}}"


ALT = ("Three triangles. The first is narrow, with corners 0, 4 and 6 and sides one quarter, one half and one half. The "
       "second has three equal sides of length 1, with corners 0, 1 and 2. The third is narrow, with corners 1, 1 + t "
       "and 0 and sides one third, 1 and 1.")


@figure("t5-labs-triangles", size=(FULL, 2.3), alt=ALT)
def plot(c):
    c.view(-2.65, 2.65, -0.62, 1.75)
    fields = (r"\mathbb{Q},\ \lvert x \rvert_2", r"\mathbb{Q},\ \lvert x \rvert_3", r"\mathbb{F}_3((t))")
    for x0, high, (_, _, names), (s, u), field in zip((-1.8, 0, 1.8), (1.35, 1.15, 1.35), TRIANGLES, SIDES, fields):
        half = high * float(s) / math.sqrt(float(4 * u * u - s * s))
        assert math.isclose(math.hypot(half, high) / (2 * half), float(u / s))
        p, q, r = (x0 - half, 0), (x0 + half, 0), (x0, high)
        c.polygon([p, q, r], fill=tint("accent", 0.85), color="accent", width=1.0)
        c.label((x0, 0), tex(F(s)), pos="below", size="footnotesize", color="accent")
        c.label(((p[0] + r[0]) / 2, high / 2), tex(F(u)), pos="left", size="footnotesize", color="accent", gap=3)
        c.label(((q[0] + r[0]) / 2, high / 2), tex(F(u)), pos="right", size="footnotesize", color="accent", gap=3)
        for at, name, pos in zip((p, q, r), names, ("left", "right", "above")):
            c.point(at, name, pos=pos, color="ink")
        c.label((x0, -0.34), field, pos="below", size="footnotesize", color="muted")
