"""C17, Chapter 7, fig:lpcx-cube. The cube [0, 1]^3 and a shortest walk from 0 to the all-ones vertex.

The program lists the vertices, edges and facets of 0 <= x_i <= 1 with the helper of _lpcx, checks that there are 8
vertices, 12 edges and 6 facets, and checks by breadth-first search that the distance from 0 to (1, 1, 1) is 3. The
thick walk 0, e_1, e_1 + e_2, (1, 1, 1) uses three edges of the cube.
"""

import numpy as np

from _lpcx import bfs, find, polytope
from mhb.figlib import figure

A = np.vstack([np.eye(3), -np.eye(3)])
B = np.array([1, 1, 1, 0, 0, 0])
VERTS, TIGHT, EDGES, FACETS = polytope(A, B)
assert len(VERTS) == 8 and len(EDGES) == 12 and len(FACETS) == 6
WALK = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]
IDX = [find(VERTS, p) for p in WALK]
for i, j in zip(IDX, IDX[1:]):
    assert (min(i, j), max(i, j)) in EDGES
DIST, _ = bfs(len(VERTS), EDGES, IDX[0])
assert DIST[IDX[-1]] == 3 and max(DIST) == 3

ALT = ("A cube in space drawn with thin grey edges. A thick accent walk of three edges runs from the corner 0 "
       "along e_1, then to e_1 + e_2, then up to the opposite corner, the all-ones vertex.")


@figure("c17-lpcx-cube", size=(2.9, 2.4), view=(-60, 22), target=(0.5, 0.5, 0.5), alt=ALT)
def cube(a):
    for i, j in EDGES:
        a.segment3(VERTS[i], VERTS[j], color="muted", width=0.5)
    for p, q in zip(WALK, WALK[1:]):
        a.segment3(p, q, color="accent", width=1.6)
    for p in WALK:
        a.point(p, color="accent" if p != WALK[0] else "ink")
    a.label(WALK[0], "0", pos="left", gap=4)
    a.label(WALK[1], "e_1", pos="below", gap=4)
    a.label(WALK[2], "e_1 + e_2", pos="right", gap=4)
    a.label(WALK[3], r"\mathbf{1}", pos="above", gap=4)
