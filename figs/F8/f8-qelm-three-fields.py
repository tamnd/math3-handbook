"""F8 Chapter 4, fig:qelm-three-fields. The solvable equations x^2 + bx + c = 0 over the fields C, R and Q.

The program goes through the 81 pairs of integers b, c with |b|, |c| <= 4. Over R it uses b^2 >= 4c. Over Q it uses that
b^2 - 4c is a square, and it checks this against a direct search for a rational solution, which must be an integer
between -8 and 8.
"""

from math import isqrt

from mhb.figlib import FULL, figure

N = 4
PTS = [(b, c) for b in range(-N, N + 1) for c in range(-N, N + 1)]


def real(b, c):
    return b * b - 4 * c >= 0


def rational(b, c):
    d = b * b - 4 * c
    return d >= 0 and isqrt(d) ** 2 == d


assert all(rational(b, c) == any(x * x + b * x + c == 0 for x in range(-9, 10)) for b, c in PTS)
assert all(real(b, c) for b, c in PTS if rational(b, c)) and not rational(1, -1) and real(1, -1)
COUNT = (len(PTS), sum(real(*p) for p in PTS), sum(rational(*p) for p in PTS))
assert COUNT == (81, 59, 25)

ALT = ("Three grids of 9 by 9 points in the plane of b and c, each with the curve b^2 = 4c. Over the complex numbers "
       "all points are full. Over the real numbers the points on and below the curve are full, and the points above "
       "it are empty circles. Over the rational numbers only some points on and below the curve are full, 25 of the "
       "81.")


@figure("f8-qelm-three-fields", size=(FULL * 0.98, 2.0), panels=3, alt=ALT)
def three_fields(c1, c2, c3):
    for c, name, test in ((c1, r"over $\mathbb{C}$", lambda b, k: True), (c2, r"over $\mathbb{R}$", real),
                          (c3, r"over $\mathbb{Q}$", rational)):
        c.view(-5.0, 5.7, -4.8, 5.6)
        c.arrow((-4.6, 0), (5.1, 0), color="muted", width=0.5)
        c.arrow((0, -4.6), (0, 5.1), color="muted", width=0.5)
        c.label((5.1, 0), "b", pos="right", size="small", gap=1)
        c.label((0, 5.1), "c", pos="right", size="small", gap=2)
        c.curve([(-4.2 + 0.1 * i, (-4.2 + 0.1 * i) ** 2 / 4) for i in range(85)], width=1.0)
        for p in PTS:
            c.point(p, r=1.7, hollow=not test(*p))
        c.caption = name
