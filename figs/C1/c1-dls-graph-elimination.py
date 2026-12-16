"""C1, Chapter 7, fig:dls-graph-elimination. Elimination of a vertex of the graph of a sparse symmetric matrix.

The matrix of order 6 has 4 on the diagonal and -1 at the positions of the edges 1-2, 1-4, 1-6, 2-3, 3-4, 4-5 and
5-6. The program does the first step of elimination numerically and checks that the pattern of the remaining
5 x 5 block is the graph with vertex 1 removed and its neighbours 2, 4 and 6 joined to each other: three new edges,
which are the fill-in of the step."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

N = 6
EDGES = [(1, 2), (1, 4), (1, 6), (2, 3), (3, 4), (4, 5), (5, 6)]
A = 4 * np.eye(N)
for i, j in EDGES:
    A[i - 1, j - 1] = A[j - 1, i - 1] = -1
S = A[1:, 1:] - np.outer(A[1:, 0], A[0, 1:]) / A[0, 0]
AFTER = {(i + 2, j + 2) for i in range(N - 1) for j in range(i + 1, N - 1) if S[i, j] != 0}
NEW = AFTER - set(EDGES)
assert NEW == {(2, 4), (2, 6), (4, 6)}, NEW
assert AFTER - NEW == {e for e in EDGES if 1 not in e}

POS = {k: (math.cos(math.pi / 2 + 2 * math.pi * (k - 1) / N), math.sin(math.pi / 2 + 2 * math.pi * (k - 1) / N))
       for k in range(1, N + 1)}

ALT = ("Two drawings of a graph with six vertices on a hexagon, numbered 1 at the top and counter-clockwise. In (a) "
       "the edges are 1-2, 1-4, 1-6, 2-3, 3-4, 4-5 and 5-6, and vertex 1 is in the accent colour. In (b) vertex 1 "
       "is a hollow grey circle with no edges, and three accent edges join its neighbours 2, 4 and 6 to each other.")


def draw(c, edges, new, gone):
    for i, j in edges:
        c.segment(POS[i], POS[j], color="ink", width=0.8)
    for i, j in new:
        c.segment(POS[i], POS[j], color="accent", width=1.0)
    for k, p in POS.items():
        if k in gone:
            c.point(p, r=2.4, color="muted", hollow=True)
            continue
        c.point(p, r=2.4, color="accent" if (k == 1) else "ink")
        c.label(p, str(k), pos="above" if p[1] > 0.6 else ("below" if p[1] < -0.6 else
                ("left" if p[0] < 0 else "right")), size="footnotesize", gap=4)


@figure("c1-dls-graph-elimination", size=(WIDE * 0.75, 1.7), panels=2, alt=ALT)
def graph(a, b):
    draw(a, EDGES, [], set())
    a.caption = "the graph of $A$"
    draw(b, [e for e in EDGES if 1 not in e], sorted(NEW), {1})
    b.caption = "after eliminating 1"
