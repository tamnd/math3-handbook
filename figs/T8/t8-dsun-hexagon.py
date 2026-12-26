"""T8, Chapter 10, fig:dsun-hexagon. The solutions of x + y = 1 in units for the primes 2 and 3, and three balls of the height.

The program lists all solutions with exponents up to 12, finds 21, and checks that no height is above log 9.
"""

import math
from fractions import Fraction as F

from mhb.figlib import figure

L2, L3 = math.log(2), math.log(3)


def exponents(x):
    """The exponents (a, b) of |x| = 2^a 3^b, or None."""
    n, d, out = abs(x.numerator), x.denominator, []
    for p in (2, 3):
        e = 0
        while n % p == 0:
            n, e = n // p, e + 1
        while d % p == 0:
            d, e = d // p, e - 1
        out.append(e)
    return tuple(out) if n == d == 1 else None


SOL = {}
for a in range(-12, 13):
    for b in range(-12, 13):
        for s in (1, -1):
            x = s * F(2) ** a * F(3) ** b
            if x != 1 and exponents(1 - x) is not None:
                SOL.setdefault((a, b), []).append(s)
assert sum(len(v) for v in SOL.values()) == 21


def height(a, b):
    return (abs(a * L2 + b * L3) + abs(a) * L2 + abs(b) * L3) / 2


assert abs(max(height(*p) for p in SOL) - math.log(9)) < 1e-12


def hexagon(t):
    p = [(t / L2, 0), (0, t / L3), (-t / L2, t / L3), (-t / L2, 0), (0, -t / L3), (t / L2, -t / L3)]
    assert all(abs(height(*q) - t) < 1e-12 for q in p)
    return p


ALT = ("Three hexagons with the center 0 in a plane with the coordinates a and b, one inside the other, for the heights log 2, log 4 "
       "and log 9. The 21 solutions lie at 17 points in or on the largest hexagon. A disk marks a positive x, a ring a negative x.")


@figure("t8-dsun-hexagon", size=(4.4, 3.0), aspect="equal", alt=ALT)
def plot(c):
    c.view(-4.2, 4.6, -2.7, 2.8)
    for t, dash in ((2, "solid"), (4, "solid"), (9, "solid")):
        c.path(hexagon(math.log(t)), color="series1", width=0.9, closed=True, fill=None)
    c.axes(-3.8, 3.8, -2.4, 2.4, xlabel="a", ylabel="b", xticks=[], yticks=[], zero="", over=0.2)
    for at, k in (((-2.75, 0.22), -3), ((-1.72, 0.22), -2), ((-0.7, 0.22), -1), ((1.25, 0.2), 1), ((2.2, 0.22), 2), ((3.4, 0.22), 3),
                  ((0.28, 2.22), 2), ((-0.3, 1), 1), ((0.36, -1), -1), ((0.36, -2.22), -2)):
        c.label(at, str(k), pos="center", size="footnotesize")
    for p, signs in SOL.items():
        if 1 in signs:
            c.point(p, color="series2", r=2.0)
        if -1 in signs:
            c.circle(p, 0.12, color="ink", width=0.8)
    for t, name in ((2, r"\log2"), (4, r"\log4"), (9, r"\log9")):
        r = math.log(t)
        c.label((0.5 * r / L2, 0.5 * r / L3), name, pos="above right", color="series1", size="footnotesize", gap=1)
