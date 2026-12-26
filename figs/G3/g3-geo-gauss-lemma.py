"""G3, Chapter 8, fig:geo-gauss-lemma.

Geodesic polar coordinates on the saddle z = 0.4 (x^2 - y^2) about the origin p: sixteen radial geodesics of length
1.5 and the geodesic circles of radius 0.5, 1.0 and 1.5. They cross at right angles (thm:geo-gauss-lemma), though the
circles are not round in space.

The method: the program finds each radial geodesic by the Runge-Kutta method (alg:geo-integrate) with the symbols
of the graph. At sixteen points of each circle it checks that the velocity of the radial geodesic and the derivative
of the circle in theta (by central differences) have an inner product below 1e-6 times their lengths.
"""

import math

import numpy as np

from g3kit import Scene, grid
from geokit import geodesic, graph_symbols
from mhb.figlib import FULL, figure

K = 0.4
GAM = graph_symbols(lambda u, v: 2 * K * u, lambda u, v: -2 * K * v, lambda u, v: 2 * K, lambda u, v: 0.0,
                    lambda u, v: -2 * K)


def X(u, v):
    return np.array([u, v, K * (u * u - v * v)])


def ray(theta, rho, n=300):
    return geodesic(GAM, [0.0, 0.0, math.cos(theta), math.sin(theta)], rho, n)


RHO = (0.5, 1.0, 1.5)
RAYS = [ray(2 * math.pi * k / 16, 1.5) for k in range(16)]
CIRCLES = []
for rho in RHO:
    CIRCLES.append([X(*ray(t, rho)[-1][:2]) for t in np.linspace(0, 2 * math.pi, 97)])
    for k in range(16):
        t, d = 2 * math.pi * k / 16, 1e-5
        y = ray(t, rho)[-1]
        u, v, du, dv = y
        xr = np.array([du, dv, 2 * K * (u * du - v * dv)])
        xt = (X(*ray(t + d, rho)[-1][:2]) - X(*ray(t - d, rho)[-1][:2])) / (2 * d)
        assert abs(xr @ xt) < 1e-6 * np.linalg.norm(xr) * np.linalg.norm(xt)
ALT = ("A saddle-shaped surface with a point at its centre. Sixteen curves run out from the point, and three closed "
       "curves around it cross them; the closed curves rise and fall with the saddle, and every crossing is at a "
       "right angle.")


@figure("g3-geo-gauss-lemma", size=(FULL * 0.75, 2.6), view=(-55, 30), alt=ALT)
def gauss_lemma(a):
    s = Scene(a)
    s.surface(grid(X, -1.6, 1.6, -1.6, 1.6, 24, 24), color="light", edge="muted", width=0.03, k=(0.15, 0.7))
    for ys in RAYS:
        s.curve([X(u, v) for u, v in ys[::10, :2]], color="series1", width=0.8, bias=0.15)
    for pts in CIRCLES:
        s.curve(pts, color="series2", width=1.0, bias=0.15)
    s.dot(X(0, 0), r=0.04, bias=0.3)
    s.draw()
    a.label(X(0, 0), r"\mathbf{p}", pos="above", halo=True)
