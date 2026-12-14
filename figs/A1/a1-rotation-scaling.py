"""A1, Chapter 8, fig:rotation-scaling. The powers of 0.42 A for A = [[3, -2], [4, -1]], eigenvalues 1 +- 2i.

x_k = (0.42 A)^k x0 for x0 = (1, 0) and k = 0, ..., 30. With P = [[1, 0], [1, 1]] (columns x = (1, 1), y = (0, 1))
and C = [[1, -2], [2, 1]] we have A P = P C, so z_k = P^{-1} x_k turns by theta = atan 2 = 63.4 degrees and shrinks
by r = 0.42 sqrt 5 = 0.939 at each step. (a) The points x_k with the ellipses P (circle of radius |z_k|) for
k = 0, 6, 12, 18. (b) The points z_k with the circles. The method: the program computes x_k by repeated
multiplication and asserts the angle and the factor of the steps of z_k.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.array([[3.0, -2.0], [4.0, -1.0]])
P = np.array([[1.0, 0.0], [1.0, 1.0]])
C = np.array([[1.0, -2.0], [2.0, 1.0]])
assert np.allclose(A @ P, P @ C)
M = 0.42 * A
XS = [np.array([1.0, 0.0])]
for _ in range(30):
    XS.append(M @ XS[-1])
ZS = [np.linalg.solve(P, x) for x in XS]
R, TH = 0.42 * math.sqrt(5), math.atan2(2, 1)
assert abs(math.degrees(TH) - 63.43) < 0.01 and abs(R - 0.939) < 0.001
for z0, z1 in zip(ZS, ZS[1:], strict=False):
    assert abs(np.linalg.norm(z1) / np.linalg.norm(z0) - R) < 1e-9
    turn = (math.atan2(z1[1], z1[0]) - math.atan2(z0[1], z0[0])) % (2 * math.pi)
    assert abs(turn - TH) < 1e-9
RINGS = (0, 6, 12, 18)
ALT = ("Two panels. Left: points that spiral inward on nested ellipses. Right: the same points in other "
       "coordinates, spiralling inward on nested circles.")


def ring(c, rho, Q):
    ts = np.linspace(0, 2 * math.pi, 145)
    c.path([tuple(Q @ (rho * math.cos(t), rho * math.sin(t))) for t in ts], color="light", width=style.CTRL,
           closed=True)


def spiral(c, pts, Q):
    for k in RINGS:
        ring(c, float(np.linalg.norm(ZS[k])), Q)
    c.polyline([tuple(p) for p in pts], color="muted", width=style.CONSTR)
    for p in pts:
        c.point(p, color="accent", r=1.1)
    c.point(pts[0], color="ink", r=1.6)


@figure("a1-rotation-scaling", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def rotation_scaling(a, b):
    a.view(-2.1, 2.1, -2.1, 2.1)
    b.view(-1.6, 1.6, -1.6, 1.6)
    for c, (x0, x1, y0, y1) in ((a, (-2.1, 2.1, -2.1, 2.1)), (b, (-1.6, 1.6, -1.6, 1.6))):
        c.segment((x0, 0), (x1, 0), color="muted", width=style.AXIS)
        c.segment((0, y0), (0, y1), color="muted", width=style.AXIS)
    spiral(a, XS, P)
    spiral(b, ZS, np.eye(2))
    a.label(XS[0], r"\mathbf{x}_0", pos="below right", size="footnotesize")
    b.label(ZS[0], r"P^{-1}\mathbf{x}_0", pos="below right", size="footnotesize")
    a.caption = "usual coordinates"
    b.caption = r"coordinates of $\mathbf{x}, \mathbf{y}$"
