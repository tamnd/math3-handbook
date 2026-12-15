"""A2, Chapter 9, fig:spec-polar. The polar decomposition of a shear: T = UP.

T = [[1, 2], [0, 1]]. Its positive part P = sqrt(T^T T) = [[1, 1], [1, 3]]/sqrt 2 has the eigenvalues sqrt 2 + 1 and
sqrt 2 - 1 on orthonormal eigenvectors e_1, e_2. Its unitary part U = [[1, 1], [-1, 1]]/sqrt 2 turns by -45 degrees.
Panel (a): the unit circle with e_1 and e_2. Panel (b): P stretches the circle into an ellipse along e_1 and e_2.
Panel (c): U turns that ellipse into the image of the circle under T. The method: the program checks P^2 = T^T T, that
P has the eigenvalues above, that U is orthogonal with determinant 1, that UP = T, and that the singular values of T
are sqrt 2 + 1 and sqrt 2 - 1.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

T = np.array([[1.0, 2.0], [0.0, 1.0]])
r = 1 / np.sqrt(2)
P = r * np.array([[1.0, 1.0], [1.0, 3.0]])
U = r * np.array([[1.0, 1.0], [-1.0, 1.0]])
assert np.allclose(P @ P, T.T @ T) and np.allclose(U @ P, T)
assert np.allclose(U.T @ U, np.eye(2)) and np.isclose(np.linalg.det(U), 1)
w, E = np.linalg.eigh(P)
assert np.allclose(w, [np.sqrt(2) - 1, np.sqrt(2) + 1])
assert np.allclose(np.linalg.svd(T, compute_uv=False), [np.sqrt(2) + 1, np.sqrt(2) - 1])
e1, e2 = E[:, 1], E[:, 0]
if e1[1] < 0:
    e1 = -e1
if e2[0] > 0:
    e2 = -e2
ts = np.linspace(0, 2 * np.pi, 241)
circle = np.stack([np.cos(ts), np.sin(ts)])
W = 2.55

ALT = ("Three panels. Left: a coloured unit circle with two perpendicular arrows. Middle: a tilted ellipse, long along "
       "the first arrow and short along the second. Right: the same ellipse turned clockwise by 45 degrees.")


@figure("a2-spec-polar", size=(FULL, 2.0), panels=3, alt=ALT)
def polar(a, b, c):
    for cv, A, cap, names in ((a, np.eye(2), "the unit circle", ("e_1", "e_2")),
                              (b, P, "after $P$", ("Pe_1", "Pe_2")),
                              (c, U @ P, "after $U$: the image under $T$", ("Te_1", "Te_2"))):
        cv.view(-W, W, -W, W)
        cv.line((0, 0), (1, 0), color="light")
        cv.line((0, 0), (0, 1), color="light")
        img = A @ circle
        cv.path(list(zip(*img)), color="accent", width=style.CURVE, closed=True, fill=tint("accent", 0.88))
        cv.arrow((0, 0), tuple(A @ e1), color="ink", label=names[0])
        cv.arrow((0, 0), tuple(A @ e2), color="ink", label=names[1])
        cv.caption = cap
