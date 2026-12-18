"""C3, Chapter 4, fig:qrl-ls-geometry. The least squares problem in R^3 with n = 2: b, its projection A x on the
range of A, the residual r and the angle theta.

The program takes A with the columns (1, 0, 0) and (0.3, 1, 0), so the range is the plane z = 0, and b = (1.6, 1.2,
1.1). It solves the normal equations, and checks that r = b - A x is orthogonal to both columns, that
b = A x + r, and that tan theta = ||r|| / ||A x|| for the angle theta between b and the plane."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

A = np.array([[1.0, 0.3], [0.0, 1.0], [0.0, 0.0]])
B = np.array([1.6, 1.2, 1.1])
X = np.linalg.solve(A.T @ A, A.T @ B)
AX = A @ X
R = B - AX
assert np.abs(A.T @ R).max() < 1e-14 and np.allclose(AX + R, B)
TH = math.acos(B @ AX / (np.linalg.norm(B) * np.linalg.norm(AX)))
assert abs(math.tan(TH) - np.linalg.norm(R) / np.linalg.norm(AX)) < 1e-12
PLANE = [(-0.6, -0.5, 0), (2.4, -0.5, 0), (2.4, 2.0, 0), (-0.6, 2.0, 0)]

ALT = ("A grey tilted plane, the range of A, seen from above at a slant. From the origin a black arrow b rises "
       "above the plane. An accent arrow A x lies in the plane, under b. A grey arrow r goes straight up from the "
       "tip of A x to the tip of b, with a right angle mark at its foot. The angle theta between b and A x is "
       "marked at the origin.")


@figure("c3-qrl-ls-geometry", size=(WIDE, 2.4), view=(-60, 22), alt=ALT)
def geometry(c):
    c.polygon3(PLANE, fill="muted", k=0.85, edge="muted")
    c.label(PLANE[1], r"\operatorname{range}(A)", pos="right", color="muted", size="footnotesize")
    c.arrow3((0, 0, 0), tuple(AX), color="accent", width=1.1, label="A x", pos="below")
    c.arrow3(tuple(AX), tuple(B), color="muted", width=0.9)
    c.arrow3((0, 0, 0), tuple(B), color="ink", width=1.0, label="b", pos="above")
    c.label(tuple((AX + B) / 2), "r", pos="right", color="muted")
    s = 0.15
    up, back = np.array([0, 0, 1.0]), -AX / np.linalg.norm(AX)
    c.segment3(tuple(AX + s * up), tuple(AX + s * up + s * back), color="ink", width=0.5)
    c.segment3(tuple(AX + s * back), tuple(AX + s * up + s * back), color="ink", width=0.5)
    t = np.linspace(0, 1, 20)
    u, w = AX / np.linalg.norm(AX), B / np.linalg.norm(B)
    arc = [tuple(0.5 * ((1 - a) * u + a * w) / np.linalg.norm((1 - a) * u + a * w)) for a in t]
    for p, q in zip(arc[:-1], arc[1:]):
        c.segment3(p, q, color="ink", width=0.5)
    c.label(arc[10], r"\theta", pos="right", size="footnotesize")
