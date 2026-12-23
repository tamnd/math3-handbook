"""D7, Chapter 2, fig:esst-opening. The octahedron, and the largest graph on six vertices without it.

The method: both graphs are drawn on the corners of a regular hexagon by their missing pairs. The program builds the
edges from the missing pairs, checks the numbers 12 and 13, and tests by all permutations that the first graph is in
K_6 minus three disjoint pairs and is not in the second graph.
"""

import math
from itertools import combinations, permutations

from mhb.figlib import FULL, figure

PAIRS = list(combinations(range(6), 2))
MISS_A = [(0, 3), (1, 4), (2, 5)]
MISS_B = [(0, 2), (0, 4)]
EDGES_A = [e for e in PAIRS if e not in MISS_A]
EDGES_B = [e for e in PAIRS if e not in MISS_B]
assert len(EDGES_A) == 12 and len(EDGES_B) == 13


def contains(host, guest):
    h = {frozenset(e) for e in host}
    return any(all(frozenset((p[a], p[b])) in h for a, b in guest) for p in permutations(range(6)))


assert contains(EDGES_A, EDGES_A) and not contains(EDGES_B, EDGES_A)

P = [(math.cos(math.pi / 2 - i * math.pi / 3), math.sin(math.pi / 2 - i * math.pi / 3)) for i in range(6)]
ALT = ("Two graphs on the corners of a hexagon. Left, the octahedron: all pairs of corners are joined except the three "
       "pairs of opposite corners, which are dashed. Right, all pairs are joined except two dashed pairs that share "
       "the top corner.")


@figure("d7-esst-opening", size=(FULL, 2.2), panels=2, aspect="equal", alt=ALT)
def opening(a, b):
    for c, edges, miss, cap in ((a, EDGES_A, MISS_A, "12 edges, the octahedron"),
                                (b, EDGES_B, MISS_B, "13 edges, no octahedron")):
        for i, j in miss:
            c.segment(P[i], P[j], color="accent", dash="dashed", width=1.0)
        for i, j in edges:
            c.segment(P[i], P[j], color="ink", width=0.8)
        for p in P:
            c.point(p, r=2.4)
        c.caption = cap
