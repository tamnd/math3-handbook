"""G26, Chapter 1, fig:cvxh-separation. The nearest point, and two closed convex sets that cannot be separated strictly.

Left: the closed set C bounded by the ellipse x^2/2.56 + y^2 = 1, the point x = (2.4, 1.5) outside, and its nearest
point p in C. The vector x - p is normal to the ellipse at p. The line through p at right angles to x - p supports C,
and the parallel line through the midpoint of p and x separates x from C strictly. Right: the sets {x > 0, xy >= 1}
and {y <= 0}. They are closed, convex and disjoint, and their distance is 0. The only line that separates them is
y = 0. The program finds p by a fine search and checks the normal condition.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

A, B = 1.6, 1.0
X0 = (2.4, 1.5)
T = np.linspace(0, 2 * math.pi, 200001)
EX, EY = A * np.cos(T), B * np.sin(T)
k = int(np.argmin((EX - X0[0]) ** 2 + (EY - X0[1]) ** 2))
P = (float(EX[k]), float(EY[k]))
N = (X0[0] - P[0], X0[1] - P[1])
G = (P[0] / A ** 2, P[1] / B ** 2)
assert abs(N[0] * G[1] - N[1] * G[0]) < 1e-4 and N[0] * G[0] + N[1] * G[1] > 0
M = ((X0[0] + P[0]) / 2, (X0[1] + P[1]) / 2)
D = (-N[1], N[0])
assert all(N[0] * (x - P[0]) + N[1] * (y - P[1]) <= 1e-9 for x, y in zip(EX[::100], EY[::100]))
ELL = [(A * math.cos(t), B * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)]
HYP = [(x, 1 / x) for x in np.linspace(0.26, 4.3, 130)]

ALT = ("Two pictures. Left: a shaded ellipse, a point x outside it, the nearest point p on its edge and the segment "
       "from p to x. Two parallel lines cross this segment at right angles, one through p, which touches the ellipse, "
       "and one through the midpoint of the segment. Right: the region above the branch of the hyperbola y = 1/x for "
       "positive x, and the half-plane below the horizontal axis. The two regions come closer and closer far to the "
       "right but never meet.")


def through(c, p, d, s):
    c.segment((p[0] - s * d[0], p[1] - s * d[1]), (p[0] + s * d[0], p[1] + s * d[1]), color="muted", width=0.7)


@figure("g26-cvxh-separation", size=(FULL * 0.85, 2.1), panels=2, alt=ALT)
def separation(a, b):
    a.view(-2.0, 3.3, -1.5, 2.4)
    a.region(ELL, color="series1", edge="ink")
    a.label((-0.3, -0.1), "C", pos="center", math=True)
    through(a, P, D, 1.05)
    through(a, M, D, 1.05)
    a.segment(P, X0, color="ink", width=0.7, dash="dashed")
    a.point(P, "p", pos="below left")
    a.point(X0, "x", pos="right")
    b.view(-0.6, 4.4, -1.4, 3.6)
    b.region(HYP + [(4.3, 3.85), (0.26, 3.85)], color="series1", edge=None)
    b.curve(HYP, color="ink", width=0.9)
    b.region([(-0.5, 0), (4.3, 0), (4.3, -1.3), (-0.5, -1.3)], color="series2", edge=None)
    b.segment((-0.5, 0), (4.3, 0), color="ink", width=0.9)
    b.label((1.7, 2.2), r"xy \ge 1", pos="center", size="footnotesize")
    b.label((1.9, -0.7), r"y \le 0", pos="center", size="footnotesize")
