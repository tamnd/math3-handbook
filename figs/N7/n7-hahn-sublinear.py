"""N7, Chapter 4, fig:hahn-sublinear. The graph of a sublinear functional and a plane below it.

The graph of p(x, y) = sqrt(x^2 + y^2) is a cone with its tip at the origin, drawn by its level circles at the heights
0.5, 1 and 1.5 and by some of its lines through the tip. The plane z = 0.5 x + 0.3 y is the graph of a linear F with
F <= p, since |0.5 x + 0.3 y| <= sqrt(0.34) p(x, y). The program checks this bound on a grid, and that the plane meets
the cone only at the tip.
"""

import math

import numpy as np

from mhb.figlib import figure

A, B = 0.5, 0.3
R = 1.5


def p(x, y):
    return math.hypot(x, y)


def f(x, y):
    return A * x + B * y


K = math.sqrt(A * A + B * B)
for i in range(-30, 31):
    for j in range(-30, 31):
        x, y = i / 20, j / 20
        assert f(x, y) <= K * p(x, y) + 1e-15
        if (i, j) != (0, 0):
            assert p(x, y) - f(x, y) >= (1 - K) * p(x, y) - 1e-15 > 0

S = 1.25
PLANE = [np.array([x, y, f(x, y)]) for x, y in ((-S, -S), (S, -S), (S, S), (-S, S))]

ALT = ("A cone in space with its tip at the origin, opening upward, drawn by three horizontal circles and eight lines "
       "from the tip. A tilted square patch of a plane passes through the tip. The plane stays below the cone, and "
       "touches it only at the tip.")


@figure("n7-hahn-sublinear", size=(2.8, 2.5), view=(235, 18), alt=ALT)
def sublinear(c):
    c.polygon3(PLANE, fill="series2", k=0.8, opacity=0.65, edge="series2")
    for h in (0.5, 1.0, R):
        pts = [np.array([h * math.cos(t), h * math.sin(t), h]) for t in np.linspace(0, 2 * math.pi, 73)]
        for u, v in zip(pts, pts[1:]):
            c.segment3(u, v, color="series1", width=0.8)
    for k in range(8):
        t = 2 * math.pi * k / 8
        c.segment3(np.zeros(3), np.array([R * math.cos(t), R * math.sin(t), R]), color="series1", width=0.5)
    c.point(np.zeros(3), r=1.4)
    c.label(np.zeros(3), "0", pos="below", size="footnotesize", gap=3)
    c.label(np.array([R * math.cos(1.2), R * math.sin(1.2), R]), "z = p(x, y)", pos="above", size="footnotesize", color="series1", gap=3)
    c.label(PLANE[1], "z = F(x, y)", pos="right", size="footnotesize", color="series2", gap=3)
