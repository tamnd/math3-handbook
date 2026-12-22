"""G8, Chapter 3, fig:rgeo-normal.

Normal coordinates of the unit sphere: exp_p(x) = cos|x| p + (sin|x|/|x|)(x^1 e_1 + x^2 e_2). (a) The grid lines
x^1, x^2 = -1.2, -0.8, ..., 1.2 on the sphere. (b) The same grid in the plane, with the unit vectors of the metric
at the nine points with x^1, x^2 in {-1.2, 0, 1.2}, at the scale 0.25. The corners of the grid have the distance
1.7 > pi/2 from p. They lie just behind the edge of the sphere, and only the visible parts of the lines are drawn.

At the distance r the metric is dr^2 + sin(r)^2 dtheta^2. The Euclidean unit vector orthogonal to the radius has the
length sin(r)/r. So the unit vectors form an ellipse with the half axes 1 (along the radius) and r/sin r. For r =
1.2 this is 1.2875. The program checks this with a difference quotient of exp_p.
"""

import math

import numpy as np

from g8lcckit import Scene, grid, sphere
from g8rgeokit import parts
from mhb.figlib import FULL, figure


def unit(v):
    return v / np.linalg.norm(v)


def exp(p, e1, e2, x):
    r = math.hypot(*x)
    return p if r < 1e-12 else math.cos(r) * p + math.sin(r) / r * (x[0] * e1 + x[1] * e2)


def in_ball(x):
    return np.sum(x * x, axis=1) < 1 - 1e-9


E3 = np.eye(3)
D = [(exp(E3[2], E3[0], E3[1], (1.2, s)) - E3[2]) / 1 for s in (-1e-5, 1e-5)]
assert abs(np.linalg.norm(D[1] - D[0]) / 2e-5 - math.sin(1.2) / 1.2) < 1e-8
assert round(1.2 / math.sin(1.2), 2) == 1.29
LINES = np.linspace(-1.2, 1.2, 7)
ALT = ("On the left a sphere with a net of curves around a point p. The net is nearly square at p and gets narrower "
       "away from p. On the right the square net in the plane with nine closed curves: a circle at p and ellipses at "
       "the other points, longer across the direction to p.")


@figure("g8-rgeo-normal", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.0), share=False, view=(30, 25), alt=ALT)
def picture(a, b):
    s = Scene(a)
    c = s.cam
    p = unit(c.eye + 0.12 * c.up - 0.12 * c.right)
    e2 = unit(c.up - (c.up @ p) * p)
    e1 = np.cross(e2, p)
    s.surface(grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.35, 0.95))
    s.draw()
    a.path([math.cos(t) * c.right + math.sin(t) * c.up for t in np.linspace(0, 2 * math.pi, 181)[:-1]], closed=True,
           color="muted", width=0.6)  # the edge of the sphere
    ts = np.linspace(-1.2, 1.2, 97)
    for x in sorted(LINES, key=lambda x: -abs(x)):
        main = abs(x) < 1e-9
        st = dict(color="accent" if main else "ink", width=1.2 if main else 0.6)
        for line in ([(x, t) for t in ts], [(t, x) for t in ts]):
            for seen, piece in parts(c, [exp(p, e1, e2, y) for y in line], in_ball):
                if seen:
                    a.path(piece, **st)
    a.point(p, "p", pos="above right", r=1.6)
    b.camera = None
    for x in LINES:
        main = abs(x) < 1e-9
        st = dict(color="accent" if main else "muted", width=1.2 if main else 0.5)
        b.path([(x, -1.2), (x, 1.2)], **st)
        b.path([(-1.2, x), (1.2, x)], **st)
    for x in (-1.2, 0.0, 1.2):
        for y in (-1.2, 0.0, 1.2):
            r = math.hypot(x, y)
            k = 1.0 if r < 1e-9 else r / math.sin(r)
            u = (1.0, 0.0) if r < 1e-9 else (x / r, y / r)
            b.path([(x + 0.25 * (math.cos(t) * u[0] - k * math.sin(t) * u[1]),
                     y + 0.25 * (math.cos(t) * u[1] + k * math.sin(t) * u[0]))
                    for t in np.linspace(0, 2 * math.pi, 65)[:-1]], closed=True, color="ink", width=0.9)
            b.point((x, y), r=1.1)
    b.label((1.6, 0), "x^1", pos="right")
    b.label((0, 1.52), "x^2", pos="above")
