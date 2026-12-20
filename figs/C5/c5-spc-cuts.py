"""C5, Chapter 9, fig:spc-cuts. Two complete graphs on five vertices joined by two edges, with a leaf on the left
one. Left: the least cut, of weight 1, cuts off the leaf, with ratio cut 1.1 and normalized cut 46/45. Right: the
cut between the two groups, of weight 2, with ratio cut 11/15 and normalized cut 23/132. The program checks these
values and that the leaf is the only set with a cut of weight 1."""

import math
from fractions import Fraction

import numpy as np

from _spc import cut, cut_example, ncut, ratio_cut
from mhb.figlib import FULL, figure

W = cut_example()
LEAF = np.arange(11) == 10
RIGHT = (np.arange(11) >= 5) & (np.arange(11) <= 9)
assert cut(W, LEAF) == 1 and math.isclose(ratio_cut(W, LEAF), 1.1)
assert Fraction(ncut(W, LEAF)).limit_denominator(1000) == Fraction(46, 45) and round(ncut(W, LEAF), 4) == 1.0222
assert cut(W, RIGHT) == 2
assert Fraction(ratio_cut(W, RIGHT)).limit_denominator(1000) == Fraction(11, 15)
assert Fraction(ncut(W, RIGHT)).limit_denominator(1000) == Fraction(23, 132)
assert [round(ratio_cut(W, RIGHT), 4), round(ncut(W, RIGHT), 4)] == [0.7333, 0.1742]
ONE = [m for m in range(1, 1 << 10) if cut(W, np.array([(m >> i) & 1 == 1 for i in range(11)])) == 1]
assert ONE == [(1 << 10) - 1]                      # only the leaf (or its complement) has a cut of weight 1


def pentagon(cx, angles):
    return [(cx + math.cos(math.radians(t)), math.sin(math.radians(t))) for t in angles]


POS = pentagon(0, [180, 252, 324, 36, 108]) + pentagon(3.2, [0, 288, 216, 144, 72]) + [(-1.9, 0)]
EDGES = [(i, j) for i in range(11) for j in range(i + 1, 11) if W[i, j]]

ALT = ("Two copies of the same graph: two pentagons with all their diagonals, joined by two horizontal edges, and "
       "one extra vertex hanging off the left pentagon. Left: a dashed line cuts the single edge to the extra "
       "vertex, which is drawn in the accent colour. Right: a dashed line between the pentagons cuts the two edges "
       "that join them, both in the accent colour.")


@figure("c5-spc-cuts", size=(FULL, 1.6), panels=2, alt=ALT)
def cuts(a, b):
    for c, S, x in ((a, LEAF, -1.45), (b, RIGHT, 1.6)):
        c.view(-2.2, 4.4, -1.25, 1.25)
        for i, j in EDGES:
            hit = S[i] != S[j]
            c.segment(POS[i], POS[j], color="accent" if hit else "muted", width=1.1 if hit else 0.5)
        c.segment((x, -1.15), (x, 1.15), color="ink", width=0.6, dash="dashed")
        for p in POS:
            c.point(p, color="ink", r=1.8)
    a.caption = r"least cut: RatioCut $1.1$, Ncut $1.0222$"
    b.caption = r"groups: RatioCut $0.7333$, Ncut $0.1742$"
