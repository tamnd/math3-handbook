"""G8, Chapter 11, fig:rsym-duality.

Left: the unit sphere with the point o at its top. Right: the sheet x_0 = sqrt(1 + x_1^2 + x_2^2) with o at its lowest
point, up to the distance 1.5 from o. The two panels have one scale. In each one eight geodesics exp(tX) o with a dot after
each 0.5 units of length, and the circles of the points at these distances from o.

The program computes exp(tX) with the series for the elements of the two Lie algebras and compares it with
(cos t, v sin t) and (cosh t, v sinh t).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from rmetkit import Scene, grid


def expm(X):
    out, term = np.eye(3), np.eye(3)
    for k in range(1, 40):
        term = term @ X / k
        out = out + term
    return out


def curve(sign, t, deg):
    """The orbit point in the order (x_1, x_2, x_0), so that x_0 is vertical."""
    c, s = (math.cos(t), math.sin(t)) if sign < 0 else (math.cosh(t), math.sinh(t))
    a = math.radians(deg)
    return np.array([s * math.cos(a), s * math.sin(a), c])


for sign in (-1, 1):
    for deg in (0, 45, 200):
        v = np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])
        X = np.zeros((3, 3))
        X[1:, 0], X[0, 1:] = v, sign * v
        for t in (0.5, 1.5):
            p = expm(t * X)[:, 0]
            assert abs(np.array([p[1], p[2], p[0]]) - curve(sign, t, deg)).max() < 1e-12
RMAX = 1.5
DEGS = range(0, 360, 45)
ALT = ("On the left a sphere with eight arcs that start at its top, with dots at equal steps, and circles around the top. "
       "On the right a bowl with eight curves that start at its lowest point, with dots at equal steps, and circles that "
       "become larger much faster.")
EYE = 50  # elevation of the eye; on the sheet the slope is at most tanh(1.5) = 0.905, the tangent of 42.1 degrees
assert math.degrees(math.atan(math.tanh(RMAX))) < EYE


@figure("g8-rsym-duality", size=(FULL, 2.55), panels=2, ratios=(1.0, 2.05), share=True, view=(-68, EYE), alt=ALT)
def picture(a, b):
    for ax, sign, end in ((a, -1, math.pi), (b, 1, RMAX)):
        s = Scene(ax)
        s.surface(grid(lambda r, u, g=sign: curve(g, r, u), 0, end, 0, 360, 18, 40), color="muted", edge="muted",
                  width=0.05, k=(0.62, 0.95))

        def path(points, bias, **style):
            """The part of a curve on the side of the eye. The bowl shows its whole inner side."""
            part = []
            for p in [*points, None]:
                if p is not None and (sign > 0 or s.depth(p) > s.depth((0, 0, 0))):
                    part.append(p)
                    continue
                if len(part) > 1:
                    s.curve(part, bias=bias, **style)
                part = []

        for r in (0.5, 1.0, 1.5):
            path([curve(sign, r, u) for u in np.linspace(0, 360, 181)], 7, color="series2", width=0.9)
        for d in DEGS:
            path([curve(sign, t, d + 11) for t in np.linspace(0, RMAX, 61)], 14, color="series1", width=1.0)
            for r in (0.5, 1.0, 1.5):
                if sign > 0 or s.depth(curve(sign, r, d + 11)) > s.depth((0, 0, 0)):
                    s.dot(curve(sign, r, d + 11), r=0.035, color="ink", bias=21)
        s.dot(curve(sign, 0, 0), r=0.045, bias=21)
        s.draw()
    a.label((0, 0, 1), "o", pos="above left", gap=4, halo=True)
    b.label((0, 0, 1), "o", pos="below left", gap=4, halo=True)
