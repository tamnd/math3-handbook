"""D7, Chapter 6, fig:sset-kruskal-katona. The smallest shadow of m triples, and the bound of Lovász.

The method: the exact values come from the cascade of m, and the program checks them against the shadow of the first m
triples in colex order. The curve is drawn from the parameter x: the point (binom(x, 3), binom(x, 2)).
"""

import os
import sys
from itertools import combinations
from math import comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ssetkit import colex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

M = 35


def bound(m, k=3):
    total = 0
    while m:
        a = k
        while comb(a + 1, k) <= m:
            a += 1
        total, m, k = total + comb(a, k - 1), m - comb(a, k), k - 1
    return total


VALUES = [bound(m) for m in range(M + 1)]
FIRST = colex(7, 3)
for m in range(M + 1):
    assert len({p for t in FIRST[:m] for p in combinations(t, 2)}) == VALUES[m]


def curve(x):
    return (x * (x - 1) * (x - 2) / 6, x * (x - 1) / 2)


CURVE = [curve(3 + 4 * i / 200) for i in range(201)]
MEET = [m for m in range(1, M + 1) if any(comb(a, 3) == m for a in range(3, 8))]
assert MEET == [1, 4, 10, 20, 35] and all(VALUES[comb(a, 3)] == comb(a, 2) for a in range(3, 8))
ALT = ("A graph of the smallest shadow of m triples for m from 0 to 35. The 36 points rise in steps from 0 at m = 0 "
       "and 3 at m = 1 to 21 at m = 35. A smooth curve runs below the points from (1, 3) to (35, 21) and touches them "
       "at m = 1, 4, 10, 20 and 35, where larger points are drawn.")


@figure("d7-sset-kruskal-katona", size=(FULL, 2.6), alt=ALT)
def shadow(c):
    c.axes(0, 37, 0, 23, xlabel="m", ylabel="\\partial_3(m)", xticks=[1, 4, 10, 20, 35], yticks=[3, 6, 10, 15, 21])
    c.curve(CURVE, color="accent", width=1.1)
    for m, v in enumerate(VALUES):
        c.point((m, v), r=2.5 if m in MEET else 1.5, color="accent" if m in MEET else "ink")
