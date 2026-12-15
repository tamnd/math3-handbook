"""D1, Chapter 13, fig:plane-graph-faces. A plane graph and its four faces.

The drawing has 7 vertices and 9 edges: a square with a diagonal, a roof, a pendant edge 1-5 outside and a pendant
edge 3-6 inside a triangle. The method: the program traces the faces from the rotation system of the drawing (the
edges at each vertex in the order of their angles), checks that there are 4 faces, that the lengths of their
boundary walks add up to 2e = 18 (each pendant edge is walked twice in its face), and that v - e + f = 2.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d1color import faces, outer_face, signed_area  # noqa: E402

from mhb.figlib import figure, tint  # noqa: E402

POS = {0: (0, 0), 1: (2, 0), 2: (2, 2), 3: (0, 2), 4: (1, 3.1), 5: (3.0, 0.8), 6: (0.55, 1.5)}
EDGES = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (2, 4), (4, 3), (1, 5), (3, 6)]
FACES = faces(POS, EDGES)
OUT = outer_face(POS, FACES)
INNER = [f for f in FACES if f is not OUT]
assert len(FACES) == 4 and len(POS) - len(EDGES) + len(FACES) == 2
assert sum(len(f) for f in FACES) == 2 * len(EDGES)
LENS = sorted(len(f) for f in FACES)
assert LENS == [3, 3, 5, 7], LENS
assert all(signed_area([POS[v] for v in f]) > 0 for f in INNER)

# a point inside each inner face for its name, and the name of each face by its walk
SPOT = {(0, 1, 2): (1.45, 0.55), (0, 2, 3): (0.42, 1.05), (2, 3, 4): (1.0, 2.45)}
NAME = {(0, 1, 2): "f_1", (0, 2, 3): "f_2", (2, 3, 4): "f_3"}


def key(f):
    return tuple(sorted(set(f)))[:3] if len(set(f)) == 3 else tuple(sorted(set(f) - {6}))


ALT = ("A house shape: a square with corners 0, 1, 2, 3, the diagonal from 0 to 2, and a roof vertex 4 above the top "
       "side. An extra edge goes from 1 out to a vertex 5, and an extra edge goes from 3 into the left triangle to a "
       "vertex 6. The three bounded faces are shaded and named f1 (the lower right triangle), f2 (the upper left "
       "triangle, which holds the edge to 6) and f3 (the roof). The unbounded face outside is f4.")


@figure("d1-plane-graph-faces", size=(2.6, 2.3), alt=ALT)
def plane_faces(c):
    for f, k in zip(sorted(INNER, key=key), (0.86, 0.74, 0.86)):
        c.region([POS[v] for v in f], color="accent", k=k)
    for u, v in EDGES:
        c.segment(POS[u], POS[v], width=0.9)
    for v, p in POS.items():
        c.point(p, r=1.8)
    for f in INNER:
        kk = key(f)
        c.label(SPOT[kk], NAME[kk], pos="center", size="small")
    c.label((2.9, 2.6), "f_4", pos="center", size="small")
    for v, pos in ((0, "below left"), (1, "below"), (2, "right"), (3, "left"), (4, "above"), (5, "right"),
                   (6, "below")):
        c.label(POS[v], str(v), pos=pos, size="scriptsize", color="muted")
