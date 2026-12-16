"""D3, Chapter 9, fig:dig-gallai-roy. The wheel W5 oriented by a coloring with four colors.

The rim is v1, ..., v5 with the colors 1, 2, 1, 2, 3, and the hub h has the color 4. Each edge points from the smaller
color to the larger one. The method: the program checks that the coloring is proper, that W5 has no proper coloring
with three colors (so chi = 4), that the orientation has a longest directed path with four vertices, and that the
thick path v3 -> v4 -> v5 -> h is a directed path with the colors 1, 2, 3, 4.
"""

import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot, longest_path, ring  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

RIM = [1, 2, 3, 4, 5]
EDGES = [(RIM[i], RIM[(i + 1) % 5]) for i in range(5)] + [(v, "h") for v in RIM]
COLOR = {1: 1, 2: 2, 3: 1, 4: 2, 5: 3, "h": 4}
V = list(COLOR)
assert all(COLOR[u] != COLOR[v] for u, v in EDGES)
assert not any(all(c[V.index(u)] != c[V.index(v)] for u, v in EDGES) for c in product(range(3), repeat=len(V)))
ARCS = [(u, v) if COLOR[u] < COLOR[v] else (v, u) for u, v in EDGES]
assert longest_path(ARCS, V) == 4
THICK = [(3, 4), (4, 5), (5, "h")]
assert all(a in ARCS for a in THICK) and [COLOR[3], COLOR[4], COLOR[5], COLOR["h"]] == [1, 2, 3, 4]
POS = dict(zip(RIM, ring(5, 1.0, start=90.0))) | {"h": (0.0, 0.0)}

ALT = ("A pentagon of five dots with a dot in the middle joined to all five. Each dot carries a number from 1 to 4, "
       "the middle one 4. Every edge is an arrow from the smaller number to the larger. Three arrows that run from a "
       "dot numbered 1 through 2 and 3 to the middle dot 4 are thick and colored.")


@figure("d3-dig-gallai-roy", size=(2.4, 2.3), alt=ALT)
def gallai_roy(c):
    for u, v in ARCS:
        thick = (u, v) in THICK
        arc(c, POS[u], POS[v], color="series1" if thick else "ink", width=style.CURVE * 1.4 if thick else style.VECTOR,
            gap=0.12)
    for v, p in POS.items():
        dot(c, p, label=str(COLOR[v]), pos=90.0 + 72.0 * (v - 1) if v != "h" else "below")
