"""G3, Chapter 9, fig:lgb-digon.

(a) The unit sphere and two meridians from the north pole, at the longitudes 0 and 70 degrees. They meet again at
the south pole and bound a lune, a region with two geodesic sides; here K = 1 > 0.
(b) The saddle z = (x^2 - y^2)/2, with K = -1/(1 + x^2 + y^2)^2 < 0, and twelve geodesics from the origin with the
initial directions at the angles k pi / 6. They spread apart, and no two of them meet again (prop:lgb-no-digon).

The method: for a graph z = f(x, y) the geodesic equations are x'' = -f_x Q / W and y'' = -f_y Q / W, with
Q = f_xx x'^2 + 2 f_xy x' y' + f_yy y'^2 and W = 1 + f_x^2 + f_y^2; here f_x = x, f_y = -y and Q = x'^2 - y'^2.
The program solves them by the classical Runge-Kutta method with 400 steps up to the parameter 1.25. It checks that
the geodesics along the axes and the diagonals are straight, that the speed |(x', y', z')| stays 1 within 1e-6,
and that at each step the distance between the ends of two neighbouring geodesics grows.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera


def ball(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def saddle(x, y):
    return np.array([x, y, (x * x - y * y) / 2])


def rate(s):
    x, y, p, q = s
    Q = p * p - q * q
    W = 1 + x * x + y * y
    return np.array([p, q, -x * Q / W, y * Q / W])


def geodesic(theta, T=1.25, n=400):
    s = np.array([0.0, 0.0, math.cos(theta), math.sin(theta)])
    h = T / n
    out = [s]
    for _ in range(n):
        k1 = rate(s)
        k2 = rate(s + h / 2 * k1)
        k3 = rate(s + h / 2 * k2)
        k4 = rate(s + h * k3)
        s = s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(s)
    return np.array(out)


THETAS = [k * math.pi / 6 for k in range(12)]
GEOS = [geodesic(t) for t in THETAS]
for g in GEOS:
    x, y, p, q = g.T
    speed = p * p + q * q + (x * p - y * q) ** 2
    assert np.abs(speed - 1).max() < 1e-6
for k in (0, 3, 6, 9):
    x, y, _, _ = GEOS[k].T
    assert np.abs(x * math.sin(THETAS[k]) - y * math.cos(THETAS[k])).max() < 1e-9
for k in range(12):
    a, b = GEOS[k][:, :2], GEOS[(k + 1) % 12][:, :2]
    d = np.linalg.norm(a - b, axis=1)
    assert np.all(np.diff(d) > 0)

E0, E70 = 0.0, math.radians(70)


def lune(u, v):
    return 1.004 * ball(E0 + u * (E70 - E0), v)


ALT = ("Two panels. Left: a sphere with two half circles from the north pole to the south pole, which bound a "
       "shaded wedge between them. Right: a saddle surface with twelve curves that start from its centre and fan "
       "out without crossing again.")


@figure("g3-lgb-digon", size=(FULL, 2.3), panels=2, share=False, view=(30, 18), alt=ALT)
def digon(a, b):
    s = Scene(a)
    s.surface(grid(ball, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 48, 24), color="muted", edge="muted",
              width=0.03, k=(0.55, 0.92))
    m = len(s.items)
    s.surface(grid(lune, 0, 1, -math.pi / 2, math.pi / 2, 8, 24), color="accent", edge="accent", width=0.02,
              k=(0.35, 0.7))
    s.items[m:] = [(d + 0.06, kind, data) for d, kind, data in s.items[m:]]
    for u in (E0, E70):
        s.curve([1.006 * ball(u, v) for v in np.linspace(-math.pi / 2, math.pi / 2, 61)], bias=0.1, color="ink",
                width=1.0)
    for p in (np.array([0, 0, 1.0]), np.array([0, 0, -1.0])):
        s.dot(p, r=0.03, bias=0.2)
    s.draw()

    b.camera = Camera(-60, 55)
    t = Scene(b)
    t.surface(grid(saddle, -1.2, 1.2, -1.2, 1.2, 24, 24), color="muted", edge="muted", width=0.04, k=(0.45, 0.9))
    for g in GEOS:
        t.curve([saddle(x, y) for x, y in g[::8, :2]], bias=0.08, color="accent", width=0.9)
    t.dot(saddle(0, 0), r=0.03, bias=0.3)
    t.draw()
