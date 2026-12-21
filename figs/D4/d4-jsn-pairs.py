"""D4, Chapter 9, fig:jsn-pairs. Two triangles that share an edge, a pair counted in Delta, and two triangles that
share only a vertex, a pair of independent events.

The method: the program draws the two pairs, and it counts the ordered pairs of distinct triangles of K_6 by the
size of their common part. It checks that 180 pairs share an edge, which is 3 (n - 3) C(n, 3) for n = 6, that 180
share one vertex, which is 3 C(n - 3, 2) C(n, 3), and that 20 are disjoint, which is C(n - 3, 3) C(n, 3). A pair
that shares an edge holds 5 edges, so both triangles are present with probability p^5.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure, style

n = 6
TRI = list(combinations(range(n), 3))
BY = {0: 0, 1: 0, 2: 0}
for s in TRI:
    for t in TRI:
        if s != t:
            BY[len(set(s) & set(t))] += 1
C3 = math.comb(n, 3)
assert BY[2] == 3 * (n - 3) * C3 == 180 and BY[1] == 3 * math.comb(n - 3, 2) * C3 == 180
assert BY[0] == math.comb(n - 3, 3) * C3 == 20 and sum(BY.values()) == C3 * (C3 - 1)


def edges(t):
    return {frozenset(e) for e in combinations(t, 2)}


EDGE_A = ((1, 2, 3), (2, 3, 4))
VERTEX_A = ((1, 2, 3), (3, 4, 5))
assert len(edges(EDGE_A[0]) | edges(EDGE_A[1])) == 5 and len(edges(VERTEX_A[0]) | edges(VERTEX_A[1])) == 6

ALT = ("Two panels. (a) Four points 1, 2, 3, 4 with two shaded triangles, 123 and 234, that share the edge 23; the pair "
       "holds 5 edges. (b) Five points with two shaded triangles, 123 and 345, that share only the point 3; the pair "
       "holds 6 edges and no common edge.")

POS_A = {1: (0, 0), 2: (1, 1), 3: (1, -1), 4: (2, 0)}
POS_B = {1: (0, 1), 2: (0, -1), 3: (1, 0), 4: (2, 1), 5: (2, -1)}
PLACE = {1: "left", 2: "above", 3: "below", 4: "right", 5: "right"}
PLACE_B = {1: "left", 2: "left", 3: "below", 4: "right", 5: "right"}


def draw(c, pos, pair, place):
    for t, color in zip(pair, ("series1", "series2")):
        c.region([pos[v] for v in t], color=color, edge=color)
    for t in pair:
        for u, v in combinations(t, 2):
            c.segment(pos[u], pos[v], color="ink", width=style.VECTOR)
    for v, q in pos.items():
        c.point(q, str(v), pos=place[v], color="ink", r=2.0, size="footnotesize")


@figure("d4-jsn-pairs", size=(FULL, 1.6), panels=2, alt=ALT)
def pairs(a, b):
    draw(a, POS_A, EDGE_A, PLACE)
    a.caption = r"a common edge, $p^5$"
    draw(b, POS_B, VERTEX_A, PLACE_B)
    b.caption = r"a common vertex, $p^6$"
