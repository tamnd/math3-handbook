"""N4, Chapter 4, fig:dep-variational. A square of initial values, its image under the pendulum flow, and the
linear image from the variational equation.

The pendulum x' = v, v' = -sin x. The square of side 0.6 about xi = (1, 0) is carried by the time-1.5 map phi.
The program moves 400 points of its edge by rk4 (300 steps), and solves the variational equation
X' = [[0, 1], [-cos x(t), 0]] X, X(0) = I, along the solution through xi. The dashed parallelogram is
phi(xi) + X(1.5)(p - xi) for p on the edge. It checks that X(1.5) agrees with difference quotients of phi to
10^-5, that det X(1.5) = 1 (Liouville's formula for a field with divergence 0) to 10^-9, and that the curved
image and the parallelogram differ by at most 0.11 on the edge.
"""

import numpy as np

from mhb.figlib import HALF, figure, style
from n4kit import rk4

XI = np.array([1.0, 0.0])
T1, N = 1.5, 300
S = 0.3


def pend(t, X):
    X = np.asarray(X, float)
    out = np.empty_like(X)
    out[0::2] = X[1::2]
    out[1::2] = -np.sin(X[0::2])
    return out


def var(t, Y):
    x, v, a, b, c, d = Y
    return np.array([v, -np.sin(x), c, d, -np.cos(x) * a, -np.cos(x) * b])


def flow(P):
    _, xs = rk4(pend, np.asarray(P, float).ravel(), 0.0, T1, N)
    return xs[-1].reshape(-1, 2)


CORNERS = [np.array(z) for z in [(-S, -S), (S, -S), (S, S), (-S, S)]]
EDGE = np.array([XI + p + (q - p) * j / 100 for p, q in zip(CORNERS, CORNERS[1:] + CORNERS[:1])
                 for j in range(100)])
IMG = flow(EDGE)
_, ys = rk4(var, np.array([1.0, 0.0, 1, 0, 0, 1]), 0.0, T1, N)
PHI = ys[-1, :2]
X = ys[-1, 2:].reshape(2, 2)
eps = 1e-6
FD = np.column_stack([(flow([XI + eps * e])[0] - flow([XI - eps * e])[0]) / (2 * eps) for e in np.eye(2)])
assert np.max(np.abs(FD - X)) < 1e-5
assert abs(np.linalg.det(X) - 1) < 1e-9
LIN = PHI + (EDGE - XI) @ X.T
GAP = float(np.max(np.linalg.norm(IMG - LIN, axis=1)))
assert 0.08 < GAP < 0.12, GAP
_, ORB = rk4(pend, XI, 0.0, T1, N)

ALT = ("At the right a small square around the point (1, 0). An arc of the orbit leads from its centre to a "
       "curved four-sided region further down and to the left, which is the image of the square. Over the region "
       "a dashed parallelogram, the linear image, almost covers it.")
H_IN = 2.6


@figure("n4-dep-variational", size=(HALF, H_IN), aspect="equal", alt=ALT)
def variational(c):
    c.view(-0.9, 1.55, -1.25, 0.55)
    c.axes(-0.8, 1.4, -1.15, 0.45, xlabel="x", ylabel="v", xticks=(), yticks=(), zero="")
    sq = [tuple(map(float, p)) for p in EDGE]
    c.region(sq, color="muted", edge="ink", width=style.CTRL)
    c.region([tuple(map(float, p)) for p in IMG], color="accent", edge="accent", width=style.VECTOR)
    c.path([tuple(map(float, p)) for p in LIN], color="ink", width=style.CTRL, dash="dashed", closed=True)
    c.path([tuple(map(float, p)) for p in ORB], color="muted", width=style.CTRL)
    c.point(tuple(XI), r=1.5)
    c.point(tuple(map(float, PHI)), r=1.5)
    c.label(tuple(XI + [S, S]), r"Q", pos="above right", size="footnotesize")
    c.label(tuple(map(float, PHI + [0.0, -0.33])), r"\varphi_{t}(Q)", pos="below", color="accent",
            size="footnotesize")
