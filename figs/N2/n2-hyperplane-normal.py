"""N2, Chapter 1, fig:rn-hyperplane-normal.

The plane x + 2y + 2z = 6 in R^3, a hyperplane with the normal vector a = (1, 2, 2), drawn at its point p = (2, 1, 1).
For a point x of the plane, x - p lies in the plane and is orthogonal to a.

The method: the plane is drawn as a square patch around p, spanned by the orthonormal vectors e1 = (2, -1, 0)/sqrt 5
and e2 = a x e1 / |a x e1| of the plane. The program checks that p, the corners of the patch and x = (0, 1, 2)
satisfy the equation, and that a . (x - p) = 0.
"""

import numpy as np

from mhb.figlib import figure

A = np.array([1.0, 2.0, 2.0])
B = 6.0
P = np.array([2.0, 1.0, 1.0])
X = np.array([0.0, 1.0, 2.0])
E1 = np.array([2.0, -1.0, 0.0]) / np.sqrt(5)
E2 = np.cross(A, E1)
E2 /= np.linalg.norm(E2)
H = 2.6
CORNERS = [P + s * H * E1 + t * H * E2 for s, t in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
assert all(abs(A @ v - B) < 1e-12 for v in CORNERS + [P, X])
assert A @ (X - P) == 0 and np.linalg.norm(A) == 3 and abs(E1 @ E2) < 1e-12
TIP = P + 0.8 * A
ALT = ("A shaded square patch of the plane x + 2y + 2z = 6, seen at a slant. From its point p an arrow a rises at a "
       "right angle to the patch. A second arrow from p to another point x of the plane lies in the patch and is "
       "labelled x - p, with a right angle mark between it and a.")


@figure("n2-hyperplane-normal", size=(3.0, 2.3), view=(-35, 25), alt=ALT)
def hyperplane(c):
    c.polygon3(CORNERS, k=0.85, opacity=0.85)
    c.arrow3(P, X, color="ink", width=0.8)
    c.label(P + 0.4 * (X - P), r"\mathbf{x} - \mathbf{p}", pos="left")
    c.point(X, r"\mathbf{x}", pos="left")
    s = 0.3
    e1, e2 = (X - P) / np.linalg.norm(X - P), A / np.linalg.norm(A)
    sq = [P + s * e1, P + s * e1 + s * e2, P + s * e2]
    c.segment3(sq[0], sq[1], width=0.5)
    c.segment3(sq[1], sq[2], width=0.5)
    c.arrow3(P, TIP, color="accent", width=1.2, label=r"\mathbf{a}", pos="right")
    c.point(P, r"\mathbf{p}", pos="below")
