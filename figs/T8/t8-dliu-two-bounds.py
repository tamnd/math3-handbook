"""T8, Chapter 3, fig:dliu-two-bounds. The logarithm of d_n^2 |b_n zeta(2) - a_n|, its upper bound and the lower bound -log 1000.

The program computes a_n and b_n from the expansion of Beukers's integral with fractions, and zeta(2) = pi^2/6 with 120
decimals. It checks that the upper bound log(d_n^2 delta^n zeta(2)) is below -log 1000 for the first time at n = 10.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, lcm, log, pi, sqrt

from mhb.figlib import FULL, figure

LAST, Q = 24, 1000
getcontext().prec = 130


def arctan(n):
    total, power, k = Decimal(0), Decimal(1) / n, 0
    while power > Decimal(10) ** -128:
        total += power / (2 * k + 1) * (-1) ** k
        power /= n * n
        k += 1
    return total


PI = 16 * arctan(5) - 4 * arctan(239)
ZETA = PI * PI / 6
assert abs(float(PI) - pi) < 1e-15


def form(n):
    """d_n^2 a_n and d_n^2 b_n as integers."""
    a, b = Fraction(0), 0
    for r in range(n + 1):
        for s in range(n + 1):
            c = (-1) ** (r + s) * comb(n, r) * comb(n + r, r) * comb(n, s)
            if r == s:
                b += c
                a += c * sum(Fraction(1, i * i) for i in range(1, r + 1))
            else:
                lo, hi = min(r, s), max(r, s)
                a -= c * sum(Fraction(1, i) for i in range(lo + 1, hi + 1)) / (hi - lo)
    d = lcm(*range(1, n + 1)) ** 2
    assert (d * a).denominator == 1
    return int(d * a), d * b, d


DELTA = ((sqrt(5) - 1) / 2) ** 5
DOTS, UPPER = [], []
for n in range(1, LAST + 1):
    a, b, d = form(n)
    x = Decimal(b) * ZETA - Decimal(a)
    assert (x > 0) == (n % 2 == 0)
    DOTS.append((n, float(abs(x).ln())))
    UPPER.append((n, log(d) + n * log(DELTA) + log(pi * pi / 6)))
    assert DOTS[-1][1] < UPPER[-1][1]
FIRST = next(n for n, y in UPPER if y < -log(Q))
assert FIRST == 10

ALT = ("Dots for n from 1 to 24 that fall from about -3 to below -14, with a jump upward at each prime from 5 on. A "
       "thin line above them is their upper bound. A dashed horizontal line at -log 1000, about -6.9, is above the "
       "thin line from n = 10 on for many n. The first such point is marked.")


@figure("t8-dliu-two-bounds", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    low = min(y for _, y in DOTS) - 1
    c.view(-1.6, 29.5, low - 0.6, 3.2)
    c.axes(0, 25.2, low, 1.8, xlabel="n", ylabel="", xticks=[5, 10, 15, 20], yticks=[-5, -10, -15], over=0)
    c.segment((0, -log(Q)), (24.6, -log(Q)), color="series2", dash="dashed", width=0.9)
    c.label((24.8, -log(Q)), r"-\log 1000", pos="right", size="scriptsize", color="series2")
    c.path(UPPER, color="series1", width=0.8)
    for p in DOTS:
        c.point(p, color="ink", r=1.2)
    c.point(UPPER[FIRST - 1], color="series1", r=1.8)
