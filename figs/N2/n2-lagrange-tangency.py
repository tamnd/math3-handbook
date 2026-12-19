"""N2, Chapter 9, fig:lag-tangency.

The circle x^2 + y^2 = 2 and the level curves xy = c of f(x, y) = xy for c = -1, -1/2, 1/2 and 1. The curves with
c = 1/2 and c = -1/2 cross the circle; the curves with c = 1 and c = -1 touch it at the four points (1, 1), (-1, -1),
(-1, 1) and (1, -1), where f has its largest and smallest values on the circle.

The method: each level curve is the graph y = c/x; the program checks the points, checks that the largest and
smallest values of xy at 3600 points of the circle are 1 and -1, that at (1, 1) the normals (y, x) of the level
curve and (2x, 2y) of the circle are parallel, and that xy = 1/2 meets the circle at four points.
"""

import math

import numpy as np

from mhb.figlib import figure


def cross2(u, v):
    return u[0] * v[1] - u[1] * v[0]

R = math.sqrt(2)
W = 2.2
T = np.linspace(0, 2 * math.pi, 3601)
V = [R * math.cos(t) * R * math.sin(t) for t in T]
assert abs(max(V) - 1) < 1e-9 and abs(min(V) + 1) < 1e-9
assert abs(cross2([1.0, 1.0], [2.0, 2.0])) < 1e-12
# xy = 1/2 and x^2 + y^2 = 2 give x^4 - 2x^2 + 1/4 = 0, four real roots
r = np.roots([1, 0, -2, 0, 0.25])
assert all(abs(z.imag) < 1e-12 for z in r) and len(r) == 4


def branches(cv):
    out = []
    for s in (1, -1):
        xs = np.linspace(abs(cv) / W, W, 120) * s
        pts = [(x, cv / x) for x in xs]
        assert all(abs(x * y - cv) < 1e-12 for x, y in pts)
        out.append(pts)
    return out


ALT = ("Axes x and y from -2.2 to 2.2 with a circle of radius 1.41 around the origin. Four hyperbola branches xy = 1 "
       "and xy = -1 touch the circle at the points (1, 1), (-1, -1), (-1, 1) and (1, -1), which are marked. The "
       "branches xy = 1/2 and xy = -1/2 lie closer to the axes and cross the circle.")


@figure("n2-lagrange-tangency", size=(2.6, 2.6), alt=ALT)
def tangency(c):
    c.view(-W - 0.1, W + 0.1, -W - 0.1, W + 0.1)
    c.arrow((-W, 0), (W, 0), color="muted", width=0.5)
    c.arrow((0, -W), (0, W), color="muted", width=0.5)
    c.label((W, 0), "x", pos="below left")
    c.label((0, W), "y", pos="below left")
    for cv in (0.5, -0.5):
        for b in branches(cv):
            c.path(b, color="muted", width=0.8, dash="dashed")
    for cv in (1, -1):
        for b in branches(cv):
            c.path(b, color="accent", width=1.0)
    c.circle((0, 0), R, color="ink", width=1.2)
    for p in [(1, 1), (-1, -1)]:
        c.point(p, color="accent")
    for p in [(-1, 1), (1, -1)]:
        c.point(p, color="ink")
    c.label((1.45, 1 / 1.45), "1", pos="above right", color="accent", size="small")
    c.label((math.sqrt(0.5), math.sqrt(0.5)), r"\tfrac12", pos="below left", color="muted", size="small")
    c.label((1.45, -1 / 1.45), "-1", pos="below right", size="small")
    c.label((1, 1), "(1, 1)", pos="above right", size="small")
