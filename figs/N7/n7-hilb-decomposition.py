"""N7, Chapter 2, fig:hilb-decomposition. The orthogonal decomposition of a vector of R^3 along a plane.

The plane M is x_1 + x_2 + x_3 = 0, with the normal n = (1, 1, 1). The vector x = (1, 2, 3) has the projection
Px = x - (<n, x>/<n, n>) n = (-1, 0, 1) in M, and x - Px = (2, 2, 2) is a multiple of n. The program checks that Px
lies in M, that x - Px is orthogonal to M, and that Px is nearer to x than other points of M on a grid.
"""

import math

import numpy as np

from mhb.figlib import figure

N = np.array([1.0, 1.0, 1.0])
X = np.array([1.0, 2.0, 3.0])
PX = X - (N @ X) / (N @ N) * N
R = X - PX
assert np.allclose(PX, [-1, 0, 1]) and np.allclose(R, [2, 2, 2])
U = np.array([1.0, -1.0, 0.0]) / math.sqrt(2)          # an orthonormal basis of M
W = np.array([1.0, 1.0, -2.0]) / math.sqrt(6)
assert abs(U @ N) < 1e-15 and abs(W @ N) < 1e-15 and abs(PX @ N) < 1e-15
assert abs(R @ U) < 1e-14 and abs(R @ W) < 1e-14
D = np.linalg.norm(R)
for i in range(-20, 21):
    for j in range(-20, 21):
        m = 0.15 * i * U + 0.15 * j * W
        assert np.linalg.norm(X - m) >= D - 1e-12
S = 2.2
U2, W2 = math.cos(0.5) * U + math.sin(0.5) * W, -math.sin(0.5) * U + math.cos(0.5) * W   # a turned square
PATCH = [s * U2 + t * W2 for s, t in ((-S, -S), (S, -S), (S, S), (-S, S))]

ALT = ("A plane M through the origin drawn as a tilted square in space. From the origin an arrow goes to the point "
       "x = (1, 2, 3) above the plane, and a second arrow goes in the plane to its projection Px = (-1, 0, 1). A "
       "third arrow, normal to the plane, goes from Px up to x. A small square marks the right angle at Px.")


@figure("n7-hilb-decomposition", size=(2.6, 2.4), view=(225, 70), alt=ALT)
def decomposition(c):
    c.polygon3(PATCH, fill="accent", k=0.85, opacity=0.6, edge="muted")
    o = np.zeros(3)
    c.arrow3(o, PX, color="accent", width=1.1)
    c.arrow3(PX, X, color="ink", width=0.9)
    c.arrow3(o, X, color="ink", width=1.1)
    s = 0.3
    a = (o - PX) / np.linalg.norm(PX) * s
    b = R / D * s
    for p, q in ((PX + a, PX + a + b), (PX + a + b, PX + b)):
        c.segment3(p, q, color="ink", width=0.4)
    c.point(o, r=1.4)
    c.label(o, "0", pos="below", size="footnotesize", gap=3)
    c.label(X, "x", pos="above", size="footnotesize")
    c.label(PX, "Px", pos="below", color="accent", size="footnotesize", gap=3)
    c.label(PX + 0.55 * R, "x - Px", pos="left", size="footnotesize", gap=3)
    c.label(PATCH[1] * 0.7, "M", pos="center", color="muted", size="footnotesize")
