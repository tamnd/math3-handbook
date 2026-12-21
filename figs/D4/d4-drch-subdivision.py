"""D4, Chapter 6, fig:drch-subdivision. The complete graph K_5 and its 1-subdivision.

The 1-subdivision of K_k puts one new vertex in the middle of each edge of K_k. The method: the program places the
five branch vertices on a regular pentagon, puts one subdivision vertex at the midpoint of each of the C(5, 2) = 10
edges, and checks that the result has 5 + 10 = 15 vertices and 2 * 10 = 20 edges, that every branch vertex has
degree 4 and every subdivision vertex has degree 2, and that no two midpoints coincide.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure, style

K = 5
BR = [(math.cos(math.pi / 2 + 2 * math.pi * i / K), math.sin(math.pi / 2 + 2 * math.pi * i / K)) for i in range(K)]
PAIRS = list(combinations(range(K), 2))
MID = [((BR[i][0] + BR[j][0]) / 2, (BR[i][1] + BR[j][1]) / 2) for i, j in PAIRS]
EDGES = [(("b", i), ("s", e)) for e, (i, j) in enumerate(PAIRS)]
EDGES += [(("b", j), ("s", e)) for e, (i, j) in enumerate(PAIRS)]
assert len(PAIRS) == 10 and K + len(MID) == 15 and len(EDGES) == 20
assert all(sum(1 for x, _ in EDGES if x == ("b", i)) == K - 1 for i in range(K))
assert all(sum(1 for _, y in EDGES if y == ("s", e)) == 2 for e in range(len(PAIRS)))
assert min(math.dist(p, q) for p, q in combinations(MID, 2)) > 0.1

ALT = ("Two drawings. (a) The complete graph on five dots placed at the corners of a regular pentagon, with all ten "
       "edges. (b) The same drawing with a small gray dot in the middle of each of the ten edges, so that each edge "
       "becomes a path with two edges: 15 dots and 20 edges in all.")


@figure("d4-drch-subdivision", size=(FULL, 2.4), panels=2, alt=ALT)
def subdivision(a, b):
    for i, j in PAIRS:
        a.segment(BR[i], BR[j], color="ink", width=style.CURVE)
    for p in BR:
        a.point(p, color="accent", r=2.4)
    a.caption = r"$K_5$"
    for e, (i, j) in enumerate(PAIRS):
        b.segment(BR[i], MID[e], color="ink", width=style.CURVE)
        b.segment(MID[e], BR[j], color="ink", width=style.CURVE)
    for p in BR:
        b.point(p, color="accent", r=2.4)
    for p in MID:
        b.point(p, color="muted", r=1.8)
    b.caption = r"its $1$-subdivision"
