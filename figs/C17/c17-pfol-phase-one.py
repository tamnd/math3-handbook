"""C17, Chapter 12, fig:pfol-phase-one. Two paths through the analytic centre of the polygon of the volume.

The start y_0 = (0.3, 1.75) is an interior point. With d = -phi'(y_0) the minimizers of tau <d, x> + phi(x) form
a path that passes through y_0 at tau = 1 and ends at the analytic centre x_F at tau = 0. The central path of
c = (-3, -2) starts at x_F and ends at (3, 1). The program checks both ends, and computes the asymmetry
pi = inf {s > 0 : x_F + (y_0 - x_F)/s in P} by bisection.
"""

import numpy as np

from _pfol import A, B, C, CORNERS, centre, inside
from mhb.figlib import figure

Y0 = np.array([0.3, 1.75])
assert inside(Y0)
D = -(A.T @ (1 / (B - A @ Y0)))             # d = -phi'(y_0)
XF = centre(0.0)


def aux(tau, x):
    """The minimizer of tau <d, x> + phi(x), by damped Newton steps from x."""
    for _ in range(300):
        s = B - A @ x
        g = tau * D + A.T @ (1 / s)
        h = A.T @ np.diag(1 / s**2) @ A
        d = -np.linalg.solve(h, g)
        lam = float(np.sqrt(max(0.0, -g @ d)))
        if lam < 1e-12:
            break
        x = x + (d if lam < 0.25 else d / (1 + lam))
    return x


assert np.allclose(aux(1.0, Y0), Y0) and np.allclose(aux(0.0, Y0), XF)
AUX = [tuple(aux(tau, Y0)) for tau in np.linspace(1, 0, 60)]
MAIN = [tuple(centre(t, XF)) for t in np.concatenate([[0], np.geomspace(1e-3, 1e4, 200)])]
assert np.allclose(MAIN[-1], (3, 1), atol=1e-3)

lo, hi = 0.0, 1.0                           # pi: x_F + (y_0 - x_F)/s is in P exactly for s >= pi
for _ in range(60):
    mid = (lo + hi) / 2
    if inside(XF + (Y0 - XF) / mid):
        hi = mid
    else:
        lo = mid
PI = hi
assert 0.85 < PI < 0.86

ALT = ("The quadrilateral of the program of the volume. A dashed curve runs from the start point y_0 near the upper "
       "left corner down to the analytic centre x_F. From there a solid curve, the central path, runs to the right "
       "and up into the corner (3, 1).")


@figure("c17-pfol-phase-one", size=(3.4, 2.4), alt=ALT)
def phase_one(a):
    a.view(-0.45, 3.7, -0.4, 2.45)
    a.region(CORNERS, color="accent")
    a.path(CORNERS, color="ink", width=0.8, closed=True)
    a.axes(-0.3, 3.5, -0.3, 2.3, xlabel="x_1", ylabel="x_2", xticks=(1, 2, 3), yticks=(1, 2), over=0.2)
    a.path(AUX, color="ink", width=1.2, dash="dashed")
    a.path(MAIN, color="ink", width=1.4)
    a.point(tuple(Y0), "y_0", pos="right", size="small")
    a.point(tuple(XF), "x_F", pos="below left", size="small")
    a.point((3, 1), "(3, 1)", pos="right", size="small")
