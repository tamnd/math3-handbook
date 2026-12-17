"""N4, Chapter 10, fig:lyap-chetaev. The Chetaev region of the inverted pendulum.

Near the upright position the pendulum is u' = v, v' = sin u. With V = u v, dV/dt = v^2 + u sin u > 0 for
0 < |(u, v)| and |u| < pi. The region G = {u v > 0} (shaded, inside the dashed circle of radius 1.2) is where V > 0.
Orbits that start in G near the origin keep V increasing and leave the circle; the orbits from the other quadrants
enter G or pass by. The program checks the sign of dV/dt on a grid, that V increases along the orbits from G, and that
they leave the circle.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import WIDE, figure, style

R = 1.2
BOX = (-2.0, 2.0, -1.5, 1.5)


def field(t, x):
    return [x[1], math.sin(x[0])]


G = np.linspace(-1.5, 1.5, 61)
for u in G:
    for v in G:
        if u or v:
            assert v * v + u * math.sin(u) > 0

STARTS_G = [(0.3, 0.03), (-0.3, -0.03), (0.03, 0.3), (-0.03, -0.3)]
ORB_G = []
for p in STARTS_G:
    xs = rk4(field, p, 0.0, 6.0, 1200)[1]
    xs = xs[: np.argmax(np.abs(xs[:, 0]) > 2.5)]
    vs = xs[:, 0] * xs[:, 1]
    assert np.all(np.diff(vs) > 0)
    assert np.hypot(*xs[-1]) > R
    ORB_G.append(xs)
STARTS_O = [(-1.9, 1.5), (1.9, -1.5), (-2.0, 0.8), (2.0, -0.8)]
ORB_O = [rk4(field, p, 0.0, 6.0, 1200)[1] for p in STARTS_O]


def quarter(a0):
    s = np.linspace(a0, a0 + math.pi / 2, 40)
    return [(0.0, 0.0)] + [(R * math.cos(t), R * math.sin(t)) for t in s]


ALT = ("A wide picture of the plane with a dashed circle about the origin. The parts of the disk in the first and "
       "third quadrants are shaded. Curves start near the origin in the shaded parts, turn toward the line u = v "
       "and run out of the circle. Other curves come in from the corners near the line u = -v, bend and leave "
       "through the shaded parts.")
H_IN = 2.2


@figure("n4-lyap-chetaev", size=(WIDE, H_IN), alt=ALT)
def chetaev(c):
    frame(c, *BOX)
    c.region(quarter(0.0), color="accent")
    c.region(quarter(math.pi), color="accent")
    c.circle((0, 0), R, color="muted", dash="dashed", width=style.CTRL)
    for o in ORB_G:
        draw_orbit(c, o, BOX, at=0.6, color="accent", width=style.CTRL)
    for o in ORB_O:
        draw_orbit(c, o, BOX, at=0.25, width=style.VECTOR)
    c.point((0, 0), hollow=True, r=2.0)
    c.label((0.85, 0.22), r"V > 0", pos="center", color="accent", size="footnotesize", halo=True)
    c.label((-0.85, -0.22), r"V > 0", pos="center", color="accent", size="footnotesize", halo=True)
    c.label((2.0, 0.0), "u", pos="above left", color="muted", size="footnotesize")
    c.label((0.0, 1.5), "v", pos="below right", color="muted", size="footnotesize")
