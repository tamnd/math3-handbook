"""D3, Chapter 3, fig:fctr-two-factor. The 2-factor of the octahedron that the proof returns, and the rest.

The perfect matching of fig:fctr-euler-split sends 0 -> 2 -> 4 -> 0 and 1 -> 3 -> 5 -> 1, so the 2-factor is the two
triangles 024 and 135. The method: the program checks that the triangles give each vertex degree 2, and that the
remaining edges form the hexagon 0 1 2 3 4 5, a second 2-factor.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, key, ring  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

EDGES = [(i, j) for i in range(6) for j in range(i + 1, 6) if j - i != 3]
F1 = [key(e) for e in [(0, 2), (2, 4), (4, 0), (1, 3), (3, 5), (5, 1)]]
F2 = [key(e) for e in EDGES if key(e) not in F1]
assert sorted(F2) == sorted(key((i, (i + 1) % 6)) for i in range(6))
assert all(sum(v in e for e in F) == 2 for F in (F1, F2) for v in range(6))
POS = dict(enumerate(ring(6, 1.0)))

ALT = ("The octahedron again: six dots on a hexagon. The two triangles 0, 2, 4 and 1, 3, 5 are thick in the first "
       "color. The six sides of the hexagon are dashed in the second color.")


@figure("d3-fctr-two-factor", size=(WIDE * 0.38, 1.9), alt=ALT)
def two_factor(c):
    for u, v in F2:
        edge(c, POS[u], POS[v], color="series2", width=style.CURVE, dash="dashed")
    for u, v in F1:
        edge(c, POS[u], POS[v], color="series1", width=style.CURVE * 1.6)
    for v, p in POS.items():
        c.point(p, str(v), pos="auto", r=2.4)
