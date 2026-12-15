"""D3, Chapter 8, fig:tur-polarity. The polarity graph of the projective plane over F_3: 13 vertices, 24 edges.

The vertices are the 13 points (1, y, z), (0, 1, z), (0, 0, 1) of the plane, on a circle, each labelled by its three
coordinates; two are adjacent when x . y = 0 in F_3. The four points with x . x = 0 have degree 3 and are hollow; the
others have degree 4. The method: the program checks the counts 13 and p(p + 1)^2/2 = 24, the degrees, and that no
two vertices have two common neighbours, so the graph has no 4-cycle.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from turkit import dot, edge, has_c4, nbrs, points, polarity_edges  # noqa: E402

from mhb.figlib import figure  # noqa: E402

P = 3
PTS = points(P)
EDGES = polarity_edges(P)
NB = nbrs(EDGES)
N = len(PTS)
ABS = [i for i, x in enumerate(PTS) if sum(a * a for a in x) % P == 0]
assert N == 13 and len(EDGES) == P * (P + 1) ** 2 // 2 == 24
assert len(ABS) == P + 1 and all(len(NB[i]) == (P if i in ABS else P + 1) for i in range(N))
assert not has_c4(range(N), EDGES)
POS = {i: (math.cos(math.radians(90 - 360 * i / N)), math.sin(math.radians(90 - 360 * i / N))) for i in range(N)}

ALT = ("Thirteen dots on a circle, each labelled by three digits from 0 to 2, such as 100 or 012. Each dot is "
       "joined to three or four others by straight edges. Four dots, of degree 3, are hollow.")


@figure("d3-tur-polarity", size=(2.6, 2.5), alt=ALT)
def polarity(c):
    for u, v in EDGES:
        edge(c, POS[u], POS[v])
    for i, p in POS.items():
        ang = 90 - 360 * i / N
        dot(c, p, None if i in ABS else 1, "".join(map(str, PTS[i])), pos=ang, hollow=i in ABS, size="footnotesize")
