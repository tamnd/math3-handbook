"""C1, Chapter 8, fig:itm-zigzag. Steepest descent and conjugate gradients on a 2 x 2 quadratic.

A is the symmetric positive definite matrix with the eigenvalues 1 and 8 and the eigenvectors at 30 degrees, so
kappa = 8, and b = A x* with x* = (0.4, 0.3). Both methods start at x_0 = x* + Q(-1.6, -0.2), where Q is the rotation:
the error has the components 1/lambda along the eigenvectors, the worst start for steepest descent. They are the Python copies of the Go
functions Steepest and CG with a given start. The program draws level sets of f(x) = x^T A x / 2 - b^T x, ellipses around x*. It checks
that the steepest descent steps are orthogonal to each other in turn, that the A-norm of the error falls by at most
(kappa - 1)/(kappa + 1) = 7/9 per step, and exactly by
this factor from this start, and that CG reaches x* in 2 steps up to rounding."""

import math

import numpy as np

from _itm import cg, steepest
from mhb.figlib import WIDE, figure

T = math.radians(30)
Q = np.array([[math.cos(T), -math.sin(T)], [math.sin(T), math.cos(T)]])
A = Q @ np.diag([1.0, 8.0]) @ Q.T
XS = np.array([0.4, 0.3])
B = A @ XS
X0 = XS + Q @ np.array([-1.6, -0.2])
SD, _ = steepest(lambda x: A @ x, B, 14, x0=X0)
CGX, _ = cg(lambda x: A @ x, B, 2, x0=X0)
KAPPA = 8.0


def anorm(e):
    return math.sqrt(e @ A @ e)


for k in range(len(SD) - 2):
    d1, d2 = SD[k + 1] - SD[k], SD[k + 2] - SD[k + 1]
    assert abs(d1 @ d2) < 1e-9 * (np.linalg.norm(d1) * np.linalg.norm(d2))
    assert anorm(SD[k + 1] - XS) <= (KAPPA - 1) / (KAPPA + 1) * anorm(SD[k] - XS) * (1 + 1e-9)
    if k < 8:
        assert anorm(SD[k + 1] - XS) >= (KAPPA - 1) / (KAPPA + 1) * anorm(SD[k] - XS) * (1 - 1e-6)
assert np.linalg.norm(CGX[2] - XS) < 1e-12

ALT = ("Nested ellipses, the level sets of a quadratic, tilted by 30 degrees and about three times longer than "
       "wide, around the minimum at the centre. From a start point at the lower left, the black path of steepest descent "
       "zigzags towards the centre in many short steps at right angles. The accent path of conjugate gradients "
       "takes two straight steps and lands on the centre.")


@figure("c1-itm-zigzag", size=(WIDE, 2.3), aspect="equal", alt=ALT)
def zigzag(c):
    f0 = (X0 - XS) @ A @ (X0 - XS)
    for s in (0.02, 0.08, 0.2, 0.45, 1.0):
        lev = s * f0
        pts = []
        for t in range(181):
            phi = 2 * math.pi * t / 180
            v = Q @ np.array([math.cos(phi) * math.sqrt(lev / 1.0), math.sin(phi) * math.sqrt(lev / 8.0)])
            pts.append(tuple(XS + v))
        c.polyline(pts, color="light", width=0.6)
    c.polyline([tuple(x) for x in SD], color="ink", width=0.8)
    for x in SD[:9]:
        c.point(tuple(x), r=1.3, color="ink")
    c.polyline([tuple(x) for x in CGX], color="accent", width=1.0)
    for x in CGX:
        c.point(tuple(x), r=1.7, color="accent")
    c.label(tuple(X0), "x_0", pos="left", gap=3)
    c.label(tuple(XS), "x", pos="below right", gap=3)
    c.label(tuple(SD[4]), "steepest descent", pos="below right", math=False, size="footnotesize", gap=4)
    c.label(tuple((CGX[0] + CGX[1]) / 2), "CG", pos="above left", math=False, size="footnotesize", color="accent", gap=3)
