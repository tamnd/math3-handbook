"""D3, Chapter 11, fig:srg-double-count. The double count of the parameter relation for the Petersen graph.

The vertex v is on top, its k = 3 neighbours (the set N) in the middle row and the other six vertices (the set M) in
the bottom row. The edges between N and M are colored; the edges inside M are left out. The method: the program
builds the Petersen graph from the 2-subsets of {1, ..., 5}, takes v = {1, 2}, checks that N has no inner edges,
that each vertex of N has k - a - 1 = 2 edges to M and each vertex of M has c = 1 edge to N, so 3 * 2 = 6 * 1.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

VS = list(combinations(range(1, 6), 2))
EDGES = [(p, q) for p, q in combinations(VS, 2) if not set(p) & set(q)]
ADJ = adjacency(VS, EDGES)
V = (1, 2)
N = sorted(ADJ[V])
M = [x for x in VS if x != V and x not in N]
assert len(N) == 3 and len(M) == 6
assert not any(q in ADJ[p] for p, q in combinations(N, 2))
assert all(sum(x in M for x in ADJ[w]) == 2 for w in N)
assert all(sum(w in N for w in ADJ[x]) == 1 for x in M)
DOWN = [(w, x) for w in N for x in ADJ[w] if x in M]
assert len(DOWN) == 3 * 2 == 6 * 1
BELOW = [x for w in N for x in sorted(ADJ[w]) if x in M]   # the children of each w, in the order of N

ALT = ("Three rows of dots. The top dot v is joined to the three dots of the middle row, which a rounded box labels N. "
       "Each middle dot has two colored edges down to the six dots of the bottom row, which a box labels M; each "
       "bottom dot has exactly one colored edge up.")


@figure("d3-srg-double-count", size=(2.8, 2.0), alt=ALT)
def double_count(c):
    pos = {V: (0.0, 1.6)}
    for i, w in enumerate(N):
        pos[w] = (1.1 * (i - 1), 0.8)
    for i, x in enumerate(BELOW):
        pos[x] = (0.55 * (i - 2.5), 0.0)
    for w in N:
        edge(c, pos[V], pos[w], width=style.VECTOR)
    for w, x in DOWN:
        edge(c, pos[w], pos[x], color="series1", width=style.CURVE)
    c.rounded_rect(-1.45, 0.62, 1.45, 0.98, 0.15, color="muted", width=style.CTRL)
    c.rounded_rect(-1.7, -0.18, 1.7, 0.18, 0.15, color="muted", width=style.CTRL)
    c.label((1.6, 0.8), "N", pos="right")
    c.label((1.85, 0.0), "M", pos="right")
    c.point(pos[V], "v", pos="above", r=2.4)
    for x in N + M:
        c.point(pos[x], r=2.4)
