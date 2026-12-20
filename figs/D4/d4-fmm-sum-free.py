"""D4, Chapter 1, fig:fmm-sum-free. A random multiplier puts a third of B in the middle third.

The prime is p = 17 = 3k + 2 with k = 5, and the middle third is C = {6, ..., 11}, with |C| = 6 = k + 1 of the 16
nonzero residues. The set is B = {2, 3, 5, 7, 11, 13}. Panel (a) draws the residues modulo 17 on a circle with C as
a thick arc, and the points x b modulo 17 for the best multiplier x = 2, labelled by b; the three in C give the
sum-free set {3, 5, 13}. Panel (b) plots, for each x = 1, ..., 16, the number of b in B with x b in C, with the mean
6 * 6/16 = 2.25 dashed and the level |B|/3 = 2 dotted. The program checks that C is sum-free modulo 17, the mean,
that x = 2 is a best multiplier with 3 hits, and that {3, 5, 13} is sum-free in the integers.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

P, K = 17, 5
C = set(range(K + 1, 2 * K + 2))
assert len(C) == K + 1 and P == 3 * K + 2
assert not any((x + y) % P in C for x in C for y in C)
B = [2, 3, 5, 7, 11, 13]
HITS = [sum(1 for b in B if x * b % P in C) for x in range(1, P)]
assert Fraction(sum(HITS), P - 1) == Fraction(len(B) * len(C), P - 1) == Fraction(9, 4)
X = 1 + HITS.index(max(HITS))
assert X == 2 and max(HITS) == 3
S = [b for b in B if X * b % P in C]
assert S == [3, 5, 13] and not any(x + y in S for x in S for y in S)


def at(r, rad=1.0):
    t = math.pi / 2 - 2 * math.pi * r / P
    return (rad * math.cos(t), rad * math.sin(t))


ALT = ("Two panels. (a) A circle with the residues 0 to 16 modulo 17 marked, a thick arc over 6 to 11, and six dots "
       "for 2b with b in B, three of them on the arc, labelled 3, 5 and 13. (b) Bars for the multipliers x from 1 to "
       "16, each of height 2 or 3, with a dashed line at the mean 2.25 just above a dotted line at 2.")


@figure("d4-fmm-sum-free", size=(FULL, 2.4), panels=2, share=False, aspect="auto", ratios=(1, 1.4), alt=ALT)
def sum_free(a, b):
    a.circle((0, 0), 1.0, color="light", width=0.6)
    lo, hi = min(C) - 0.5, max(C) + 0.5
    a.polyline([at(lo + (hi - lo) * t / 40) for t in range(41)], color="series1", width=2.4)
    for r in range(P):
        a.label(at(r, 1.22), str(r), pos="center", size="scriptsize", color="muted")
    for bb in B:
        r = X * bb % P
        col = "series1" if r in C else "series2"
        a.point(at(r), f"b={bb}", pos=90 - 360 * r / P + 180, color=col, r=2.4, size="scriptsize")
    a.caption = r"the points $2b$ modulo $17$"
    b.axes(0, 16.8, 0, 4, xlabel="x", ylabel="", xticks=[1, 4, 8, 12, 16], yticks=[1, 2, 3], origin=(0, 0),
           zero="", over=0.5)
    for x, h in enumerate(HITS, start=1):
        b.region([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, h), (x - 0.3, h)], color="series1", edge="series1",
                 width=0.5)
    b.segment((0, 2.25), (16.8, 2.25), color="series2", dash="dashed", width=0.8)
    b.segment((0, 2), (16.8, 2), color="muted", dash="dotted", width=0.8)
    b.caption = r"hits of $xB$ in the middle third"
