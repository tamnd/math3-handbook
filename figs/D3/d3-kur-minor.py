"""D3, Chapter 12, fig:kur-minor. A K_5 minor of the Petersen graph.

The Petersen graph has the outer cycle 0..4, the inner pentagram 5..9 with i ~ i + 2, and the spokes i, i + 5. The
branch sets are the five spokes {i, i + 5}, each in its own series color. The method: the program checks that each
branch set is connected (a spoke is an edge), that the sets are disjoint and cover the graph, and that every two
sets are joined by an edge: the outer edge i, i + 1 joins the sets i and i + 1, and the inner edge i + 5, i + 7
joins the sets i and i + 2. Contracting the five spokes leaves K_5.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, key, petersen  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

POS, EDGES = petersen(1.0, 0.5)
E = {key(e) for e in EDGES}
SETS = [{i, i + 5} for i in range(5)]
WHERE = {v: k for k, s in enumerate(SETS) for v in s}
assert sorted(WHERE) == list(range(10))
assert all(key(tuple(s)) in E for s in SETS)
JOINED = {key((WHERE[u], WHERE[v])) for u, v in EDGES if WHERE[u] != WHERE[v]}
assert JOINED == set(combinations(range(5), 2))

ALT = ("The Petersen graph: an outer pentagon, an inner five-pointed star, and five spokes. Each spoke and its two "
       "dots have their own color, so the graph splits into five colored pieces. The thin black edges of the "
       "pentagon and the star join every two pieces.")


@figure("d3-kur-minor", size=(1.9, 1.9), alt=ALT)
def minor(c):
    for e in EDGES:
        if WHERE[e[0]] != WHERE[e[1]]:
            edge(c, POS[e[0]], POS[e[1]], width=style.VECTOR)
    for k, s in enumerate(SETS):
        u, v = sorted(s)
        edge(c, POS[u], POS[v], color=f"series{k + 1}", width=style.CURVE * 2.2)
        for x in s:
            c.point(POS[x], color=f"series{k + 1}", r=2.8)
