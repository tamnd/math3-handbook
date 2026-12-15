"""D11, Chapter 6, fig:dbc-no-c4. The Petersen graph has no 4-cycle, so each pair of vertices ends at most one cherry.

The Petersen graph has 10 vertices of degree 3 and 15 edges, and no cycle of length 3 or 4. Its 10 * C(3, 2) = 30
cherries have 30 different pairs of ends, among the C(10, 2) = 45 pairs of vertices. The figure marks two vertices
that are not adjacent and the one cherry that joins them. The method: the program builds the graph as the outer
5-cycle, the inner pentagram and the spokes, checks the degrees, checks that no pair of vertices has two common
neighbours, counts 30 cherries with distinct ends, and checks that 15 is below the bound n(1 + sqrt(4n - 3)) / 4.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint

N = 10
EDGES = ([(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
         + [(i, i + 5) for i in range(5)])
NB = {v: {u for e in EDGES for u in e if v in e and u != v} for v in range(N)}
assert all(len(NB[v]) == 3 for v in range(N)) and len(EDGES) == 15
COMMON = {(u, w): NB[u] & NB[w] for u, w in itertools.combinations(range(N), 2)}
assert all(len(c) <= 1 for c in COMMON.values())
assert all(w not in NB[u] for (u, w), c in COMMON.items() if c)          # no triangle either
CHERRIES = sum(math.comb(len(NB[v]), 2) for v in range(N))
assert CHERRIES == 30 == sum(len(c) for c in COMMON.values()) <= math.comb(N, 2) == 45
BOUND = N * (1 + math.sqrt(4 * N - 3)) / 4
assert 17.7 < BOUND < 17.8 and len(EDGES) <= BOUND
PAIR = (0, 7)
(MID,) = COMMON[PAIR]
assert MID == 5

R_OUT, R_IN = 1.0, 0.5
POS = {}
for i in range(5):
    a = math.pi / 2 + 2 * math.pi * i / 5
    POS[i] = (R_OUT * math.cos(a), R_OUT * math.sin(a))
    POS[i + 5] = (R_IN * math.cos(a), R_IN * math.sin(a))

ALT = ("The Petersen graph: an outer pentagon, an inner five-pointed star and five spokes joining them, ten dots "
       "in all. Two dots that are not joined are circled, and the single path of length 2 between them is drawn "
       "thick. The text beside the graph counts 30 such paths and 45 pairs of dots.")


@figure("d11-dbc-no-c4", size=(FULL, 2.4), alt=ALT)
def petersen(c):
    for u, w in EDGES:
        c.segment(POS[u], POS[w], color=tint("ink", 0.45), width=0.7)
    c.path([POS[PAIR[0]], POS[MID], POS[PAIR[1]]], color="accent", width=2.0)
    for v in range(N):
        c.point(POS[v], r=2.2)
    for v in PAIR:
        c.circle(POS[v], 0.1, color="accent", width=1.0)
    c.label((1.6, 0.6), r"10 \cdot \tbinom{3}{2} = 30 \text{ cherries}", pos="right", size="footnotesize")
    c.label((1.6, 0.15), r"\tbinom{10}{2} = 45 \text{ pairs of vertices}", pos="right", size="footnotesize")
    c.label((1.6, -0.3), r"\text{each pair ends at most one cherry}", pos="right", size="footnotesize")
