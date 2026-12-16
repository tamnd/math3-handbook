"""D3, Chapter 9, fig:dig-landau. The four score sequences of tournaments on four vertices, against the staircase.

The method: the program computes the score sequences of all 64 tournaments on four vertices, checks that they are
exactly (0, 1, 2, 3), (0, 2, 2, 2), (1, 1, 1, 3) and (1, 1, 2, 2), and that each satisfies Landau's condition: the
partial sums are at least 0, 1, 3, 6, with total 6.
"""

import os
import sys
from itertools import combinations, product
from math import comb

from mhb.figlib import WIDE, figure  # noqa: E402

PAIRS = list(combinations(range(4), 2))
SEQS = set()
for bits in product([0, 1], repeat=len(PAIRS)):
    s = [0] * 4
    for (u, v), x in zip(PAIRS, bits):
        s[u if x else v] += 1
    SEQS.add(tuple(sorted(s)))
SEQS = sorted(SEQS)
assert SEQS == [(0, 1, 2, 3), (0, 2, 2, 2), (1, 1, 1, 3), (1, 1, 2, 2)]
for s in SEQS:
    assert all(sum(s[:k]) >= comb(k, 2) for k in range(1, 5)) and sum(s) == 6
W = 0.32

ALT = ("Four panels, one for each score sequence 0 1 2 3, 0 2 2 2, 1 1 1 3 and 1 1 2 2. Each panel has four colored "
       "columns of these heights and a dashed staircase outline of heights 0, 1, 2, 3 behind them.")


@figure("d3-dig-landau", size=(WIDE * 1.1, 1.3), panels=4, alt=ALT)
def landau(*panels):
    for c, s in zip(panels, SEQS):
        c.segment((-0.6, 0), (3.6, 0), color="muted")
        for i, h in enumerate(s):
            if h:
                c.region([(i - W, 0), (i + W, 0), (i + W, h), (i - W, h)], color="series1", edge="series1")
        stair = [(-0.5, 0)]
        for i in range(4):
            stair += [(i - 0.5, i), (i + 0.5, i)]
        stair += [(3.5, 0)]
        c.path(stair, color="ink", dash="dashed")
        for i, h in enumerate(s):
            c.label((i, 0), str(h), pos="below", math=True)
        c.caption = "(" + ", ".join(map(str, s)) + ")"
