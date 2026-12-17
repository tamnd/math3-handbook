"""G3, Chapter 7, fig:egr-opening.

A rectangle of paper, 2.4 by 1.6, with a grid of lines 0.4 apart (left), rolled into a piece of a cylinder of radius
0.8 (middle) and wrapped onto a cone of half angle 30 degrees (right). The cylinder map is
(x, y) -> (r sin(x/r), y, r (1 - cos(x/r))). For the cone, the rectangle lies in the sector of the unrolled cone: a
point at distance rho from the apex and at angle phi in the sector goes to
(rho sin a cos(phi/sin a), rho sin a sin(phi/sin a), -rho cos a).

The method: the program checks that both maps keep lengths, E = G = 1 and F = 0 by central differences at sample
points, and that the rectangle fits in the sector, so that the cone map is one to one on it.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials
from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

W, H = 2.4, 1.6
RC = 0.8
ALPHA = math.radians(30)
SA = math.sin(ALPHA)
APEX = (-0.6, 0.8)


def flat(x, y):
    return np.array([x - W / 2, y - H / 2, 0.0])


def cylinder(x, y):
    t = (x - W / 2) / RC
    return np.array([RC * math.sin(t), y - H / 2, RC * (1 - math.cos(t))])


def cone(x, y):
    dx, dy = x - APEX[0], y - APEX[1]
    rho, phi = math.hypot(dx, dy), math.atan2(dy, dx)
    return np.array([rho * SA * math.cos(phi / SA), rho * SA * math.sin(phi / SA), -rho * math.cos(ALPHA)])


for f in (flat, cylinder, cone):
    for x, y in ((0.2, 0.3), (1.3, 0.9), (2.2, 1.5)):
        xu, xv = partials(f, x, y)
        assert abs(xu @ xu - 1) < 1e-8 and abs(xu @ xv) < 1e-8 and abs(xv @ xv - 1) < 1e-8
corners = [(0, 0), (W, 0), (W, H), (0, H)]
angles = [math.atan2(y - APEX[1], x - APEX[0]) for x, y in corners]
assert max(angles) - min(angles) < 2 * math.pi * SA
ALT = ("Three panels. Left: a flat rectangle with a square grid. Middle: the same rectangle rolled into part of a "
       "round cylinder, its grid lines now straight along the axis and curved around it. Right: the same rectangle "
       "wrapped onto part of a cone, its grid lines bent into spirals and arcs.")


def sheet(ax, f, color):
    s = Scene(ax)
    s.surface(grid(f, 0, W, 0, H, 12, 8), color=color, edge=color, width=0.03, k=(0.3, 0.85))
    for x in np.arange(0, W + 1e-9, 0.4):
        s.curve([f(x, y) for y in np.linspace(0, H, 17)], color="ink", width=0.5, bias=0.02)
    for y in np.arange(0, H + 1e-9, 0.4):
        s.curve([f(x, y) for x in np.linspace(0, W, 25)], color="ink", width=0.5, bias=0.02)
    s.draw()


@figure("g3-egr-opening", size=(FULL, 1.9), panels=3, share=False, view=(-58, 28), alt=ALT)
def opening(a, b, c):
    sheet(a, flat, "series1")
    sheet(b, cylinder, "series1")
    c.camera = Camera(-100, 40)
    sheet(c, cone, "series1")
