"""N4, Chapter 9, fig:lzn-center-spiral. A linear center that the nonlinear terms decide.

x' = -y + e x r^2, y' = x + e y r^2 with r^2 = x^2 + y^2 has the linearization [[0, -1], [1, 0]] (a center) for every
e, while r' = e r^3 and theta' = 1, so r(t) = r0 / sqrt(1 - 2 e r0^2 t). Left, e = -0.1: from r0 = 1.2 the orbit
spirals slowly into the origin. Right, e = 0.1: from r0 = 0.3 it spirals out and leaves every disc, reaching
infinity at t = 1/(2 e r0^2). The dashed circles are the orbits of the linearization through the starting points.
The program checks the numerical r against the formula.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import FULL, figure, style

BOX = (-1.4, 1.4, -1.4, 1.4)
CASES = [(-0.1, 1.2, 60.0), (0.1, 0.3, 54.0)]


def field(e):
    def f(t, z):
        x, y = z
        r2 = x * x + y * y
        return [-y + e * x * r2, x + e * y * r2]
    return f


ORB = []
for e, r0, t1 in CASES:
    ts, xs = rk4(field(e), np.array([r0, 0.0]), 0.0, t1, 12000)
    for t, p in zip(ts[::600], xs[::600], strict=True):
        assert abs(math.hypot(*p) - r0 / math.sqrt(1 - 2 * e * r0 * r0 * t)) < 1e-6
    ORB.append(xs[::6])
assert math.hypot(*ORB[1][-1]) > 1.4 and math.hypot(*ORB[0][-1]) < 0.3

ALT = ("Two square panels. Left: a spiral that starts at (1.2, 0) and turns slowly inward towards the origin, with a "
       "dashed circle of radius 1.2. Right: a spiral that starts at (0.3, 0) and turns outward, its turns further "
       "and further apart, leaving the panel, with a dashed circle of radius 0.3.")
H_IN = 2.3


@figure("n4-lzn-center-spiral", size=(FULL * 0.8, H_IN), panels=2, share=False, alt=ALT)
def center_spiral(a, b):
    for c, (e, r0, _), o in zip((a, b), CASES, ORB, strict=True):
        frame(c, *BOX)
        c.path([(r0 * math.cos(s), r0 * math.sin(s)) for s in np.linspace(0, 2 * math.pi, 361)], color="muted",
               width=style.VECTOR, dash="dashed")
        draw_orbit(c, o, BOX, at=0.05 if e < 0 else 0.6, width=style.VECTOR)
        c.point((0.0, 0.0), r=2.0)
        c.caption = rf"$\varepsilon = {e:g}$"
