"""A1, Chapter 5, fig:subspace-lattice. A chain of subspaces of R^3, of dimensions 0, 1, 2 and 3.

(a) {0}. (b) The line L of d = (0.8, 0.6, 0.35). (c) The plane P of d and e = (-0.45, 0.6, 0.3), which holds L.
(d) All of R^3, drawn as the cube [-1.3, 1.3]^3 round 0, with P and L inside it. The method: the program checks
that d and e are independent, so that P has dimension 2, that d, e and e3 are independent, so that the three span
R^3, and that the line and the plane stay inside the cube.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

D = np.array([0.8, 0.6, 0.35])
E = np.array([-0.45, 0.6, 0.3])
assert np.linalg.matrix_rank(np.array([D, E])) == 2
assert np.linalg.matrix_rank(np.array([D, E, [0, 0, 1]])) == 3
O = np.zeros(3)
VIEW = (-55, 22)
H = 1.3
PLANE = [s * D + t * E for s, t in [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)]]
assert all(np.max(np.abs(p)) < H for p in PLANE) and np.max(np.abs(1.4 * D)) < H
CUBE = [H * np.array(p, float) for p in itertools.product((-1, 1), repeat=3)]
EDGES = [(p, q) for p, q in itertools.combinations(CUBE, 2) if np.sum(np.abs(p - q)) == 2 * H]
assert len(EDGES) == 12
# The three faces at the back for the view (-55, 22): x = -H, y = +H and z = -H.
BACK = [H * np.array(f, float) for f in ([(-1, 1, -1), (1, 1, -1), (1, 1, 1), (-1, 1, 1)],
                                         [(-1, -1, -1), (-1, 1, -1), (-1, 1, 1), (-1, -1, 1)],
                                         [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1)])]

ALT = ("Four panels in space. A single dot at the origin; a line through the origin; a tilted plane through the "
       "origin that holds the line; and a shaded cube round the origin, standing for all of space, with the plane "
       "and the line inside.")


@figure("a1-subspace-lattice", size=(FULL, 1.7), panels=4, view=VIEW, alt=ALT)
def lattice(a, b, c, d):
    for k, cv in enumerate((a, b, c, d)):
        for p, q in EDGES:
            cv.segment3(p, q, color="light", width=0.4)
        if k == 3:
            for face in BACK:
                cv.polygon3(face, k=0.9, edge=None)
        if k >= 2:
            cv.polygon3(PLANE, k=0.8 if k == 2 else 0.7, edge="accent")
        if k >= 1:
            cv.segment3(-(1.4 if k == 1 else 1.0) * D, (1.4 if k == 1 else 1.0) * D, color="accent" if k == 1 else "ink", width=1.2)
        cv.point(O, r=2.0 if k == 0 else 1.4, color="accent" if k == 0 else "ink")
    a.caption = r"$\{\mathbf{0}\}$, dim 0"
    b.caption = "a line, dim 1"
    c.caption = "a plane, dim 2"
    d.caption = r"$\mathbb{R}^3$, dim 3"
