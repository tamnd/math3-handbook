"""C4, Chapter 8, fig:qnwt-indefinite. A Newton step toward a saddle point and a modified step toward a minimizer.

The function f(x, y) = x^4/4 - x^2/2 + y^2/2 has the minimizers (1, 0) and (-1, 0), with f = -1/4, and the saddle
point (0, 0). At (0.3, 1) the gradient is (-0.273, 1) and the Hessian is diag(-0.73, 1), which is indefinite. The
Newton step -(Hessian)^{-1} gradient is (-0.3740, -1) and lands at (-0.0740, 0), near the saddle point. The step with
the eigenvalue modification diag(0.73, 1) is (0.3740, -1) and lands at (0.6740, 0), on the way to the minimizer
(1, 0). TestIndefinite checks the shifted step instead. In x the Newton step goes uphill. The level curve f = c is y = +-sqrt(2 (c - x^4/4 + x^2/2)); the program draws c = -0.2,
-0.1, 0, 0.2 and 0.6 and checks f = c on each curve, the two steps and the descent property of each."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

LEVELS = (-0.2, -0.1, 0.0, 0.2, 0.6)
N = 160


def f(x, y):
    return x ** 4 / 4 - x * x / 2 + y * y / 2


def arc(cv, a, b):
    """The closed level curve f = cv over [a, b] in x (upper half, then lower half back)."""
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / N)) / 2 for k in range(N + 1)]
    up = [(x, math.sqrt(max(2 * (cv - x ** 4 / 4 + x * x / 2), 0.0))) for x in xs]
    pts = up + [(x, -y) for x, y in reversed(up[1:-1])]
    assert all(abs(f(x, y) - cv) < 1e-9 for x, y in pts)
    return pts


def curves(cv):
    if cv < 0:
        lo, hi = math.sqrt(1 - math.sqrt(1 + 4 * cv)), math.sqrt(1 + math.sqrt(1 + 4 * cv))
        right = arc(cv, lo, hi)
        return [right, [(-x, y) for x, y in right]]
    if cv == 0:
        right = arc(0.0, 0.0, math.sqrt(2))
        return [right, [(-x, y) for x, y in right]]
    hi = math.sqrt(1 + math.sqrt(1 + 4 * cv))
    return [arc(cv, -hi, hi)]


X = np.array([0.3, 1.0])
g = np.array([X[0] ** 3 - X[0], X[1]])
H = np.diag([3 * X[0] ** 2 - 1, 1.0])
assert np.allclose(g, [-0.273, 1]) and np.allclose(H, np.diag([-0.73, 1]))
p_pure = -np.linalg.solve(H, g)
p_mod = -np.linalg.solve(np.diag(np.abs(np.diag(H))), g)
assert abs(p_pure[0] + 0.37397) < 1e-5 and abs(p_mod[0] - 0.37397) < 1e-5
assert g[0] * p_pure[0] > 0 and g[0] * p_mod[0] < 0  # in x the pure step goes uphill, the modified one downhill
END_PURE, END_MOD = X + p_pure, X + p_mod
assert abs(END_PURE[0] + 0.07397) < 1e-5 and abs(END_MOD[0] - 0.67397) < 1e-5 and END_MOD[1] == 0

ALT = ("Level curves of a function with two minimizers at (-1, 0) and (1, 0) and a saddle point at the origin: "
       "small ovals around each minimizer, a figure eight through the origin, and wide curves around both. From the "
       "point (0.3, 1) one arrow, the Newton step, goes down and to the left, ending next to the saddle point. "
       "A second arrow, the modified step, goes down and to the right, ending at (0.674, 0) on the way to the "
       "minimizer (1, 0).")


@figure("c4-qnwt-indefinite", size=(WIDE, 2.6), alt=ALT)
def indefinite(c):
    c.view(-1.85, 1.85, -1.35, 1.35)
    c.axes(-1.7, 1.6, -1.2, 1.15, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-1, 1], zero="")
    for cv in LEVELS:
        for pts in curves(cv):
            c.polygon(pts, color="muted", width=0.9 if cv == 0 else 0.6)
    c.arrow(X, END_PURE, color="series1", width=1.1)
    c.arrow(X, END_MOD, color="series2", width=1.1)
    c.label((0.5 * (X[0] + END_PURE[0]) - 0.08, 0.5), r"\text{Newton}", pos="left", color="series1", halo=True)
    c.label((0.5 * (X[0] + END_MOD[0]) + 0.08, 0.5), r"\text{modified}", pos="right", color="series2", halo=True)
    c.point(X, color="ink")
    c.label(X, "(0.3, 1)", pos="above right", halo=True)
    c.point((0, 0), color="ink", hollow=True)
    c.point((1, 0), color="ink")
    c.point((-1, 0), color="ink")
