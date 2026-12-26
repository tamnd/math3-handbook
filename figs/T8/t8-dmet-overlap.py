"""T8, Chapter 11, fig:dmet-overlap. The sets A_12 and A_18 for psi = 1/2, and their intersection.

All ends are exact fractions. The intersection consists of four intervals of length 1/24.
"""

from fractions import Fraction as Fr
from math import gcd

from mhb.figlib import figure

HALF = Fr(1, 2)


def intervals(q):
    return [(Fr(a, q) - HALF / q, Fr(a, q) + HALF / q) for a in range(1, q) if gcd(a, q) == 1]


A, B = intervals(12), intervals(18)
MEET = sorted((max(a, x), min(b, y)) for a, b in A for x, y in B if max(a, x) < min(b, y))
assert len(A) == 4 and len(B) == 6
assert len(MEET) == 4 and all(b - a == Fr(1, 24) for a, b in MEET)

ALT = ("Three rows over the interval from 0 to 1. The first row has the four intervals round 1/12, 5/12, 7/12 and 11/12, the second "
       "the six shorter intervals round 1/18, 5/18, 7/18, 11/18, 13/18 and 17/18. The third row has the four pieces of length 1/24 "
       "that lie in both, one near each of the four fractions with the denominator 12.")


@figure("t8-dmet-overlap", size=(5.2, 1.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.17, 1.04, -0.75, 4.0)
    for a, b in MEET:
        c.region([(float(a), 0), (float(b), 0), (float(b), 3.2), (float(a), 3.2)], color="ink", k=0.9)
    for y, name, ivs, q, color in ((3, "A_{12}", A, 12, "series1"), (1.7, "A_{18}", B, 18, "series2")):
        c.segment((0, y), (1, y), color="light", width=0.5)
        c.label((-0.02, y), name, pos="left")
        for a, b in ivs:
            a, b = float(a), float(b)
            c.polygon([(a, y - 0.2), (b, y - 0.2), (b, y + 0.2), (a, y + 0.2)], color=None, fill=color)
            c.label(((a + b) / 2, y + 0.2), rf"\frac{{{round((a + b) / 2 * q)}}}{{{q}}}", pos="above", size="footnotesize", gap=1.4)
    c.segment((0, 0.4), (1, 0.4), color="light", width=0.5)
    c.label((-0.02, 0.4), r"A_{12} \cap A_{18}", pos="left")
    for a, b in MEET:
        a, b = float(a), float(b)
        c.polygon([(a, 0.2), (b, 0.2), (b, 0.6), (a, 0.6)], color=None, fill="ink")
    c.label((0, 0.2), "0", pos="below", size="footnotesize")
    c.label((1, 0.2), "1", pos="below", size="footnotesize")
