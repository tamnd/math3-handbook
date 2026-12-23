"""G8, Chapter 12, fig:boch-killing.

Flow lines of Killing fields. (a) The rotation of the unit sphere around the z-axis, with the zeros at the poles. (b) The rotation of
the torus with the radii 2 and 0.85 around its axis. The length of the field is the distance from the axis, from 1.15 to 2.85. (c) The
field (1, 2) on the flat torus R^2/Z^2. The arrows have lengths proportional to the fields in (a) and (b) and equal lengths in (c).

The program checks that the lengths have the ratio of the distances from the axis.
"""

import math

import numpy as np

from g8bochkit import on_surface
from g8lcckit import Scene, grid, sphere
from mhb.figlib import FULL, figure

A, B = 2.0, 0.85


def torus(u, v):
    r = A + B * math.cos(v)
    return np.array([r * math.cos(u), r * math.sin(u), B * math.sin(v)])


def orbit(p, t):
    c, s = math.cos(t), math.sin(t)
    return np.array([c * p[0] - s * p[1], s * p[0] + c * p[1], p[2]])


def speed(p):
    return np.linalg.norm(orbit(p, 1e-5) - orbit(p, -1e-5)) / 2e-5


assert abs(speed(torus(0.3, 0)) - 2.85) < 1e-6 and abs(speed(torus(0.3, math.pi)) - 1.15) < 1e-6
assert abs(speed(sphere(0.5, 1.0)) - math.sin(0.5)) < 1e-6
ALT = ("Three panels. A sphere with circles of latitude and arrows along them, longest at the equator. A torus with circles around its axis "
       "and arrows along them, longest on the outside. A square with parallel lines and equal arrows.")


def torus_normal(p):
    h = math.hypot(p[0], p[1])
    return np.array([(1 - A / h) * p[0], (1 - A / h) * p[1], p[2]])


def flow(s, p, size, front, normal, bias=None):
    """The visible part of the circle through p, with an arrow at the angle front when this point is visible."""
    on_surface(s, [orbit(p, t) for t in np.linspace(0, 2 * math.pi, 145)], normal, bias, color="accent", width=0.9)
    t0 = front - math.atan2(p[1], p[0])
    x = orbit(p, t0)
    v = (orbit(p, t0 + 1e-5) - orbit(p, t0 - 1e-5)) / 2e-5
    if normal(x) @ s.cam.eye > 0:
        s.arrow(x - size / 2 * v, x + size / 2 * v, bias=200, color="ink", width=1.0)


@figure("g8-boch-killing", size=(FULL, 1.9), panels=3, ratios=(0.85, 1.35, 0.8), share=False, view=(0, 32), alt=ALT)
def picture(a, b, c):
    s = Scene(a)
    s.surface(grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.45, 0.9))
    for k in range(1, 6):
        flow(s, sphere(k * math.pi / 6, 0), 0.55, 0.0, lambda q: q)
    s.dot((0, 0, 1), r=0.04, bias=200)
    s.draw()
    s = Scene(b)
    s.surface(grid(torus, 0, 2 * math.pi, 0, 2 * math.pi, 60, 20), color="light", width=0.05, k=(0.35, 0.9))
    for k in range(6):
        flow(s, torus(0, (k + 0.5) * math.pi / 3), 0.5, 0.0, torus_normal, 0.3)
    s.draw()
    c.camera = None
    for k in range(1, 12):
        h = k / 4
        ends = [(x, 2 * x - 2 + h) for x in (0, 1) if 0 <= 2 * x - 2 + h <= 1] + [((y + 2 - h) / 2, y) for y in (0, 1) if 0 < y + 2 - h < 2]
        c.path(ends[:2], color="accent", width=0.9)
        if k % 2 == 1:
            m = (np.array(ends[0]) + np.array(ends[1])) / 2
            e = np.array([1, 2]) / math.sqrt(5)
            if np.linalg.norm(np.array(ends[0]) - np.array(ends[1])) > 0.4:
                c.arrow(m - 0.12 * e, m + 0.12 * e, color="ink", width=1.0)
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=0.8)
