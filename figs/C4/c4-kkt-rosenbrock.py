"""C4, Chapter 3, fig:kkt-rosenbrock. The level curves of Rosenbrock's function f(x, y) = (1 - x)^2 + 100 (y - x^2)^2.

The level curve f = c is parametrized by 1 - x = sqrt(c) cos s and y - x^2 = (sqrt(c)/10) sin s, so it is closed
and bent along the parabola y = x^2. The program draws c = 0.5, 2, 8, 32 and 128, checks f = c on each curve, and
checks the numbers of Section 3.2: the gradient vanishes at (1, 1), and the Hessian there, with the rows (802, -400)
and (-400, 200), has the eigenvalues 1001.6 and 0.3994, with the ratio 2508."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

LEVELS = (0.5, 2, 8, 32, 128)
N = 720


def f(x, y):
    return (1 - x) ** 2 + 100 * (y - x * x) ** 2


def level(cv):
    r = math.sqrt(cv)
    pts = []
    for k in range(N):
        s = 2 * math.pi * k / N
        x = 1 - r * math.cos(s)
        pts.append((x, x * x + r / 10 * math.sin(s)))
    assert all(abs(f(x, y) - cv) < 1e-9 * cv for x, y in pts)
    return pts


H = np.array([[802.0, -400.0], [-400.0, 200.0]])
ev = np.linalg.eigvalsh(H)
assert abs(ev[0] - 0.3994) < 1e-4 and abs(ev[1] - 1001.6) < 0.05 and abs(ev[1] / ev[0] - 2508) < 1
assert f(1, 1) == 0 and (-2 * (1 - 1) - 400 * 1 * (1 - 1), 200 * (1 - 1)) == (0, 0)
X0, X1, Y0, Y1 = -1.6, 1.9, -0.7, 2.6

ALT = ("Five nested closed curves, long and thin, bent like a banana around a dashed parabola that opens upward. The "
       "inner curves lie near the right arm of the parabola, the outer ones spread over both arms and run out of the "
       "frame. A point at (1, 1) marks the minimizer at the bottom of the curved valley.")


@figure("c4-kkt-rosenbrock", size=(WIDE, 2.9), alt=ALT)
def rosenbrock(c):
    c.view(X0, X1, Y0, Y1)
    c.axes(-1.5, 1.7, -0.6, 2.3, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[1, 2],
           halo=("x-1", "x1", "0"))
    c.function(lambda x: x * x, -1.55, 1.55, color="muted", width=0.6, dash="dashed")
    for cv in LEVELS:
        c.polygon(level(cv), color="accent", width=1.0 if cv == 0.5 else 0.7)
    c.point((1, 1), label="(1, 1)", pos="right", color="ink", halo=True)
