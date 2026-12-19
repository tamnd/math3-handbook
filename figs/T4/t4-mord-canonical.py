"""T4, Chapter 4, fig:mord-canonical.

The values h(2^n P)/4^n for P = (0, 0) on y^2 + y = x^3 - x and n = 0, ..., 12, as dots, against the dashed line at
their limit, the canonical height 0.0511114. The values rise, and from n = 4 on they lie within 1.1e-5 of the limit,
too close to the line to tell apart at this scale.

The method: the values for n <= 6 are computed here with exact fractions by the tangent formula. The values for
n = 7 to 12, whose x-coordinates have up to about 372 000 digits, come from the same doubling run in exact integers
and are listed to 10 digits; the program checks that its own values for n <= 6 agree with the list, that the list
increases, and that from n = 4 on it is within 1.1e-5 of the limit.
"""

from fractions import Fraction as Fr
from math import log

from mhb.figlib import FULL, figure

LIMIT = 0.0511114082
VALUES = [0.0, 0.0, 0.0433216988, 0.0502949348, 0.0511006336, 0.0511007835, 0.0511013666, 0.0511034200,
          0.0511106493, 0.0511114082, 0.0511114082, 0.0511114082, 0.0511114082]


def double(p):
    x, y = p
    lam = (3 * x * x - 1) / (2 * y + 1)
    x3 = lam * lam - 2 * x
    return (x3, -lam * x3 - (y - lam * x) - 1)


Q = (Fr(0), Fr(0))
for n in range(7):
    assert Q[1] ** 2 + Q[1] == Q[0] ** 3 - Q[0]
    v = log(max(abs(Q[0].numerator), Q[0].denominator)) / 4 ** n
    assert abs(v - VALUES[n]) < 1e-9
    Q = double(Q)
assert all(a <= b for a, b in zip(VALUES, VALUES[1:]))
assert all(abs(v - LIMIT) < 1.1e-5 for v in VALUES[4:])

ALT = ("A plot of thirteen dots for n from 0 to 12 against a dashed horizontal line near 0.0511. The dots at n = 0 "
       "and 1 sit at 0, the dot at n = 2 is at 0.043, the dot at n = 3 at 0.050, and from n = 4 on the dots lie on "
       "the dashed line.")


@figure("t4-mord-canonical", size=(FULL, 2.1), aspect="auto", alt=ALT)
def canonical(c):
    k = 1000        # the vertical axis is drawn in units of 0.001
    c.view(-1.6, 14.0, -8, 62)
    c.axes(0, 13, 0, 57, xlabel="n", ylabel=r"h(2^nP)/4^n", xticks=[2, 4, 6, 8, 10, 12],
           yticks=[10, 20, 30, 40, 50], yticklabels=["0.01", "0.02", "0.03", "0.04", "0.05"], over=0.6)
    c.segment((0, k * LIMIT), (13, k * LIMIT), color="accent", width=0.8, dash="dashed")
    c.label((13, k * LIMIT), r"\hat{h}(P) = 0.0511", pos="below left", color="accent")
    for n, v in enumerate(VALUES):
        c.point((n, k * v), r=1.7)
