"""T4, Chapter 4, fig:mord-height-growth.

The naive heights h(nP) = log H(x(nP)) of the multiples of P = (0, 0) on y^2 + y = x^3 - x for n = 1, ..., 20, as
dots, against the parabola 0.0511 n^2, whose coefficient is the canonical height of P from Section 4.7.

The method: the program computes the multiples with exact fractions by the chord and tangent formulas, checks that
each lies on the curve, takes the heights of their x-coordinates, and checks the values h(5P) = log 4,
h(10P) = 5.08 and h(20P) = 20.34 of the text, and that every dot lies within 0.5 of the parabola.
"""

from fractions import Fraction as Fr
from math import log

from mhb.figlib import FULL, figure

HHAT = 0.0511114


def add(p, q):
    """The sum on y^2 + y = x^3 - x; None is O."""
    if p is None:
        return q
    if q is None:
        return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2:
        if y1 + y2 + 1 == 0:
            return None
        lam = (3 * x1 * x1 - 1) / (2 * y1 + 1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, -lam * x3 - (y1 - lam * x1) - 1)


H, Q = {}, None
for n in range(1, 21):
    Q = add(Q, (Fr(0), Fr(0)))
    assert Q[1] ** 2 + Q[1] == Q[0] ** 3 - Q[0]
    H[n] = log(max(abs(Q[0].numerator), Q[0].denominator))
assert abs(H[5] - log(4)) < 1e-12 and round(H[10], 2) == 5.08 and round(H[20], 2) == 20.34
assert all(abs(H[n] - HHAT * n * n) < 0.5 for n in H)

ALT = ("A plot of twenty dots for n from 1 to 20, with heights from 0 up to about 20, and a smooth dashed parabola "
       "through them. The first three dots sit at height 0, and the dots then climb with the parabola, a little above "
       "or below it, to about 20 at n = 20.")


@figure("t4-mord-height-growth", size=(FULL, 2.3), aspect="auto", alt=ALT)
def growth(c):
    c.view(-1.5, 22.5, -2.5, 23.5)
    c.axes(0, 21, 0, 21.5, xlabel="n", ylabel="h(nP)", xticks=[5, 10, 15, 20], yticks=[5, 10, 15, 20], over=0.5)
    c.function(lambda t: HHAT * t * t, 0, 20.5, color="accent", width=0.9, dash="dashed")
    for n, h in H.items():
        c.point((n, h), r=1.6)
    c.label((17.2, HHAT * 17.2 ** 2 + 1.0), r"0.0511\,n^2", pos="left", color="accent")
