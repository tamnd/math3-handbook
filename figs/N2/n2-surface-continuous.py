"""N2, Chapter 2, fig:top-surface-continuous.

The graph z = f(x, y) of f(x, y) = 0.4 + 0.7 exp(-1.5((x - 0.2)^2 + y^2)) over the square [-1, 1]^2, drawn as a net
of curves x = const and y = const. A small disc D around a = (0.45, -0.45) in the plane z = 0, the part of the graph
over the edge of D, and the point (a, f(a)) on the graph.

The method: the program checks the bound |f(x) - f(a)| < 0.15 on the disc of radius 0.2, by sampling, so that the
curve over the edge of D stays near the point (a, f(a)) as the text says.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x, y):
    return 0.4 + 0.7 * math.exp(-1.5 * ((x - 0.2) ** 2 + y ** 2))


A = (0.45, -0.45)
R = 0.2
FA = f(*A)
for r in np.linspace(0, R, 9):
    for t in np.linspace(0, 2 * math.pi, 73):
        assert abs(f(A[0] + r * math.cos(t), A[1] + r * math.sin(t)) - FA) < 0.15
S = np.linspace(-1, 1, 41)
GRID = np.linspace(-1, 1, 9)
RING = [(A[0] + R * math.cos(t), A[1] + R * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 73)]
ALT = ("A view in space of the x, y and z axes and a surface above the square from -1 to 1 in x and y, drawn as a "
       "net of curves; the surface has a round hill. On the floor a small circle surrounds a point a. Above it, a "
       "closed curve on the surface lies over the circle, close to the marked point of the surface above a, which a "
       "dashed vertical segment joins to a.")


@figure("n2-surface-continuous", size=(3.6, 2.6), view=(-60, 28), alt=ALT)
def surface(c):
    c.axes3((1.5, 1.5, 1.4))
    for g in GRID:
        c.path([(g, y, f(g, y)) for y in S], color="muted", width=0.5)
        c.path([(x, g, f(x, g)) for x in S], color="muted", width=0.5)
    c.path([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], color="light", width=0.4, closed=True)
    c.path([(x, y, 0) for x, y in RING], color="accent", width=1.0, fill=None)
    c.path([(x, y, f(x, y)) for x, y in RING], color="accent", width=1.2)
    c.segment((A[0], A[1], 0), (A[0], A[1], FA), color="ink", width=0.5, dash="dashed")
    c.point((A[0], A[1], 0), r"\mathbf{a}", pos="below")
    c.point((A[0], A[1], FA), color="accent")
