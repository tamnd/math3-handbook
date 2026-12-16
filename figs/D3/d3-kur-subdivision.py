"""D3, Chapter 12, fig:kur-subdivision. A subdivision of K_{3,3} in the Petersen graph.

The Petersen graph has the outer cycle 0..4, the inner pentagram 5..9 with i ~ i + 2, and the spokes i, i + 5. Delete
the outer vertex 0. The parts of K_{3,3} are {2, 8, 9} (dots) and {3, 6, 7} (squares). Six pairs are edges, and the
other three pairs are joined through the vertices 1 (2 to 6), 4 (3 to 9) and 5 (7 to 8). The method: the program
builds the nine paths, checks that each is a path of the Petersen graph, that the paths are internally disjoint and
miss the branch vertices, and that together they use every edge except the three at the vertex 0.
"""

import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, key, petersen  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

POS, EDGES = petersen(1.0, 0.5)
E = {key(e) for e in EDGES}
DOTS, SQUARES = [2, 8, 9], [3, 6, 7]
VIA = {(2, 6): 1, (9, 3): 4, (8, 7): 5}
PATHS = []
for a, b in product(DOTS, SQUARES):
    m = VIA.get((a, b))
    PATHS.append([a, b] if m is None else [a, m, b])
assert sum(len(p) == 2 for p in PATHS) == 6
USED = [key((p[i], p[i + 1])) for p in PATHS for i in range(len(p) - 1)]
assert all(e in E for e in USED) and len(USED) == len(set(USED)) == 12
inner = [v for p in PATHS for v in p[1:-1]]
assert sorted(inner) == [1, 4, 5]
assert E - set(USED) == {key((0, 1)), key((0, 4)), key((0, 5))}


def square(c, p, s=0.055):
    c.polygon([(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)],
              fill="ink", color="ink", width=style.CTRL)


ALT = ("The Petersen graph: an outer pentagon, an inner five-pointed star, and five spokes. The top outer dot is "
       "hollow and its three edges are dotted. Bold edges form a subdivision of K 3,3: three branch vertices drawn "
       "as dots, three drawn as squares, and the paths between them, three of which pass through one more vertex.")


@figure("d3-kur-subdivision", size=(1.9, 1.9), alt=ALT)
def subdivision(c):
    used = set(USED)
    for e in EDGES:
        p, q = POS[e[0]], POS[e[1]]
        if key(e) in used:
            edge(c, p, q, color="accent", width=style.CURVE * 1.6)
        else:
            edge(c, p, q, color="muted", width=style.VECTOR, dash="dotted")
    for v, p in enumerate(POS):
        if v == 0:
            c.point(p, hollow=True, r=2.6)
        elif v in SQUARES:
            square(c, p)
        else:
            c.point(p, r=3.0 if v in DOTS else 2.0)
