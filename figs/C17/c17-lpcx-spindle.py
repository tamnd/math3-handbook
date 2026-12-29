"""C17, Chapter 7, fig:lpcx-spindle. A 3-spindle with 9 vertices and 7 facets.

P is the set of x in R^3 with |x_1| <= x_3, |x_2| <= x_3, 2 x_1 + x_3 <= 2 and -x_1 +- 2 x_2 + x_3 <= 2, the
polytope spindle3 of the Go package. The program lists its vertices, edges and facets with the helper of _lpcx and
checks: 9 vertices, 7 facets, the apex u = 0 lies on the four facets through the origin and v = (0, 0, 2) on the
other three, each facet contains exactly one apex, and the distance from u to v in the graph is 3.
"""

import numpy as np

from _lpcx import bfs, find, polytope
from mhb.figlib import figure

A = np.array([[1, 0, -1], [-1, 0, -1], [0, 1, -1], [0, -1, -1], [2, 0, 1], [-1, 2, 1], [-1, -2, 1]], float)
B = np.array([0, 0, 0, 0, 2, 2, 2], float)
VERTS, TIGHT, EDGES, FACETS = polytope(A, B)
U, V = find(VERTS, (0, 0, 0)), find(VERTS, (0, 0, 2))
assert len(VERTS) == 9 and len(FACETS) == 7
assert TIGHT[U] == {0, 1, 2, 3} and TIGHT[V] == {4, 5, 6}
for r, idx in FACETS.items():
    assert (U in idx) != (V in idx)
DIST, PREV = bfs(len(VERTS), EDGES, U)
assert DIST[V] == 3
WALK = [V]
while WALK[-1] != U:
    WALK.append(PREV[WALK[-1]])

ALT = ("A polytope in space with a bottom apex u and a top apex v. Four shaded facets meet at u and three facets "
       "with a lighter tint meet at v. A thick accent walk of three edges runs from u up to v.")


@figure("c17-lpcx-spindle", size=(2.9, 2.6), view=(-62, 16), target=(0.0, 0.0, 1.0), alt=ALT)
def spindle(a):
    for r, idx in FACETS.items():
        pts = [VERTS[i] for i in idx]
        if U in idx:
            a.polygon3(pts, fill="accent", k=0.8, opacity=0.7, edge=None)
        else:
            a.polygon3(pts, fill="muted", k=0.85, opacity=0.7, edge=None)
    for i, j in EDGES:
        a.segment3(VERTS[i], VERTS[j], color="ink", width=0.5)
    for p, q in zip(WALK, WALK[1:]):
        a.segment3(VERTS[p], VERTS[q], color="accent", width=1.6)
    a.point(VERTS[U])
    a.point(VERTS[V])
    a.label(VERTS[U], "u", pos="below", gap=4)
    a.label(VERTS[V], "v", pos="above", gap=4)
