"""A2, Chapter 6, fig:jor-degenerate-node. Solutions of x' = J_2(-1) x.

By thm:jor-exp-block, x_1(t) = e^{-t} (a + t b) and x_2(t) = e^{-t} b for x(0) = (a, b). The method: the program
starts solutions at points of the square of side 4 around the origin, follows them for t in [-1.5, 8] with the
closed formula, keeps the part inside the window, and checks the formula against a Runge-Kutta step of the system.
"""

import numpy as np

from mhb.figlib import WIDE, figure

LAM = -1.0
W = 2.0


def sol(a, b, t):
    return np.exp(LAM * t) * (a + t * b), np.exp(LAM * t) * b


def rk4(x, h):
    f = lambda v: np.array([LAM * v[0] + v[1], LAM * v[1]])
    k1 = f(x); k2 = f(x + h / 2 * k1); k3 = f(x + h / 2 * k2); k4 = f(x + h * k3)
    return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


x = np.array([0.5, 1.5])
for _ in range(100):
    x = rk4(x, 0.01)
assert np.allclose(x, sol(0.5, 1.5, 1.0), atol=1e-8)

STARTS = [(a, b) for b in (-1.8, -0.9, 0.9, 1.8) for a in (-1.8, 0.0, 1.8)]

ALT = ("A phase portrait in the plane. The horizontal axis is drawn heavy: it is the one line of eigenvectors. "
       "Twelve curves start near the edges and come in to the origin. Each curve turns as it comes in and meets the "
       "origin tangent to the horizontal axis. Arrows show the direction of time.")


@figure("a2-jor-degenerate-node", size=(WIDE, 2.9), alt=ALT)
def degenerate_node(c):
    c.view(-W, W, -W, W)
    c.axes(-W, W, -W, W, xlabel="x_1", ylabel="x_2", xticks=(), yticks=(), over=0.15, zero="")
    c.segment((-W, 0), (W, 0), color="accent", width=1.4)
    t = np.linspace(-1.5, 8, 600)
    for a, b in STARTS:
        x1, x2 = sol(a, b, t)
        keep = (np.abs(x1) <= W) & (np.abs(x2) <= W)
        pts = np.column_stack([x1[keep], x2[keep]])
        if len(pts) < 2:
            continue
        c.curve(pts, color="ink", width=0.7)
        i = len(pts) // 3
        c.arrow(pts[i], pts[i + 2], color="ink", width=0.7)
    for s in (-1, 1):
        c.arrow((s * 1.7, 0), (s * 1.2, 0), color="accent", width=1.4)
