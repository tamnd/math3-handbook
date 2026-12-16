"""G3, Chapter 5, fig:gmap-monkey.

The monkey saddle z = x^3 - 3xy^2 = r^3 cos(3 phi) over the disc r <= 1. At 0 all second derivatives vanish, so the
second fundamental form is 0 and the point is planar (def:gmap-point-types). Left: the surface with the three lines
through 0 on which z = 0, at the angles 30, 90 and 150 degrees, and its three valleys for the legs and the tail of
a monkey. Right: the level curves z = c in the plane, for c = +-0.1, +-0.3, +-0.6, in six sectors of alternating
sign.

The method: the program checks that the second partial derivatives vanish at 0 by central differences, and that the
Hessian at a point (r, phi) with r > 0 has the determinant -36 r^2 < 0, so that all other points are hyperbolic.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure


def h(x, y):
    return x ** 3 - 3 * x * y * y


def hess(x, y, e=1e-4):
    hxx = (h(x + e, y) - 2 * h(x, y) + h(x - e, y)) / e ** 2
    hyy = (h(x, y + e) - 2 * h(x, y) + h(x, y - e)) / e ** 2
    hxy = (h(x + e, y + e) - h(x + e, y - e) - h(x - e, y + e) + h(x - e, y - e)) / (4 * e * e)
    return np.array([[hxx, hxy], [hxy, hyy]])


assert np.abs(hess(0, 0)).max() < 1e-6
for r, ph in ((0.5, 0.3), (0.8, 2.0), (0.2, 4.0)):
    assert abs(np.linalg.det(hess(r * math.cos(ph), r * math.sin(ph))) + 36 * r * r) < 1e-4
LEVELS = [0.1, 0.3, 0.6]
ALT = ("Two panels. Left: a surface over a disc that rises in three sectors and falls in three, with three straight "
       "lines through its flat centre. Right: level curves in a disc, six families of curved arcs in six sectors "
       "around the centre, separated by three lines through the centre.")


def level(c, k):
    """The branch of r^3 cos(3 phi) = c in the sector around the angle 2 pi k / 3 (c > 0) or shifted by pi/3."""
    mid = 2 * math.pi * k / 3 + (0 if c > 0 else math.pi / 3)
    ph = mid + np.linspace(-math.pi / 6 + 1e-4, math.pi / 6 - 1e-4, 301)
    r = (abs(c) / np.cos(3 * (ph - mid))) ** (1 / 3)
    keep = r <= 1
    return list(zip((r * np.cos(ph))[keep], (r * np.sin(ph))[keep]))


@figure("g3-gmap-monkey", size=(FULL, 2.4), panels=2, ratios=(1.2, 0.8), share=False, view=(-30, 30), alt=ALT)
def monkey(a, b):
    s = Scene(a)
    pol = lambda r, t: np.array([r * math.cos(t), r * math.sin(t), h(r * math.cos(t), r * math.sin(t))])
    s.surface(grid(pol, 0.0, 1.0, 0, 2 * math.pi, 12, 72), color="accent", edge="accent", width=0.03, k=(0.3, 0.9))
    for d in (30, 90, 150):
        t = math.radians(d)
        s.curve([pol(r, t) for r in np.linspace(-1, 1, 41)], color="ink", width=0.9, bias=0.08)
    s.draw()
    b.circle((0, 0), 1, color="muted", width=0.4)
    for d in (30, 90, 150):
        t = math.radians(d)
        b.path([(-math.cos(t), -math.sin(t)), (math.cos(t), math.sin(t))], color="ink", width=0.7)
    for c in LEVELS:
        for sg in (1, -1):
            for k in range(3):
                b.path(level(sg * c, k), color="accent" if sg > 0 else "muted", width=0.6,
                       dash="solid" if sg > 0 else "dashed")
    b.label((1, 0), "+", pos="right")
    b.label((-1, 0), "-", pos="left")
