"""G14, Chapter 9, fig:hpol-cubics. The curves (s^3, s^2, as) for a = 1, 1/2, 1/5 and the plane limit for a = 0.

The view is oblique: the first coordinate into the picture, the second one to the right, the third one up.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = (1.0, 0.5, 0.2, 0.0)
NAMES = ("1", "1/2", "1/5", "0")
GAP = 3.75
S = np.linspace(-1.1, 1.1, 121)


def curve(a, s=S):
    return np.array([s**3, s**2, a * s])


def view(p):
    x, y, z = p
    return np.array([1.45 * y + 0.5 * x, 0.42 * x + 0.9 * z])


for a in A:
    x, y, z = curve(a)
    # the four forms at t = 1: xz - a y^2, yz - a x, z^2 - a^2 y, y^3 - x^2
    assert np.allclose([x * z - a * y**2, y * z - a * x, z**2 - a**2 * y, y**3 - x**2], 0)
# The tangent at s = 0 is the third axis for a != 0. The limit curve has no tangent vector there.
h = 1e-6
for a in A:
    assert np.allclose((curve(a, h) - curve(a, -h)) / (2 * h), (0, 0, a), atol=1e-9)

ALT = ("Four pictures from left to right for a = 1, 1/2, 1/5 and 0. In each picture a horizontal plane carries a curve with "
       "a cusp, thin in the first three pictures. A second curve goes through the plane at the cusp, and its part below is dashed. "
       "It is steep for a = 1 and becomes flatter from left to right. For a = 0 it is the plane curve with the cusp, and "
       "an arrow goes up from the cusp.")


@figure("g14-hpol-cubics", size=(FULL, 2.0), alt=ALT)
def cubics(c):
    for i, (a, name) in enumerate(zip(A, NAMES)):
        dx = np.array([i * GAP, 0.0])

        def at(p, dx=dx):
            return tuple(view(p) + dx)

        c.region([at((-1.45, -0.4, 0)), at((1.45, -0.4, 0)), at((1.45, 1.45, 0)), at((-1.45, 1.45, 0))], color="muted",
                 k=0.93, edge="muted", width=0.6)
        shadow = [at(p) for p in curve(0).T]
        if a:
            c.polyline(shadow, color="muted", width=0.7)
            for part, dash in ((S[S <= 0], "dashed"), (S[S >= 0], "solid")):
                c.polyline([at(p) for p in curve(a, part).T], color="series1", width=1.4, dash=dash)
            c.point(at((0, 0, 0)), color="ink", r=2.0)
        else:
            c.polyline(shadow, color="series1", width=1.6)
            c.arrow(at((0, 0, 0)), at((0, 0, 0.95)), color="series3", width=1.6)
            c.point(at((0, 0, 0)), color="series3", r=2.8)
        c.label((i * GAP + 0.75, -1.75), f"a = {name}", pos="below", size="small")
