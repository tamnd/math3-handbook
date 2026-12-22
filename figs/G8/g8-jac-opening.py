"""G8, Chapter 5, fig:jac-opening.

The sector between two geodesics from one point with the angle EPS = 1/2. (a) On the unit sphere, with p on the left and -p on
the right. The arcs of the circles of radius r = pi k/12 are drawn. (b) The sectors of the three model planes for r <= pi, r <= 2.1
and r <= 1.9, drawn straight along the middle line: the height at r is EPS sin r, EPS r and EPS sinh r, with a line at each r = 0.25 k.

The program checks that the arc of the sphere has the length EPS sin r, and the formula sin(d/2) = sin r sin(EPS/2) for the distance
of its two ends, with d/EPS -> sin r for a small angle.
"""

import math

import numpy as np

from g8lcckit import Scene
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

EPS = 0.5
P = np.array([0.0, -1.0, 0.0])
TILT = math.radians(38)
D = np.array([math.cos(TILT), 0.0, math.sin(TILT)])
E = np.cross(P, D)


def point(r, t, s=1.0):
    """The point at the distance r from P in the direction that makes the angle t with D, on the sphere of radius s."""
    return s * (math.cos(r) * P + math.sin(r) * (math.cos(t) * D + math.sin(t) * E))


for r in (0.3, 1.0, 2.0, 3.0):
    arc = [point(r, t) for t in np.linspace(-EPS / 2, EPS / 2, 4001)]
    assert abs(sum(np.linalg.norm(b - a) for a, b in zip(arc[:-1], arc[1:])) - EPS * math.sin(r)) < 1e-6
    for eps in (EPS, 1e-4):
        d = math.acos(min(1.0, point(r, -eps / 2) @ point(r, eps / 2)))
        assert abs(math.sin(d / 2) - math.sin(r) * math.sin(eps / 2)) < 1e-7
    assert abs(2 * math.asin(math.sin(r) * math.sin(5e-5)) / 1e-4 - math.sin(r)) < 1e-8
ALT = ("On the left a sphere with two curves that leave a point on its left side, move apart and meet again at the "
       "opposite point. On the right three shapes that start at a point: a lens that closes, a triangle, and a horn that "
       "opens faster and faster.")


@figure("g8-jac-opening", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.25), share=False, view=(0, 12), alt=ALT)
def picture(a, b):
    b.camera = None
    s = Scene(a)
    ball = np.array([[point(r, t) for t in np.linspace(0, 2 * math.pi, 37)] for r in np.linspace(0, math.pi, 19)])
    s.surface(ball, color="light", width=0.05, k=(0.35, 0.95))
    wedge = np.array([[point(r, t, 1.004) for t in np.linspace(-EPS / 2, EPS / 2, 5)] for r in np.linspace(0, math.pi, 49)])
    s.surface(wedge, color="accent", edge=None, width=0.0, k=(0.5, 0.85))
    for t in (-EPS / 2, EPS / 2):
        s.curve([point(r, t, 1.006) for r in np.linspace(0, math.pi, 61)], color="accent", width=1.3, bias=0.2)
    for k in range(1, 12):
        s.curve([point(math.pi * k / 12, t, 1.006) for t in np.linspace(-EPS / 2, EPS / 2, 7)], color="ink", width=0.5, bias=0.2)
    s.draw()
    a.point(P, "p", pos="left", r=1.7)
    a.point(-P, "-p", pos="right", r=1.7)
    for y, f, R, name in ((2.05, math.sin, math.pi, "S^2"), (1.05, lambda r: r, 2.1, r"\mathbb{R}^2"), (-0.65, math.sinh, 1.9, r"\mathbb{H}^2")):
        rs = np.linspace(0, R, 61)
        up = [(r, y + EPS * f(r) / 2) for r in rs]
        down = [(r, y - EPS * f(r) / 2) for r in rs]
        b.path(up + down[::-1], color=None, closed=True, fill=tint("accent", 0.8))
        for r in np.arange(0.25, R, 0.25):
            b.path([(r, y - EPS * f(r) / 2), (r, y + EPS * f(r) / 2)], color="ink", width=0.5)
        b.path(up, color="accent", width=1.3)
        b.path(down, color="accent", width=1.3)
        b.point((0, y), r=1.5)
        b.label((0, y), name, pos="left", gap=5)
    b.arrow((0, -1.75), (math.pi, -1.75), color="muted", width=0.6)
    b.label((math.pi, -1.75), "r", pos="right", gap=2)
    for x, name in ((1, "1"), (2, "2"), (3, "3")):
        b.path([(x, -1.8), (x, -1.7)], color="muted", width=0.6)
        b.label((x, -1.78), name, pos="below", size="footnotesize", gap=2)
