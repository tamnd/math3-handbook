"""G2, Chapter 3, fig:isp-duals.

Left: the centres of the six faces of the cube are the vertices of an octahedron. Right: the centres of the twelve
faces of the dodecahedron are the vertices of an icosahedron.

The method: the program takes the centre of each face of the cube and of the dodecahedron and checks that the
centres, scaled to the unit sphere, are the vertices of the octahedron and of the icosahedron of ispkit.
"""

import numpy as np

from mhb.figlib import figure
from ispkit import shade, solid, wire

VIEW = (-62, 22)


def centres(name):
    V, F, _ = solid(name)
    return np.array([V[f].mean(axis=0) for f in F])


def same(P, Q):
    P = P / np.linalg.norm(P, axis=1, keepdims=True)
    return all(min(np.linalg.norm(Q - p, axis=1)) < 1e-9 for p in P) and len(P) == len(Q)


for outer, inner in (("cube", "octahedron"), ("dodecahedron", "icosahedron"), ("tetrahedron", "tetrahedron")):
    C = centres(outer)
    Vi, _, _ = solid(inner)
    if outer == "tetrahedron":
        Vi = -Vi                              # the dual tetrahedron is the opposite one
    assert same(C, Vi), outer

ALT = ("Two panels. Left: a cube drawn by its edges with a shaded octahedron inside whose six vertices are the "
       "centres of the faces of the cube. Right: a dodecahedron drawn by its edges with a shaded icosahedron inside "
       "whose twelve vertices are the centres of its faces.")


@figure("g2-isp-duals", size=(4.2, 2.0), panels=2, view=VIEW, alt=ALT)
def duals(a, b):
    for c, outer, inner in ((a, "cube", "octahedron"), (b, "dodecahedron", "icosahedron")):
        V, F, _ = solid(outer)
        C = centres(outer)
        Vi, Fi, _ = solid(inner)
        Vi = Vi * np.linalg.norm(C[0])
        shade(c, Vi, Fi, VIEW, fill="accent", k=0.7, opacity=0.85, width=0.5, hidden=False)
        wire(c, V, F, VIEW)
