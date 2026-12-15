"""N2, Chapter 10, fig:mult-riemann-boxes.

The lower sum of f(x, y) = 2.2 - (x^2 + y^2)/4 on the square [0, 2] x [0, 2] for the partition into 4 x 4 equal
squares. On each square the smallest value of f is at the corner farthest from the origin, and the column over the
square has that height. The columns lie under the graph, and their total volume is the lower sum
L(f, P) = 5.05, against the integral 8.8 - 8/3 = 6.1333.

The method: the program computes the lower sum from the corners, checks it against the minimum of f over a grid of
21 x 21 points of each square, and checks the integral with the midpoint rule on 400 x 400 squares.
"""

import numpy as np

from mhb.figlib import figure


def f(x, y):
    return 2.2 - (x * x + y * y) / 4


N = 4
E = np.linspace(0, 2, N + 1)
H = 2 / N
LOW = {}
for i in range(N):
    for j in range(N):
        m = f(E[i + 1], E[j + 1])
        g = np.linspace(0, 1, 21)
        X, Y = np.meshgrid(E[i] + H * g, E[j] + H * g)
        assert abs(f(X, Y).min() - m) < 1e-12
        LOW[i, j] = m
LSUM = sum(LOW.values()) * H * H
assert abs(LSUM - 5.05) < 1e-12
m = (np.arange(400) + 0.5) / 200
X, Y = np.meshgrid(m, m)
EXACT = 8.8 - 8 / 3
assert abs(f(X, Y).sum() / 200 ** 2 - EXACT) < 1e-4
VIEW = (45, 24)
ALT = ("A curved surface over a square in the xy-plane, highest over the origin and falling toward the far corner. "
       "Under it stand sixteen square columns, one on each of the 4 by 4 small squares of the base. Each column is "
       "as tall as the lowest point of the surface over its square, so the columns stay under the surface.")


@figure("n2-riemann-boxes", size=(3.2, 2.6), view=VIEW, alt=ALT)
def columns(c):
    c.axes3(length=(2.6, 2.6, 2.7))
    for i in range(N):
        for j in range(N):
            x0, x1, y0, y1, z = E[i], E[i + 1], E[j], E[j + 1], LOW[i, j]
            top = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
            c.polygon3(top, k=0.75, opacity=0.9, edge="ink", width=0.3)
            for a, b in [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]:
                c.polygon3([(*a, 0), (*b, 0), (*b, z), (*a, z)], k=0.55, opacity=0.9, edge="ink", width=0.3)
    t = np.linspace(0, 2, 41)
    for s in np.linspace(0, 2, 5):
        for k in range(40):
            c.segment3((t[k], s, f(t[k], s)), (t[k + 1], s, f(t[k + 1], s)), color="ink", width=0.5)
            c.segment3((s, t[k], f(s, t[k])), (s, t[k + 1], f(s, t[k + 1])), color="ink", width=0.5)
    c.label((0.0, 2.0, f(0.0, 2.0)), "z = f(x, y)", pos="above right", size="small")
