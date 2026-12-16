"""G3, Chapter 1, fig:scv-twisted-cubic.

The twisted cubic gamma(t) = (t, t^2, t^3) for -1.1 <= t <= 1.1 and its shadows on the three coordinate planes:
the parabola y = x^2 on the plane z = -1.5, the cubic z = x^3 on the plane y = 1.6 and the cusp z^2 = y^3 on the
plane x = -1.5, with a few dotted lines from points of the curve to their shadows.

The method: the program checks that kappa(0) = 2 and tau(0) = 3 by central differences, and that the three shadows
satisfy their equations.
"""

import numpy as np

from g3kit import derivs, frame_of
from mhb.figlib import figure


def g(t):
    return np.array([t, t * t, t ** 3])


_, _, _, k0, t0 = frame_of(*derivs(g, 0.0))
assert abs(k0 - 2) < 1e-5 and abs(t0 - 3) < 1e-5
X0, Y0, Z0 = -1.5, 1.6, -1.5
TS = np.linspace(-1.1, 1.1, 200)
for t in TS:
    x, y, z = g(t)
    assert abs(y - x * x) < 1e-12 and abs(z - x ** 3) < 1e-12 and abs(z * z - y ** 3) < 1e-12
ALT = ("A twisted curve in a box of coordinate planes. On the floor its shadow is a parabola, on the back wall "
       "its shadow is an S-shaped cubic, and on the side wall its shadow is a curve with a sharp cusp. Dotted "
       "lines join some points of the curve to their shadows.")


@figure("g3-scv-twisted-cubic", size=(3.4, 3.2), view=(-50, 22), alt=ALT)
def cubic(c):
    # the three walls
    walls = [[(X0, -0.2, Z0), (1.3, -0.2, Z0), (1.3, Y0, Z0), (X0, Y0, Z0)],
             [(X0, Y0, Z0), (1.3, Y0, Z0), (1.3, Y0, 1.5), (X0, Y0, 1.5)],
             [(X0, -0.2, Z0), (X0, Y0, Z0), (X0, Y0, 1.5), (X0, -0.2, 1.5)]]
    for w in walls:
        c.polygon3(w, fill="muted", k=0.93, opacity=0.6, edge="light")
    pts = [g(t) for t in TS]
    c.path([(x, y, Z0) for x, y, z in pts], color="accent", width=0.8, dash="dashed")
    c.path([(x, Y0, z) for x, y, z in pts], color="accent", width=0.8, dash="dashed")
    c.path([(X0, y, z) for x, y, z in pts], color="accent", width=0.8, dash="dashed")
    for t in (-0.9, 0.6, 1.0):
        x, y, z = g(t)
        for q in ((x, y, Z0), (x, Y0, z), (X0, y, z)):
            c.segment3((x, y, z), q, color="muted", width=0.4, dash="dotted")
    c.path(pts, color="accent", width=1.3)
    c.point(g(0.0), r"\boldsymbol{\gamma}(0)", pos="below right")
    c.label((0.9, 0.81, Z0), "y = x^2", pos="right", size="footnotesize")
    c.label((1.1, Y0, 1.33), "z = x^3", pos="right", size="footnotesize")
    c.label((X0, 1.2, -1.3), "z^2 = y^3", pos="left", size="footnotesize")
