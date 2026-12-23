"""N11, Chapter 9, fig:edg-sharp. The solution r^(1/2) cos(theta) and its matrix, for a_0 = 1 and a_1 = 4.

A has the eigenvalue 4 along the ray and 1 across it. The program checks div(A grad u) = 0 by difference quotients.
"""

import math

from mhb.figlib import FULL, figure


def flux(x, y, h=1e-4):
    """A grad u at (x, y)."""
    def u(a, b):
        return math.hypot(a, b) ** -0.5 * a
    r = math.hypot(x, y)
    p, q = (u(x + h, y) - u(x - h, y)) / (2 * h), (u(x, y + h) - u(x, y - h)) / (2 * h)
    ray = (p * x + q * y) / r
    return p + 3 * ray * x / r, q + 3 * ray * y / r


for X, Y in ((0.5, 0.2), (-0.3, 0.6), (0.1, -0.7)):
    D = 1e-3
    DIV = (flux(X + D, Y)[0] - flux(X - D, Y)[0] + flux(X, Y + D)[1] - flux(X, Y - D)[1]) / (2 * D)
    assert abs(DIV) < 1e-4

ALT = ("Two discs. (a) Level lines of the solution: the vertical diameter, and on each side curves from the circle "
       "that bend toward the center and go back to the circle. Many of them come close to the center. (b) Long thin "
       "ellipses on three circles around the center. All point to the center.")


@figure("n11-edg-sharp", size=(FULL * 0.9, 2.6), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    circle = [(math.cos(math.pi * i / 90), math.sin(math.pi * i / 90)) for i in range(180)]
    for c in (one, two):
        c.view(-1.06, 1.06, -1.06, 1.06)
        c.polygon(circle, color="ink", width=1)
    one.segment((0, -1), (0, 1), color="accent", width=0.9)
    for k in range(1, 10):
        v = k / 10
        top = math.acos(v)
        half = [(v / math.cos(t)) ** 2 for t in (top * i / 60 for i in range(-60, 61))]
        for s in (1, -1):
            one.path([(s * r * math.cos(top * i / 60), r * math.sin(top * i / 60))
                      for i, r in zip(range(-60, 61), half)], color="accent", width=0.9)
    rho = 0.027
    for r, m in ((0.22, 6), (0.52, 14), (0.82, 22)):
        for j in range(m):
            t = 2 * math.pi * j / m
            a, b = math.cos(t), math.sin(t)
            two.polygon([(r * a + 4 * rho * p * a - rho * q * b, r * b + 4 * rho * p * b + rho * q * a)
                         for p, q in circle[::5]], fill="light", color="accent", width=0.7)
    two.point((0, 0), color="ink", r=1.4)
