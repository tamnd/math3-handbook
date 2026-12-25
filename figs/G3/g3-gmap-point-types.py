"""G3, Chapter 5, fig:gmap-point-types.

The torus x(u, v) = ((A + R cos v) cos u, (A + R cos v) sin u, R sin v) with A = 2 and R = 0.8, shaded by the kind of
its points (def:gmap-point-types). With the outward normal the principal curvatures are -cos(v)/(A + R cos v) along
the parallels and -1/R along the meridians, so their product cos(v) / (R (A + R cos v)) is positive on the outer
half (elliptic, dark), negative on the inner half (hyperbolic, light) and 0 on the top and bottom circles
v = +-pi/2 (parabolic, thick lines). No point is planar.

The method: the program computes the second fundamental form by central differences at sample points and checks the
sign of eg - f^2 against the sign of cos v.
"""

import math

import numpy as np

from g3kit import Scene, grid, partials, unit_normal
from mhb.figlib import FULL, figure

A, R = 2.0, 0.8


def torus(u, v):
    return np.array([(A + R * math.cos(v)) * math.cos(u), (A + R * math.cos(v)) * math.sin(u), R * math.sin(v)])


def second(u, v, h=1e-4):
    n = unit_normal(torus, u, v)
    c = torus(u, v)
    xuu = (torus(u + h, v) - 2 * c + torus(u - h, v)) / h ** 2
    xvv = (torus(u, v + h) - 2 * c + torus(u, v - h)) / h ** 2
    xuv = (torus(u + h, v + h) - torus(u + h, v - h) - torus(u - h, v + h) + torus(u - h, v - h)) / (4 * h * h)
    return n @ xuu, n @ xuv, n @ xvv


for v in np.linspace(-3, 3, 13):
    e, f, g = second(0.7, v)
    assert np.sign(round(e * g - f * f, 6)) == np.sign(round(math.cos(v), 6))
    assert abs(e + math.cos(v) * (A + R * math.cos(v))) < 1e-6 and abs(g + R) < 1e-6
assert unit_normal(torus, 0.3, 0.0) @ np.array([math.cos(0.3), math.sin(0.3), 0]) > 0.99
ALT = ("A torus seen from above at an angle. Its outer half, away from the hole, is dark; its inner half, around the "
       "hole, is light. A thick circle runs around the top of the torus where the two halves meet; the matching "
       "circle at the bottom is hidden.")


@figure("g3-gmap-point-types", size=(FULL * 0.7, 2.2), view=(-60, 35), alt=ALT)
def types(ax):
    s = Scene(ax)
    s.surface(grid(torus, 0, 2 * math.pi, -math.pi / 2, math.pi / 2, 72, 18), color="accent", edge="accent",
              width=0.03, k=(0.1, 0.5))
    s.surface(grid(torus, 0, 2 * math.pi, math.pi / 2, 3 * math.pi / 2, 72, 18), color="accent", edge="accent",
              width=0.03, k=(0.6, 0.95))
    for v in (math.pi / 2, -math.pi / 2):
        s.curve([torus(u, v) for u in np.linspace(0, 2 * math.pi, 145)], color="ink", width=1.2, bias=0.2)
    s.draw()
