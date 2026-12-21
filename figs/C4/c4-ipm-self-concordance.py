"""C4, Chapter 9, fig:ipm-self-concordance. Dikin ellipsoids of the barrier phi(x) = -sum log(b_i - a_i^T x) of the
polygon x, y >= 0, x + 2y <= 4, 3x + y <= 6.

The Dikin ellipsoid at an interior point x is {y : (y - x)^T H (y - x) < 1} with H the Hessian of phi at x. For a
polyhedron every point of it has |a_i^T (y - x)| < b_i - a_i^T x, so it lies inside the polygon. The program takes
three points, the analytic centre near (0.68, 0.72), the point (1.5, 0.9) near the side 3x + y = 6 and the point
(0.25, 1.75) near the corner (0, 2), and checks on 361 points of each boundary curve that every slack stays positive
and that the largest ratio |a_i^T (y - x)|/(b_i - a_i^T x) is at most 1."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

A = np.array([[-1.0, 0], [0, -1], [1, 2], [3, 1]])
B = np.array([0.0, 0, 4, 6])
VERTS = [(0, 0), (2, 0), (1.6, 1.2), (0, 2)]


def hess(x):
    r = B - A @ x
    return (A.T * (1 / r**2)) @ A


def analytic_centre():
    x = np.array([0.5, 0.5])
    for _ in range(50):
        r = B - A @ x
        g, H = A.T @ (1 / r), hess(x)
        x = x - np.linalg.solve(H, g)
    return x


def dikin(x, n=360):
    L = np.linalg.cholesky(hess(x))
    pts = []
    for k in range(n + 1):
        a = 2 * math.pi * k / n
        pts.append(x + np.linalg.solve(L.T, np.array([math.cos(a), math.sin(a)])))
    return pts


POINTS = [analytic_centre(), np.array([1.5, 0.9]), np.array([0.25, 1.75])]
assert abs(POINTS[0][0] - 0.683) < 1e-3 and abs(POINTS[0][1] - 0.724) < 1e-3
WORST = []
for x in POINTS:
    r = B - A @ x
    assert np.all(r > 0)
    ratios = [float(np.max(np.abs(A @ (y - x)) / r)) for y in dikin(x)]
    assert max(ratios) <= 1 + 1e-12
    for y in dikin(x):
        assert np.all(B - A @ y > 0)
    WORST.append(max(ratios))
assert all(w > 0.6 for w in WORST)

ALT = ("A quadrilateral with corners (0, 0), (2, 0), (8/5, 6/5) and (0, 2). Inside it are three tinted ellipses, "
       "each around a marked point: a large round one around the analytic centre near (0.68, 0.72), a thin one "
       "around (1.5, 0.9) pressed against the side 3x + y = 6, and a thin one around (0.25, 1.75) near the corner "
       "(0, 2). Every ellipse stays inside the quadrilateral, and each is thin in the directions of the nearby "
       "sides.")


@figure("c4-ipm-self-concordance", size=(WIDE, 2.5), alt=ALT)
def dikin_fig(c):
    c.axes(0, 2.2, 0, 2.2, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[1, 2], over=0.1)
    c.polygon(VERTS + [VERTS[0]], color="ink", width=0.8)
    for x in POINTS:
        pts = [tuple(p) for p in dikin(x)]
        c.region(pts, color="accent", k=0.75, edge="accent", width=0.8)
        c.point(tuple(x), r=1.4)
    c.label((1.6, 1.2), r"(\tfrac85, \tfrac65)", pos="above right", size="footnotesize")
