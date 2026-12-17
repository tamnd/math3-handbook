"""N4, Chapter 9, fig:lzn-graph-transform. Flowing a graph backward onto the stable manifold.

For x' = -x, y' = y + x^2 the backward flow over time T carries the graph y = -c x^2/3 to the graph
y = -(x^2/3)(1 - (1 - c) e^{-3T}). Starting from the axis Gamma_0: y = 0, the k-th image is
Gamma_k: y = -(x^2/3)(1 - e^{-3kT}). With T = 0.3 the factors are 0, 0.593, 0.835, 0.933, 0.973, and the graphs
tend to the stable manifold y = -x^2/3 (accent). The program flows points of Gamma_0 backward with the Runge-Kutta
method and compares with the formula.
"""

import math

import numpy as np
from n4kit import frame, pieces, rk4

from mhb.figlib import FULL, figure, style

T = 0.3
K = 4
BOX = (-2.0, 2.0, -1.4, 0.3)
FAC = [1 - math.exp(-3 * k * T) for k in range(K + 1)]
assert [round(v, 3) for v in FAC] == [0.0, 0.593, 0.835, 0.933, 0.973]


def back(t, z):
    return [z[0], -(z[1] + z[0] ** 2)]


for xi in (-0.4, 0.1, 0.3):
    ts, xs = rk4(back, np.array([xi, 0.0]), 0.0, K * T, 400)
    for k in range(K + 1):
        x, y = xs[100 * k]
        assert abs(y + x * x / 3 * FAC[k]) < 1e-9, (xi, k)

XS = np.linspace(-2.2, 2.2, 441)


def graph(c):
    return [(float(x), float(-c * x * x / 3)) for x in XS]


ALT = ("A horizontal axis from -2 to 2. The black axis is the first of five curves through the origin; the other "
       "four are muted and open downward, each lower than the one before. The first three are marked Gamma 0 to Gamma 2. "
       "An accent parabola marked W s lies just below the last of them.")
H_IN = 1.7


@figure("n4-lzn-graph-transform", size=(FULL * 0.62, H_IN), aspect="auto", alt=ALT)
def graph_transform(c):
    frame(c, *BOX)
    for k, v in enumerate(FAC):
        for q in pieces(graph(v), BOX):
            c.path(q, color="ink" if k == 0 else "muted", width=style.VECTOR)
    for q in pieces(graph(1.0), BOX):
        c.path(q, color="accent", width=style.CTRL)
    for k in (0, 1, 2):
        x = 2.0 if k else 1.6
        y = -FAC[k] * x * x / 3
        c.label((x, y), rf"\Gamma_{k}", pos="right" if k else "above", color="muted", size="footnotesize")
    c.label((-1.9, -1.9 ** 2 / 3 * 1.0), r"W^s", pos="left", color="accent", size="footnotesize")
    c.point((0.0, 0.0), hollow=True, r=2.0)
