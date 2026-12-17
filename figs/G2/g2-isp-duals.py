"""G2, Chapter 3, fig:isp-duals.

The three dual pairs, each solid drawn by its edges with its dual shaded inside, whose vertices are the centres of
the faces: (a) the tetrahedron and its dual tetrahedron, (b) the cube and the octahedron, (c) the dodecahedron and the
icosahedron.

The method: the program takes the centres of the faces of each outer solid and checks that, scaled to the unit
sphere, they are the vertices of the inner solid of solidkit (for the tetrahedron, of the opposite tetrahedron -T);
the inner solid is drawn at the radius of the face centres, so its vertices are the centres exactly.
"""

import numpy as np

from mhb.figlib import figure
from solidkit import rotation, shade, solid, wire

VIEW = (-62, 22)
PAIRS = [("tetrahedron", "tetrahedron", -1), ("cube", "octahedron", 1), ("dodecahedron", "icosahedron", 1)]


def centres(V, F):
    return np.array([V[f].mean(axis=0) for f in F])


DATA = []
for outer, inner, sign in PAIRS:
    V, F, _ = solid(outer)
    C = centres(V, F)
    Vi, Fi, _ = solid(inner, radius=np.linalg.norm(C[0]))
    Vi = sign * Vi
    if outer == "tetrahedron":                             # a turn of the pair, for a better view
        R = rotation((0, 0, 1), np.radians(35))
        V, Vi = V @ R.T, Vi @ R.T
        C = C @ R.T
    assert np.allclose(np.linalg.norm(C, axis=1), np.linalg.norm(C[0]))
    assert len(C) == len(Vi) and all(min(np.linalg.norm(Vi - p, axis=1)) < 1e-9 for p in C)
    DATA.append((V, F, Vi, Fi))

ALT = ("Three panels. Left: a tetrahedron drawn by its edges with a small upside-down tetrahedron shaded inside, "
       "whose vertices are the centres of its faces. Middle: a cube with a shaded octahedron inside. Right: a "
       "dodecahedron with a shaded icosahedron inside.")


@figure("g2-isp-duals", size=(5.35, 1.9), panels=3, view=VIEW, share=True, alt=ALT)
def duals(*cs):
    for c, (V, F, Vi, Fi) in zip(cs, DATA):
        shade(c, Vi, Fi, VIEW, fill="accent", k=0.65, opacity=0.9, width=0.5, hidden=False)
        wire(c, V, F, VIEW, color="ink", width=0.5)
