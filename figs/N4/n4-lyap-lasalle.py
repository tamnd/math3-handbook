"""N4, Chapter 10, fig:lyap-lasalle. LaSalle's theorem with an invariant circle.

x1' = x2, x2' = -x1 + x2 (1 - x1^2 - x2^2), with V = (x1^2 + x2^2 - 1)^2 and dV/dt = -4 x2^2 (1 - r^2)^2 <= 0. The set
where dV/dt = 0 is the x1 axis (dashed) together with the unit circle; its largest invariant subset is the circle
(accent) and the origin. Orbits from inside and outside the circle tend to it, and they touch the x1 axis without
stopping there. The program checks the formula for dV/dt at random points, that V does not increase along the
computed orbits, and that they end near the circle.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import WIDE, figure, style

BOX = (-2.2, 2.2, -1.7, 1.7)


def field(t, x):
    return [x[1], -x[0] + x[1] * (1 - x[0] ** 2 - x[1] ** 2)]


def V(x):
    return (x[..., 0] ** 2 + x[..., 1] ** 2 - 1) ** 2


RNG = np.random.default_rng(3)
for p in RNG.uniform(-2, 2, size=(40, 2)):
    r2 = p @ p
    f = np.array(field(0, p))
    assert abs(4 * (r2 - 1) * (p @ f) + 4 * p[1] ** 2 * (1 - r2) ** 2) < 1e-9

STARTS = [(0.15, 0.0), (2.2, 0.5), (-2.2, -0.5), (0.0, 1.7)]
ORB = []
for p in STARTS:
    xs = rk4(field, p, 0.0, 30.0, 6000)[1]
    vs = V(xs)
    assert np.all(np.diff(vs) < 1e-9)
    assert abs(np.hypot(*xs[-1]) - 1) < 0.02
    ORB.append(xs[: (2400 if p == STARTS[0] else 1000)])

ALT = ("A wide picture of the plane. The unit circle is drawn in the accent colour and the horizontal axis is "
       "dashed. A curve spirals out from near the origin and approaches the circle from inside, and three curves "
       "approach it from outside; all run clockwise.")
H_IN = 2.2


@figure("n4-lyap-lasalle", size=(WIDE, H_IN), alt=ALT)
def lasalle(c):
    frame(c, *BOX)
    c.segment((BOX[0], 0), (BOX[1], 0), color="accent", dash="dashed", width=style.CTRL)
    c.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    for k, o in enumerate(ORB):
        draw_orbit(c, o, BOX, at=0.25 if k else 0.5, width=style.VECTOR)
    c.point((0, 0), color="accent", r=2.0)
    c.label((2.2, 0), r"\dot V = 0", pos="above left", color="accent", size="footnotesize")
