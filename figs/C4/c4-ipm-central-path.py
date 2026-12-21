"""C4, Chapter 9, fig:ipm-central-path. The central path of the linear program min -(x + y) subject to x, y >= 0,
x + 2y <= 4 and 3x + y <= 6, whose solution is the vertex (8/5, 6/5) with the value -14/5.

The program finds x*(t), the minimizer of t f + phi with phi = -sum log(b_i - a_i^T x), by damped Newton (pure Newton once the decrement is below 0.1, where
the full step stays inside), and checks
that the gradient is 0 there, that the dual point lambda_i = 1/(t (b_i - a_i^T x*(t))) is feasible for the dual
(A^T lambda = -c up to rounding) and that the gap f(x*(t)) - g(lambda) is m/t = 4/t (thm:ipm-central-path-gap). The
analytic centre x*(0) is near (0.68, 0.72). Each panel draws the polygon, the path from the analytic centre to the
vertex, and the level curves t f + phi = F*(t) + 0.5, 2 and 5 for t = 1, 4 and 16 (found by bisection along rays)."""

import math

import numpy as np

from _c4ipm import level_curve
from mhb.figlib import FULL, figure

A = np.array([[-1.0, 0], [0, -1], [1, 2], [3, 1]])
B = np.array([0.0, 0, 4, 6])
C = np.array([-1.0, -1])
VERTS = [(0, 0), (2, 0), (1.6, 1.2), (0, 2)]
TS = (1, 4, 16)


def F(t, x):
    r = B - A @ np.asarray(x)
    return math.inf if np.any(r <= 0) else t * (C @ x) - float(np.sum(np.log(r)))


def center(t, x):
    x = np.array(x, float)
    for _ in range(100):
        r = B - A @ x
        g = t * C + A.T @ (1 / r)
        H = (A.T * (1 / r**2)) @ A
        p = -np.linalg.solve(H, g)
        lam2 = -g @ p
        if lam2 < 1e-28:
            break
        s = 1.0
        while lam2 > 0.01 and F(t, x + s * p) > F(t, x) - 0.25 * s * lam2:
            s /= 2                                              # damped phase; pure Newton once lambda < 0.1
        x = x + s * p
    return x


X0 = center(0, (0.5, 0.5))
assert abs(X0[0] - 0.683) < 1e-3 and abs(X0[1] - 0.724) < 1e-3
PATH, x = [tuple(X0)], X0
for t in np.geomspace(0.05, 1e4, 120):
    x = center(t, x)
    r = B - A @ x
    lam = 1 / (t * r)
    assert np.linalg.norm(A.T @ lam + C) < 1e-9 and np.all(lam > 0)
    assert abs((C @ x) - (-B @ lam) - 4 / t) < 1e-9 * max(1, 4 / t)
    PATH.append(tuple(x))
assert abs(PATH[-1][0] - 1.6) < 1e-3 and abs(PATH[-1][1] - 1.2) < 1e-3
XT = {t: center(t, X0) for t in TS}
LEVELS = (0.5, 2, 5)

ALT = ("Three panels, for t = 1, 4 and 16. Each shows the same quadrilateral with corners (0, 0), (2, 0), (8/5, 6/5) "
       "and (0, 2), and an accent curve, the central path, from the analytic centre near (0.68, 0.72) to the "
       "corner (8/5, 6/5). In each panel three nested closed curves are level curves of the barrier problem for "
       "that t, around a black dot at its minimizer on the path. As t grows the dot moves along the path toward "
       "the corner, and the curves become smaller and pressed against the two sides that meet there.")


@figure("c4-ipm-central-path", size=(FULL, 2.0), panels=3, alt=ALT)
def central(*cs):
    for c, t in zip(cs, TS):
        c.view(-0.25, 2.3, -0.25, 2.25)
        c.axes(0, 2.1, 0, 2.1, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[1, 2], over=0.1)
        c.region(VERTS, color="accent", k=0.92, edge="ink", width=0.6)
        xt = XT[t]
        for d in LEVELS:
            pts = level_curve(lambda p: F(t, p), tuple(xt), F(t, xt) + d, n=160)
            c.polyline(pts + [pts[0]], color="muted", width=0.5)
        c.curve(PATH, color="accent", width=1.0)
        c.point(tuple(X0), r=1.2, color="accent")
        c.point(tuple(xt), r=1.6)
        c.point((1.6, 1.2), hollow=True, r=1.6)
        c.caption = f"$t = {t}$"
