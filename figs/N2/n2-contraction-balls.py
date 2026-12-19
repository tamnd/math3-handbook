"""N2, Chapter 8, fig:inv-contraction-balls.

The iterates x_{k+1} = g(x_k) of the contraction g(x, y) = (sin(x + y)/2, cos(x - y)/2) from x_0 = (0, 0), with the
contraction constant L = 1/sqrt(2). Around each x_k for k = 0, ..., 4 the closed ball of radius
r_k = L^k |x_1 - x_0| / (1 - L) is drawn. The balls are nested, and each contains all the later iterates and the
fixed point p, about (0.3865, 0.4970).

The method: the program iterates g, checks that the operator norm of Dg is at most L at random points, checks that
each ball contains the next ball and the fixed point, and checks that g(p) = p.
"""

import math

import numpy as np

from mhb.figlib import figure

g = lambda p: np.array([math.sin(p[0] + p[1]) / 2, math.cos(p[0] - p[1]) / 2])
L = 1 / math.sqrt(2)
rng = np.random.default_rng(8)
for x, y in rng.uniform(-3, 3, (200, 2)):
    c, s = math.cos(x + y) / 2, math.sin(x - y) / 2
    assert np.linalg.norm(np.array([[c, c], [-s, s]]), 2) <= L + 1e-12
xs = [np.zeros(2)]
for _ in range(60):
    xs.append(g(xs[-1]))
P = xs[-1]
assert np.linalg.norm(g(P) - P) < 1e-14
d = np.linalg.norm(xs[1] - xs[0])
r = [L ** k * d / (1 - L) for k in range(5)]
for k in range(4):
    assert np.linalg.norm(xs[k + 1] - xs[k]) + r[k + 1] <= r[k] + 1e-12
for k in range(5):
    assert np.linalg.norm(P - xs[k]) <= r[k]

ALT = ("Five circles, each inside the one before, shrinking around a point near (0.39, 0.5). The centres are the "
       "points of a sequence that starts at the origin, jumps up to (0, 0.5), and then moves to the right in "
       "smaller and smaller steps toward the common point.")


@figure("n2-contraction-balls", size=(3.0, 3.0), alt=ALT)
def contraction_balls(a):
    a.view(-1.8, 1.8, -1.8, 1.8)
    a.axes(-1.8, 1.8, -1.8, 1.8, xticks=(-1, 1), yticks=(-1, 1), xticklabels=("", ""))
    for k in range(5):
        a.circle(xs[k], r[k], color="accent" if k % 2 == 0 else "ink", width=0.6)
    a.polyline(xs[:8], color="ink", width=0.6)
    a.points(xs[:5], r=1.3)
    a.label((-1, 0), "-1", pos="below right", size="footnotesize", gap=2.6)
    a.label((1, 0), "1", pos="below", size="footnotesize", gap=2.6, halo=True)
    a.point(xs[0])
    a.label(xs[0], r"\mathbf{x}_0", pos="below right", halo=True)
    a.point(xs[1], r"\mathbf{x}_1", pos="above left")
    a.point(P, r"\mathbf{p}", pos="right", color="accent")
