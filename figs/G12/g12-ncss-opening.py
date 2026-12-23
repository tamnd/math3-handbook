"""G12, Chapter 11, fig:ncss-opening.

The image of the unit circle under g = ((2, 1), (1, 1)) as one stretch, as k D k^-1 and as k a n.

The program computes the factors, checks both products, and checks that the three ways end with the same points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

G = np.array([[2.0, 1.0], [1.0, 1.0]])
W, V = np.linalg.eigh(G)
K1 = np.stack([V[:, 1], V[:, 0]], axis=1)
K1 *= np.sign(K1[0, 0])
if np.linalg.det(K1) < 0:
    K1[:, 1] *= -1
D = np.diag([W[1], W[0]])
assert np.allclose(K1 @ D @ K1.T, G) and np.allclose(K1 @ K1.T, np.eye(2)) and abs(D[0, 0] - 2.6180) < 1e-4
R5 = math.sqrt(5)
K2, A, N = np.array([[2, -1], [1, 2]]) / R5, np.diag([R5, 1 / R5]), np.array([[1, 0.6], [0, 1]])
assert np.allclose(K2 @ A @ N, G) and np.allclose(K2 @ K2.T, np.eye(2))
CIRCLE = np.array([[math.cos(t), math.sin(t)] for t in np.linspace(0, 2 * math.pi, 145)[:-1]]).T
DOTS = np.eye(2)
ROWS = (((G, "g"),), ((K1.T, "k_1^{-1}"), (D, "D"), (K1, "k_1")), ((N, "n"), (A, "a"), (K2, "k")))
for row in ROWS:
    m = np.eye(2)
    for f, _ in row:
        m = f @ m
    assert np.allclose(m, G)
ALT = ("Three rows that start with the same circle and end with the same slanted ellipse, with a dark and a colored dot on "
       "each. The top row has one arrow. The middle row goes over a turned circle and a flat ellipse. The bottom row goes "
       "over a sheared circle and a flat ellipse.")
X = (0.0, 4.3, 10.2, 16.8)
HALF = (1.0, 1.2, 2.65, 2.3)
STEP = 3.7


@figure("g12-ncss-opening", size=(FULL, 3.3), alt=ALT)
def picture(c):
    def shape(m, i, y, last):
        o = np.array([X[i], y])
        c.polygon([tuple(o + p) for p in (m @ CIRCLE).T], fill=tint("accent", 0.8 if last else 0.92), color="ink", width=0.9)
        for j, color in ((0, "ink"), (1, "accent")):
            p = m @ DOTS[:, j]
            c.path([tuple(o), tuple(o + p)], color=color, width=0.7)
            c.point(tuple(o + p), color=color, r=2.1)

    for r, row in enumerate(ROWS):
        y = -STEP * r
        shape(np.eye(2), 0, y, False)
        m, at = np.eye(2), 0
        for f, name in row:
            m = f @ m
            to = 3 if len(row) == 1 else at + 1
            p, q = X[at] + HALF[at] + 0.3, X[to] - HALF[to] - 0.3
            c.arrow((p, y), (q, y), color="ink", width=0.8)
            c.label(((p + q) / 2, y), name, pos="above", gap=4)
            shape(m, to, y, to == 3)
            at = to
