"""D3, Chapter 12, fig:kur-dual. A plane graph and its dual.

G has the vertices l, u, r, w of a diamond, the vertical diagonal u w, and a pendant vertex p joined to r by a bridge:
5 vertices, 6 edges, and by Euler's formula 3 faces, the triangles l u w and r u w and the outer face. The dual
has a vertex in each face: t_1 and t_2 in the triangles and o in the outer face. The method: the program lists for
each edge of G the two faces on its sides, builds the dual from these pairs, and checks the caption: 6 dual edges,
one loop at o (from the bridge), two edges from o to each of t_1 and t_2, and one edge t_1 t_2. Each dual edge is
drawn as a dashed curve through waypoints chosen to cross its edge of G once and no other edge.
"""

import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, key  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

POS = {"l": (-1.0, 0.0), "u": (0.0, 0.8), "r": (1.0, 0.0), "w": (0.0, -0.8), "p": (2.0, 0.0)}
G = [("l", "u"), ("u", "r"), ("r", "w"), ("w", "l"), ("u", "w"), ("r", "p")]
SIDES = {("l", "u"): ("t1", "o"), ("w", "l"): ("t1", "o"), ("u", "r"): ("t2", "o"), ("r", "w"): ("t2", "o"),
         ("u", "w"): ("t1", "t2"), ("r", "p"): ("o", "o")}
assert len(POS) - len(G) + 3 == 2 and set(SIDES) == set(G)
DUAL = Counter(key(f) for f in SIDES.values())
assert sum(DUAL.values()) == 6
assert DUAL[("o", "o")] == 1 and DUAL[("o", "t1")] == 2 and DUAL[("o", "t2")] == 2 and DUAL[("t1", "t2")] == 1

D = {"t1": (-0.36, 0.0), "t2": (0.36, 0.0), "o": (0.0, 1.55)}
# The waypoints of each dual edge, from its first end to its second.
ROUTES = {
    ("l", "u"): [D["o"], (-0.8, 0.9), (-0.55, 0.45), D["t1"]],
    ("w", "l"): [D["o"], (-1.5, 1.1), (-1.75, -0.2), (-1.0, -0.85), (-0.5, -0.45), D["t1"]],
    ("u", "r"): [D["o"], (0.8, 0.9), (0.55, 0.45), D["t2"]],
    ("r", "w"): [D["o"], (2.35, 1.35), (2.75, -0.3), (1.6, -1.05), (0.5, -0.45), D["t2"]],
    ("r", "p"): [D["o"], (1.15, 0.75), (1.35, -0.3), (1.95, -0.45), (2.35, 0.1), (1.9, 0.75), D["o"]],
    ("u", "w"): [D["t1"], D["t2"]],
}

ALT = ("A diamond of four dots with its vertical diagonal, and a fifth dot joined to the right corner. Small rings "
       "mark the dual vertices: one in each of the two triangles and one above the diamond for the outer face. "
       "Dashed curves join the rings: one across the diagonal, two from the top ring to each triangle ring, and a "
       "loop from the top ring around the fifth dot, crossing the pendant edge.")


@figure("d3-kur-dual", size=(2.6, 1.9), alt=ALT)
def dual(c):
    for u, v in G:
        edge(c, POS[u], POS[v], width=style.CURVE)
    for e, pts in ROUTES.items():
        c.path(pts, color="accent", width=style.VECTOR, dash="dashed", smooth=len(pts) > 2)
    for p in POS.values():
        c.point(p, r=2.4)
    for p in D.values():
        c.point(p, color="accent", hollow=True, r=2.6)
    c.label(D["o"], "o", pos="above", color="accent")
