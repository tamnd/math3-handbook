"""T8, Chapter 2, fig:dcfr-constant. The numbers q ||q x|| for the golden ratio and for sqrt 2, with 1 <= q <= 100.

The program computes them with 60 digits, checks that the smallest values belong to the denominators of the convergents,
and that these tend to 1/sqrt 5 and 1/sqrt 8.
"""

from math import isqrt, sqrt

from mhb.figlib import FULL, figure

ONE = 10 ** 60
GOLD = (ONE + isqrt(5 * ONE * ONE)) // 2
ROOT = isqrt(2 * ONE * ONE)
QMAX = 100


def value(q, x):
    f = q * x % ONE
    return q * min(f, ONE - f) / ONE


def denominators(quotient, first):
    a, b = 1, first
    out = {1}
    while b <= QMAX:
        out.add(b)
        a, b = b, quotient * b + a
    return out


GOLDEN = denominators(1, 1)
PELL = denominators(2, 2)
assert sorted(GOLDEN) == [1, 2, 3, 5, 8, 13, 21, 34, 55, 89] and sorted(PELL) == [1, 2, 5, 12, 29, 70]
for x, dens, lim in ((GOLD, GOLDEN, 1 / sqrt(5)), (ROOT, PELL, 1 / sqrt(8))):
    best = max(value(q, x) for q in dens)
    others = min(value(q, x) for q in range(1, QMAX + 1) if q not in dens)
    assert best < others or x == ROOT
    assert all(abs(value(q, x) - lim) < 0.5 / q for q in dens)
assert min(value(q, ROOT) for q in range(1, QMAX + 1) if q not in PELL) > 0.49

TOP = 3.0
ALT = ("Two panels of dots over q from 1 to 100, up to the height 3. Most dots are scattered. The dots of the Fibonacci "
       "numbers on the left lie near the dashed line at 0.447, and the dots of 1, 2, 5, 12, 29 and 70 on the right lie "
       "near the dashed line at 0.354. No other dots lie so low.")


@figure("t8-dcfr-constant", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def plot(a, b):
    for c, x, dens, lim, name in ((a, GOLD, GOLDEN, 1 / sqrt(5), r"\tfrac{1}{\sqrt5}"),
                                  (b, ROOT, PELL, 1 / sqrt(8), r"\tfrac{1}{\sqrt8}")):
        c.view(-16, 108, -0.45, TOP + 0.35)
        c.axes(0, QMAX + 5, 0, TOP + 0.3, xlabel="q", xticks=[50, 100], yticks=[1, 2, 3], over=0)
        c.segment((0, lim), (QMAX, lim), color="series1", width=0.6, dash="dashed")
        c.label((0, lim), name, pos="left", size="scriptsize", color="series1")
        for q in range(1, QMAX + 1):
            v = value(q, x)
            if q in dens:
                c.point((q, v), color="series1", r=1.7)
            elif v <= TOP:
                c.point((q, v), color="muted", r=0.8)
