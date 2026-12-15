"""D3, Chapter 2, fig:gmat-edge-cover. A maximum matching grows into a smallest edge cover.

The graph is the 5-cycle 0 1 2 3 4 with the extra vertices 5 at 0 and 6 at 2. The method: the program checks by
brute force that M = {05, 26, 34} is a maximum matching, that M with the edge 12 added covers every vertex, and that
no three edges cover all seven vertices, so that the smallest edge cover has 7 - 3 = 4 edges.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, is_matching, nu  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (2, 6)]
ADJ = adjacency(list(range(7)), EDGES)
M = [(0, 5), (2, 6), (3, 4)]
COVER = M + [(1, 2)]
assert is_matching(ADJ, M) and nu(ADJ) == len(M)
assert {x for e in COVER for x in e} == set(range(7))
assert not any({x for e in t for x in e} == set(range(7)) for t in combinations(EDGES, 3))

POS = {0: (0.0, 0.9), 1: (0.86, 0.28), 2: (0.53, -0.73), 3: (-0.53, -0.73), 4: (-0.86, 0.28), 5: (0.0, 1.7),
       6: (1.3, -1.2)}

ALT = ("A pentagon 0, 1, 2, 3, 4 with a dot 5 above 0 and a dot 6 below right of 2. Thick lines 05, 26 and 34 "
       "form a maximum matching. The line 12 is thick in a second color: it covers the dot 1, which the matching "
       "misses.")


@figure("d3-gmat-edge-cover", size=(WIDE * 0.45, 1.9), alt=ALT)
def edge_cover(c):
    for u, v in EDGES:
        if (u, v) not in COVER:
            edge(c, POS[u], POS[v], color="muted")
    for u, v in M:
        edge(c, POS[u], POS[v], width=style.CURVE * 1.8)
    edge(c, POS[1], POS[2], color="series2", width=style.CURVE * 1.8)
    for v, p in POS.items():
        c.point(p, str(v), pos="auto", r=2.4)
