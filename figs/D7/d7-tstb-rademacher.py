"""D7, Chapter 1, fig:tstb-rademacher. K_{5,5} with one more edge xy in the lower part: 26 edges and 5 triangles.

The program counts the edges and the triangles and checks that every triangle contains the edge xy.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from tstbkit import R, nbrs, row  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

V = list(range(10))   # 0 to 4 above, 5 to 9 below
X, Y = 6, 7
EDGES = [(i, j) for i in range(5) for j in range(5, 10)] + [(X, Y)]
NB = nbrs(V, EDGES)
TRI = [t for t in combinations(V, 3) if all(b in NB[a] for a, b in combinations(t, 2))]
assert len(EDGES) == 10 ** 2 // 4 + 1 == 26 and len(TRI) == 10 // 2 and all({X, Y} <= set(t) for t in TRI)
DARK = [(i, j) for i, j in EDGES if i < 5 and j in (X, Y)]
assert len(DARK) == 10

ALT = ("Five dots in an upper row and five in a lower row, with all lines between the rows. A thick colored line joins "
       "two neighboring dots x and y of the lower row. The ten lines from x and y to the upper row are dark, and the "
       "other lines are light.")


@figure("d7-tstb-rademacher", size=(3.3, 2.1), alt=ALT)
def rademacher(c):
    pos = dict(zip(V, row((0, 0.8), 5, 0.62) + row((0, -0.8), 5, 0.62)))
    for e in EDGES:
        if e not in DARK and e != (X, Y):
            c.segment(pos[e[0]], pos[e[1]], color="light", width=style.VECTOR)
    for i, j in DARK:
        c.segment(pos[i], pos[j], color="ink", width=style.VECTOR)
    c.segment(pos[X], pos[Y], color="accent", width=2.0)
    for v in V:
        c.point(pos[v], {X: "x", Y: "y"}.get(v), pos="below", r=R)
