"""G16, Chapter 2, fig:darb-moser-flow. Moser's method on the torus for the density 1 + (1/2) cos 2 pi x.

(a) The field X_1 at the time 1 and the standard grid. (b) The image of the grid under psi, which solves
x + sin(2 pi x)/(4 pi) = X by Newton's method. The program asserts that the flow of the field X_t, computed with
Runge-Kutta steps, ends at psi(X), and that each strip has the area 1/8 for the form at the time 1.
"""

import math

import numpy as np

from mhb.figlib import figure, style


def f(t, x):
    return 1 + 0.5 * t * np.cos(2 * math.pi * x)


def X(t, x):
    return -np.sin(2 * math.pi * x) / (4 * math.pi * f(t, x))


def xi(x):
    return x + np.sin(2 * math.pi * x) / (4 * math.pi)


def psi(v):
    x = np.array(v, float)
    for _ in range(60):
        x = x - (xi(x) - v) / f(1, x)
    return x


V = np.arange(9) / 8
x = V.copy()
n = 400
for k in range(n):
    t, h = k / n, 1 / n
    a = X(t, x)
    b = X(t + h / 2, x + h * a / 2)
    c = X(t + h / 2, x + h * b / 2)
    d = X(t + h, x + h * c)
    x = x + h * (a + 2 * b + 2 * c + d) / 6
W = psi(V)
assert np.allclose(x, W, atol=1e-9) and np.allclose(np.diff(xi(W)), 1 / 8, atol=1e-12)
assert np.argmin(np.diff(W)) in (0, 7) and np.argmax(np.diff(W)) in (3, 4)

ALT = ("Two squares with vertical and horizontal grid lines. In the left one the lines are evenly spaced, and "
       "horizontal arrows point to the left in the left half and to the right in the right half. In the right one the "
       "vertical strips are narrow at the left and right edges and wide in the middle.")


@figure("g16-darb-moser-flow", size=(5.0, 2.55), panels=2, alt=ALT)
def flow(a, b):
    for c, grid in ((a, V), (b, W)):
        c.view(-0.1, 1.1, -0.14, 1.06)
        c.region([(grid[0], 0), (grid[1], 0), (grid[1], 1), (grid[0], 1)], color="series1", k=0.75)
        c.region([(grid[3], 0), (grid[4], 0), (grid[4], 1), (grid[3], 1)], color="series1", k=0.75)
        for v in grid[1:-1]:
            c.segment((v, 0), (v, 1), color="series1", width=0.9)
        for y in V[1:-1]:
            c.segment((0, y), (1, y), color="light", width=0.7)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR)
        for v, s in ((0, "0"), (0.5, r"\frac12"), (1, "1")):
            c.label((v, 0), s, pos="below", size="footnotesize")
    for y in (1 / 16 + np.arange(8) / 8)[1::2]:
        for u in (np.arange(16) + 0.5) / 16:
            v = float(X(1, u))
            if abs(v) > 0.02:
                a.arrow((u - v / 2.6, y), (u + v / 2.6, y), color="series2", width=1.0)
    a.caption = "the standard grid and the field $X_1$"
    b.caption = r"the image of the grid under $\psi$"
