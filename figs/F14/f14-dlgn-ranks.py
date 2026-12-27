"""F14, Chapter 12, fig:dlgn-ranks. The 15 partitions of 4 points, in groups by the number of blocks.

The program makes all partitions of two points above and two points below. For n = 1, 2, 3, 4 it computes the rank of
the matrices of the 15 diagrams for n colors and checks that it is the number of partitions with at most n blocks:
1, 8, 14, 15.
"""

from itertools import product

import numpy as np

from mhb.figlib import FULL, figure

from _strings14 import down, strand, turn


def partitions(n):
    if n == 0:
        return [[]]
    return [p + [b] for p in partitions(n - 1) for b in range(max(p, default=-1) + 2)]


ALL = sorted(partitions(4), key=lambda p: (max(p), p))      # points: 0, 1 above and 2, 3 below
GROUPS = [[p for p in ALL if max(p) + 1 == k] for k in (1, 2, 3, 4)]
assert [len(g) for g in GROUPS] == [1, 7, 6, 1]


def rank(n):
    rows = [[all(c[i] == c[j] for i in range(4) for j in range(i) if p[i] == p[j]) for c in product(range(n), repeat=4)]
            for p in ALL]
    return int(np.linalg.matrix_rank(np.array(rows, float)))


RANKS = [rank(n) for n in (1, 2, 3, 4)]
assert RANKS == [1, 8, 14, 15]

ALT = ("All fifteen partitions of two points above and two points below, drawn as small diagrams in four groups. One diagram has "
       "one block, seven have two blocks, six have three blocks and one has four blocks. Under the groups four brackets, all from "
       "the left, show the sums 1 for n = 1, 8 for n = 2, 14 for n = 3 and 15 for n = 4.")


@figure("f14-dlgn-ranks", size=(FULL, 2.15), alt=ALT)
def draw(a):
    W, H, STEP, GAP = 0.27, 0.40, 0.68, 0.24
    x, ends = 0.0, []
    for k, group in enumerate(GROUPS):
        start = x
        for p in group:
            pts = [(x, H), (x + W, H), (x, 0), (x + W, 0)]
            blocks = [[i for i in range(4) if p[i] == b] for b in range(max(p) + 1)]
            for block in blocks:
                if len(block) < 2:
                    continue
                pairs = [(block[0], block[1])] if len(block) == 2 else (
                    [(0, 1), (2, 3), (0, 2), (1, 3)] if len(block) == 4 else
                    [(i, j) for i, j in ((0, 1), (2, 3), (0, 2), (1, 3)) if i in block and j in block])
                for i, j in pairs:
                    if pts[i][1] == pts[j][1]:
                        s = -0.10 if pts[i][1] > 0 else 0.10
                        strand(a, turn(pts[i][0], pts[j][0], pts[i][1], s))
                    else:
                        strand(a, down([pts[i], pts[j]]))
            for q in pts:
                a.point(q, size=2.0)
            x += STEP
        ends.append(x - STEP + W)
        a.label(((start + ends[-1]) / 2, H + 0.10), str(k + 1), pos="above", size="small", color="muted")
        x += GAP
    for k, (e, r) in enumerate(zip(ends, RANKS)):
        y = -0.30 - 0.30 * k
        a.segment((-0.08, y), (e + 0.08, y), color="accent", width=1.2)
        for z in (-0.08, e + 0.08):
            a.segment((z, y), (z, y + 0.08), color="accent", width=1.2)
        a.label((e + 0.14, y), f"n = {k + 1} \\colon \\ {r}", pos="right", size="small", color="accent")
