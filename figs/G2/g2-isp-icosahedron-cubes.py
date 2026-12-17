"""G2, Chapter 3, fig:isp-icosahedron-cubes.

The five cubes in the dodecahedron of Section 3.3. Each panel draws the dodecahedron and one of the cubes; the first
is the cube (+-1, +-1, +-1), and the others are its images under the turns by 2 pi k/5 about the axis through the
centres of two opposite faces.

The method: the program checks that each image cube has its 8 vertices among the 20 vertices of the dodecahedron,
that the five cubes are distinct, that each vertex of the dodecahedron lies on exactly two of them, and that each
edge of each cube joins two vertices of one pentagonal face that are not adjacent in it, so it is a diagonal of the
face.
"""

import math

import numpy as np

from mhb.figlib import figure
from solidkit import edges, faces, rotation, shade, vertices, wire

VIEW = (-70, 18)
V = vertices("dodecahedron")
F = faces(V)
N = V[F[0]].mean(axis=0)                                   # the centre of one face: an axis of order 5
CUBE = vertices("cube")


def index(x):
    return int(np.argmin(np.linalg.norm(V - x, axis=1)))


CUBES = []
for k in range(5):
    R = rotation(N, 2 * math.pi * k / 5)
    W = CUBE @ R.T
    assert all(np.linalg.norm(V - w, axis=1).min() < 1e-9 for w in W)
    CUBES.append(sorted(index(w) for w in W))
assert len({tuple(s) for s in CUBES}) == 5
assert all(sum(v in s for s in CUBES) == 2 for v in range(20))
for s in CUBES:
    P = V[s]
    for i, j in edges(faces(P)):
        a, b = s[i], s[j]
        assert abs(np.linalg.norm(V[a] - V[b]) - 2) < 1e-9
        assert any(a in f and b in f and (f.index(a) - f.index(b)) % 5 in (2, 3) for f in F)

ALT = ("Five panels, each a dodecahedron drawn by its edges in grey with a shaded cube inside in a different colour. "
       "The eight corners of each cube are corners of the dodecahedron, and each edge of the cube runs across a "
       "pentagonal face from one corner to a corner not next to it.")
COL = ["series1", "series2", "series3", "series4", "series5"]


@figure("g2-isp-icosahedron-cubes", size=(5.35, 1.3), panels=5, view=VIEW, share=True, alt=ALT)
def cubes(*cs):
    for c, s, col in zip(cs, CUBES, COL):
        P = V[s]
        shade(c, P, faces(P), VIEW, fill=col, k=0.7, opacity=0.6, edge=col, width=0.8, hidden=False)
        wire(c, V, F, VIEW, color="muted", width=0.4, hidden=False)
