"""G8, Chapter 2, fig:lcc-horizontal.

The line bundle R^2 x R with omega = (x1 dx2 - x2 dx1)/2, so Omega = dx1 ^ dx2. The horizontal plane at e = (x, y) is
the kernel of dy + omega y: the vectors (v, -omega(v) y). Left: squares of these planes at six points of the circle
that encloses the area 1 (radius 1/sqrt(pi) = 0.5642), at the heights 0, 0.5 and 1. Right: the parallel section over
the circle, y = exp(-theta/(2 pi)), from the height 1 to the height 1/e = 0.3679.

The program checks that a Runge-Kutta solution of y' = -omega(c') y ends at exp(-1), and that the velocity of the
section lies in the horizontal planes.
"""

import math

import numpy as np

from g8lcckit import Scene, grid
from mhb.figlib import FULL, figure

R = 1 / math.sqrt(math.pi)
assert abs(R - 0.5642) < 5e-5


def patch(c, e1, e2, half, n):
    """The square c + u e1 + v e2 with |u|, |v| <= half, as a grid of n x n faces."""
    c, e1, e2 = (np.asarray(a, float) for a in (c, e1, e2))
    return grid(lambda u, v: c + u * e1 + v * e2, -half, half, -half, half, n, n)


def omega(x, v):
    return (x[0] * v[1] - x[1] * v[0]) / 2


def base(t):
    return np.array([R * math.cos(t), R * math.sin(t)])


y, n = 1.0, 400
h = 2 * math.pi / n
for i in range(n):
    f = [-omega(base(t), (base(t + 1e-5) - base(t - 1e-5)) / 2e-5) for t in (i * h, (i + 0.5) * h, (i + 1) * h)]
    k1 = f[0] * y
    k2 = f[1] * (y + h / 2 * k1)
    k3 = f[1] * (y + h / 2 * k2)
    y += h / 6 * (k1 + 2 * k2 + 2 * k3 + f[2] * (y + h * k3))
assert abs(y - math.exp(-1)) < 1e-8 and abs(y - 0.37) < 0.005


def section(t):
    return np.array([*base(t), math.exp(-t / (2 * math.pi))])


for t in (0.5, 2.0, 4.0):
    d = (section(t + 1e-5) - section(t - 1e-5)) / 2e-5
    assert abs(d[2] + omega(base(t), d[:2]) * section(t)[2]) < 1e-9
ALT = ("Two panels. On the left, a circle in a flat base and small square planes above six of its points at three "
       "heights. The planes at the height 0 are flat, and the higher ones slope down in the direction of the circle. On "
       "the right, a curve above the same circle that starts at the height 1 and goes down to the height 0.37 above "
       "the point where it began.")
VIEW = (-50, 22)


def ground(s):
    s.surface(patch((0, 0, 0), (1, 0, 0), (0, 1, 0), 0.8, 8), color="light", width=0.05, k=(0.7, 0.9))
    s.draw()
    s.curve([(*base(t), 0) for t in np.linspace(0, 2 * math.pi, 97)], color="ink", width=0.7)


@figure("g8-lcc-horizontal", size=(FULL, 2.4), panels=2, share=True, view=VIEW, alt=ALT)
def horizontal(a, b):
    s = Scene(a)
    ground(s)
    s.draw()
    for k in range(6):
        t = math.radians(VIEW[0] + 100 + 60 * k)  # no two of the points are behind each other
        x, r, u = base(t), np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])
        s.curve([(*x, z) for z in np.linspace(0, 1.15, 24)], bias=0.0, color="muted", width=0.4)
        for z in (0.0, 0.5, 1.0):
            e1 = np.array([*r, -omega(x, r) * z])
            e2 = np.array([*u, -omega(x, u) * z])
            s.surface(patch((*x, z), e1, e2, 0.11, 2), color="accent", width=0.1, k=(0.35, 0.8))
            s.dot((*x, z), r=0.013)
    s.draw()
    s = Scene(b)
    ground(s)
    s.draw()
    T = 2 * math.pi
    ts = np.linspace(0, T, 97)
    wall = np.array([[(*base(t), z * section(t)[2]) for z in np.linspace(0, 1, 5)] for t in ts])
    s.surface(wall, color="accent", edge=None, width=0.0, k=(0.7, 0.92), opacity=0.6)
    s.curve([section(t) for t in ts], bias=0.05, color="accent", width=1.4)
    s.draw()
    b.segment((R, 0, 0), (R, 0, 1.15), color="ink", width=0.8)
    b.point((R, 0, 1), "1", pos="left", size="footnotesize", r=1.6)
    b.point((R, 0, math.exp(-1)), "e^{-1}", pos="right", size="footnotesize", r=1.6)
