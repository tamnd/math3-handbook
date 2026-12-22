"""C8, Chapter 3, fig:varp-great-circles. Free motions on the unit sphere, computed in latitude and longitude.

With the latitude b and the longitude l the metric is db^2 + cos^2 b dl^2, and the geodesic equation is
b'' = -sin b cos b l'^2, l'' = 2 tan b b' l'. Three motions start at b = 0.35, l = 0 with speed 1 in the directions
15, 65 and -40 degrees from east, and run for the time 2.4. The program integrates them with the Runge-Kutta method
and asserts that the speed stays 1 and that each motion stays in the plane of its start and its velocity to 1e-8.
"""

import math

import numpy as np
from varpkit import rk4

from mhb.figlib import figure, style

B0, TIME, N = 0.35, 2.4, 4000


def field(z):
    b, _, db, dl = z
    return np.array([db, dl, -math.sin(b) * math.cos(b) * dl * dl, 2 * math.tan(b) * db * dl])


def pos(b, l):
    return np.array([math.cos(b) * math.cos(l), math.cos(b) * math.sin(l), math.sin(b)])


X0 = pos(B0, 0.0)
EAST, NORTH = np.array([0.0, 1.0, 0.0]), np.array([-math.sin(B0), 0.0, math.cos(B0)])
RUNS = []
for deg in (15, 65, -40):
    a = math.radians(deg)
    Z = rk4(field, (B0, 0.0, math.sin(a), math.cos(a) / math.cos(B0)), TIME, N)
    assert np.max(np.abs(Z[:, 2] ** 2 + (np.cos(Z[:, 0]) * Z[:, 3]) ** 2 - 1)) < 1e-8
    X = np.array([pos(b, l) for b, l in Z[:, :2]])
    normal = np.cross(X0, math.cos(a) * EAST + math.sin(a) * NORTH)
    assert np.max(np.abs(X @ normal)) < 1e-8
    RUNS.append(X)

# Orthographic view from the direction W, with U to the right and S up.
AZ, EL = math.radians(52), math.radians(20)
W = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
U = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
S = np.cross(W, U)


def flat(p):
    return float(p @ U), float(p @ S)


def draw(c, X, color, width):
    """The curve X, solid in front of the sphere and dashed behind it."""
    start = 0
    front = X @ W >= 0
    for k in range(1, len(X) + 1):
        if k == len(X) or front[k] != front[start]:
            piece = [flat(p) for p in X[start:k + 1]]
            if len(piece) > 1:
                c.path(piece, color=color, width=width if front[start] else style.CTRL,
                       dash="solid" if front[start] else "dashed")
            start = k


ALT = ("A sphere with thin circles of latitude and longitude. From one marked point three curves run over the sphere "
       "in different directions, each along a great circle. Dots at equal times are equally spaced on them.")


@figure("c8-varp-great-circles", size=(3.4, 3.3), alt=ALT)
def circles(c):
    c.circle((0, 0), 1.0, color="muted", width=style.CONSTR)
    ts = np.linspace(-math.pi, math.pi, 361)
    grid = [np.array([pos(b, l) for l in ts]) for b in (-math.pi / 3, -math.pi / 6, 0, math.pi / 6, math.pi / 3)]
    grid += [np.array([pos(b, l) for b in ts[90:271]]) for l in np.radians(np.arange(-180, 180, 30))]
    for X in grid:
        run = []
        for p in list(X) + [-W]:
            if p @ W >= 0:
                run.append(flat(p))
            else:
                if len(run) > 1:
                    c.path(run, color="light", width=style.GRID)
                run = []
    for X, col in zip(RUNS, ("series1", "series2", "series3")):
        draw(c, X[::10], col, style.CURVE)
        for k in range(1, 7):
            p = X[k * N // 6]
            c.point(flat(p), color=col, r=1.7, hollow=bool(p @ W < 0))
    c.point(flat(X0), color="ink", r=2.2)
