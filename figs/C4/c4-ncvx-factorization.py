"""C4, Chapter 12, fig:ncvx-factorization. The function (uv - 1)^2 in the (u, v) plane.

f(u, v) = (uv - 1)^2 has the gradient 2(uv - 1)(v, u). Its critical points are the hyperbola uv = 1, where f = 0 is
the minimum, and the origin, where the Hessian [[0, -2], [-2, 0]] has the eigenvalues 2 and -2: a strict saddle. The
level curves are the hyperbolas uv = 1 +- sqrt(f). On the line u = -v gradient descent stays on the line and goes to
the saddle; this line is the stable manifold. The program draws level curves and paths of gradient descent with the
step 0.05 from twelve random starts in [-2, 2]^2 (SplitMix64 from the seed 7) and checks that each path ends on the
hyperbola uv = 1, and that a start on u = -v goes to the origin."""

import math

import numpy as np

from _c4prox import Rand
from mhb.figlib import WIDE, figure

STEP = 0.05


def grad(u, v):
    r = 2 * (u * v - 1)
    return r * v, r * u


def gd(u, v, n):
    path = [(u, v)]
    for _ in range(n):
        gu, gv = grad(u, v)
        u, v = u - STEP * gu, v - STEP * gv
        path.append((u, v))
    return path


H = np.array([[0.0, -2], [-2, 0]])
assert np.allclose(sorted(np.linalg.eigvalsh(H)), [-2, 2])
end = gd(0.9, -0.9, 400)[-1]
assert math.hypot(*end) < 1e-9
R = Rand(7)
STARTS = [(2 * R.uniform(), 2 * R.uniform()) for _ in range(12)]
PATHS = []
for u0, v0 in STARTS:
    path = gd(u0, v0, 2000)
    assert abs(path[-1][0] * path[-1][1] - 1) < 1e-9
    PATHS.append(path[:120])

KS = (-2.0, -0.75, 0.25, 2.0, 3.5)


def hyperbola(k, lim=2.2, n=150):
    """The branches of uv = k inside the square [-lim, lim]^2."""
    lo = abs(k) / lim
    t = np.geomspace(lo, lim, n)
    if k > 0:
        return [list(zip(t, k / t)), list(zip(-t, -k / t))]
    return [list(zip(t, k / t)), list(zip(-t, -k / t))]


ALT = ("The square from -2.2 to 2.2 in the (u, v) plane. The thick curve is the hyperbola uv = 1, in the first and "
       "third quadrants, where (uv - 1)^2 is 0: every point of it is a global minimum. Thin hyperbolas are other "
       "level curves, and the axes are the level curve f = 1 through the saddle at the origin, a hollow dot. A "
       "dashed line u = -v through the origin is the stable manifold of the saddle. Twelve paths of gradient "
       "descent from random starts each end on the thick hyperbola.")


@figure("c4-ncvx-factorization", size=(WIDE, 2.9), alt=ALT)
def factor(c):
    c.view(-2.4, 2.6, -2.35, 2.35)
    c.polygon([(-2.2, -2.2), (2.2, -2.2), (2.2, 2.2), (-2.2, 2.2)], color="light", width=0.4)
    c.segment((-2.2, 0), (2.2, 0), color="muted", width=0.5)
    c.segment((0, -2.2), (0, 2.2), color="muted", width=0.5)
    c.segment((-2.2, 2.2), (2.2, -2.2), color="muted", width=0.6, dash="dashed")
    for k in KS:
        for br in hyperbola(k):
            c.path(br, color="muted", width=0.4)
    for br in hyperbola(1.0):
        c.path(br, color="series2", width=1.6)
    for (u0, v0), path in zip(STARTS, PATHS):
        c.path(path, color="series1", width=0.7)
        c.point((u0, v0), color="series1", r=1.0)
    c.point((0, 0), color="ink", hollow=True, r=1.8)
    c.label((2.2, 1 / 2.2), "uv = 1", pos="right", size="footnotesize", color="series2")
    c.label((2.2, -2.2), "u = -v", pos="right", size="footnotesize", color="muted")
    c.label((2.2, 0), "u", pos="below right", size="footnotesize")
    c.label((0, 2.2), "v", pos="above right", size="footnotesize")
