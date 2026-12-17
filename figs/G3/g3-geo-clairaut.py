"""G3, Chapter 8, fig:geo-clairaut.

Left: a geodesic of the surface of revolution with radius r = phi(v) = 1 + 0.35 sin(1.5 v) and height v, for
-2 <= v <= 2, from the bottom to the top, with the angle theta between the geodesic and the parallel at one point.
Right: along the geodesic, as functions of the arc length s, the radius r, the cosine of theta, and their product
r cos theta, which stays constant (thm:geo-clairaut).

The method: the program solves the geodesic equations by the Runge-Kutta method (alg:geo-integrate) and checks that
the speed stays 1 and r cos theta stays equal to its first value, to 1e-9.
"""

import math

import numpy as np

from g3kit import Scene, grid
from geokit import geodesic, revolution_symbols
from mhb.figlib import FULL, figure


def phi(v):
    return 1 + 0.35 * math.sin(1.5 * v)


def dphi(v):
    return 0.525 * math.cos(1.5 * v)


def G(v):
    return 1 + dphi(v) ** 2


def dG(v):
    return 2 * dphi(v) * (-0.7875 * math.sin(1.5 * v))


def X(u, v):
    return np.array([phi(v) * math.cos(u), phi(v) * math.sin(u), v])


GAM = revolution_symbols(phi, dphi, G, dG)
V_START, COS0 = -2.0, 0.45
y0 = [0.0, V_START, COS0 / phi(V_START), math.sqrt(1 - COS0 ** 2) / math.sqrt(G(V_START))]
ys = geodesic(GAM, y0, 8.0, 4000)
ys = ys[: np.argmax(ys[:, 1] > 2.0)]
S = np.linspace(0, 8.0, 4001)[: len(ys)]
R = np.array([phi(v) for v in ys[:, 1]])
speed = np.sqrt(R ** 2 * ys[:, 2] ** 2 + np.array([G(v) for v in ys[:, 1]]) * ys[:, 3] ** 2)
COS = R * ys[:, 2] / speed
assert np.abs(speed - 1).max() < 1e-9 and np.abs(R * COS - R[0] * COS[0]).max() < 1e-9
CONST = R[0] * COS[0]
M = len(ys) // 2
ys[:, 0] += -1.2 - ys[M, 0]        # turn the surface so that the middle of the geodesic faces the eye
ALT = ("Two panels. Left: a vase-shaped surface, wide at the bottom, narrow in the middle and wide again near the "
       "top, with one curve climbing round it; at one point the angle between the curve and the level circle is "
       "marked. Right: three graphs against arc length: the radius goes down and up, the cosine of the angle goes "
       "up and down, and their product is a level line.")
VIEW = {"view": (-65, 12), "alt": ALT}


@figure("g3-geo-clairaut", size=(FULL, 2.6), panels=2, ratios=(0.75, 1.4), share=False, **VIEW)
def clairaut(a, b):
    s = Scene(a)
    s.surface(grid(X, 0, 2 * math.pi, -2, 2, 36, 16), color="light", edge="muted", width=0.03, k=(0.15, 0.7))
    s.curve([X(u, v) for u, v in ys[::8, :2]], color="series1", width=1.1, bias=0.06)
    u, v, du, dv = ys[M]
    p = X(u, v)
    xu = np.array([-math.sin(u), math.cos(u), 0.0]) * phi(v)
    xv = np.array([dphi(v) * math.cos(u), dphi(v) * math.sin(u), 1.0])
    s.arrow(p, p + 0.6 * (du * xu + dv * xv), color="series1", width=0.9, bias=0.3)
    s.arrow(p, p + 0.6 * xu / phi(v), color="ink", width=0.7, bias=0.3)
    s.dot(p, r=0.04, bias=0.4)
    s.draw()
    a.label(p + 0.3 * (du * xu + dv * xv + xu / phi(v)), r"\theta", pos="right", size="footnotesize")
    b.camera = None
    b.axes(0, S[-1], 0, 1.45, xlabel="s", ylabel="", xticks=(), yticks=(0.5, 1.0), zero="")
    b.curve(np.c_[S, R], color="series2", width=1.0)
    b.curve(np.c_[S, COS], color="series3", width=1.0)
    b.curve(np.c_[S, R * COS], color="series1", width=1.0)
    b.label((S[-1], R[-1]), "r", pos="right", color="series2")
    k = int(np.argmax(COS))
    b.label((S[k], COS[k]), r"\cos\theta", pos="above", color="series3")
    b.label((S[-1], CONST), r"r\cos\theta", pos="right", color="series1")
