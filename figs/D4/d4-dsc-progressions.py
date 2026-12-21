"""D4, Chapter 10, fig:dsc-progressions. A random coloring of [64] and its worst arithmetic progression.

The program colors the points 1, ..., 64 with random.Random(3), each point +1 or -1 with probability 1/2 (the cell is
dark for +1 and light for -1). It lists the arithmetic progressions {a, a + d, ..., a + (k - 1) d} in [64] in the
order of Progressions in examples/D4/discrepancy: the 64 one-point sets, then every progression with k >= 2 points by
step d, first point a and last point. It finds the first progression with the largest |x(P)|, and marks its points
with dots. The program checks the number m of progressions, the largest sum, the worst progression, and that the
largest sum is at most sqrt(2 n ln(2m)) and sqrt(6 n ln(2n)), the bounds of prop:dsc-progressions, with the values
that the caption gives.
"""

import random
from math import log, sqrt

from mhb.figlib import FULL, figure

N = 64
rng = random.Random(3)
X = [rng.choice((-1, 1)) for _ in range(N)]
APS = [[a] for a in range(N)]
for d in range(1, N):
    for a in range(N - d):
        for last in range(a + d, N, d):
            APS.append(list(range(a, last + 1, d)))
M = len(APS)
SUMS = [sum(X[j] for j in p) for p in APS]
DISC = max(abs(s) for s in SUMS)
WORST = APS[[abs(s) for s in SUMS].index(DISC)]
B1, B2 = sqrt(2 * N * log(2 * M)), sqrt(6 * N * log(2 * N))
assert M == 7888 and M <= N ** 3, M
assert DISC == 13 and (WORST[0] + 1, WORST[1] - WORST[0], len(WORST)) == (25, 2, 19), (DISC, WORST)
assert DISC <= B1 <= B2 and 35.1 < B1 < 35.2 and 43.1 < B2 < 43.2, (B1, B2)

ALT = ("A row of 64 cells, dark or light at random, for a coloring of the points 1 to 64. Dots below some of the "
       "cells mark the points of one arithmetic progression, the one with the largest sum.")


@figure("d4-dsc-progressions", size=(FULL, 1.0), alt=ALT)
def progressions(c):
    for j, v in enumerate(X):
        c.region([(j, 0), (j + 1, 0), (j + 1, 2), (j, 2)], color="accent", k=0.45 if v > 0 else 0.88,
                 edge="muted", width=0.3)
    for j in WORST:
        c.point((j + 0.5, -0.7), color="accent", r=1.6)
    for j in (0, 15, 31, 47, 63):
        c.label((j + 0.5, 2), str(j + 1), pos="above", size="scriptsize")
