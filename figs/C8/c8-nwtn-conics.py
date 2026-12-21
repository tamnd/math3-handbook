"""C8, Chapter 1, fig:nwtn-conics. Kepler orbits from one point with four speeds.

Each unit mass starts at x0 = (1, 0) with the velocity (0, v) in the field -x/|x|^3 (GM = 1), for v = 1, 1.2,
sqrt(2) and 1.6. Then M = v, p = v^2 and the Runge-Lenz vector is A = (v^2 - 1, 0), so e = v^2 - 1: the orbits are a
circle (e = 0), an ellipse (e = 0.44), a parabola (e = 1) and a hyperbola (e = 1.56). The program asserts these
eccentricities from the elements and checks each conic against a Runge-Kutta run over the time 3 to 1e-7 in r.
"""

import math

import numpy as np
from nwtnkit import central, conic, elements, rk4

from mhb.figlib import figure, style

SPEEDS = (1.0, 1.2, math.sqrt(2), 1.6)
ECCS = (0.0, 0.44, 1.0, 1.56)
for v, e0 in zip(SPEEDS, ECCS):
    E, M, A, P, e, a = elements((1.0, 0.0), (0.0, v))
    assert abs(e - e0) < 1e-12 and abs(P - v * v) < 1e-12
    path = rk4(central(), [1.0, 0.0, 0.0, v], 3.0, 3000)
    th = np.arctan2(path[:, 1], path[:, 0])
    r = np.hypot(path[:, 0], path[:, 1])
    assert np.max(np.abs(r - P / (1 + e * np.cos(th)))) < 1e-7
BOX = (-3.4, 1.6, -2.5, 2.5)


def inside(q):
    return BOX[0] <= q[0] <= BOX[1] and BOX[2] <= q[1] <= BOX[3]


def branch(v, e):
    lim = math.pi if e < 1 else math.acos(-1 / e) - 1e-3
    if e == 1.0:
        lim = math.pi - 1e-2
    th = np.linspace(-lim, lim, 1201)
    return [tuple(q) for q in conic(v * v, e, th) if inside(q)]


ALT = ("Four curves through the point (1, 0), where all four start straight up. The smallest is a circle around the "
       "focus at the origin, then an ellipse, then a parabola that opens to the left, and the widest is a hyperbola. "
       "Labels give their eccentricities 0, 0.44, 1 and 1.56.")
LABELS = ((0, r"e = 0", (-0.71, 0.71), "below right"), (1, r"e = 0.44", (-1.6, 1.3), "above left"),
          (2, r"e = 1", (-2.4, 1.95), "above left"), (3, r"e = 1.56", (-0.2, 2.25), "right"))


@figure("c8-nwtn-conics", size=(3.8, 3.4), alt=ALT)
def conics(c):
    c.view(*BOX)
    dashes = ("solid", "dashed", "dotted", "dash dot")
    for k, (v, e) in enumerate(zip(SPEEDS, ECCS)):
        c.path(branch(v, e), color=f"series{k + 1}", width=style.CURVE, dash=dashes[k])
    c.point((0, 0), "F", pos="below left", color="ink", r=2.0)
    c.point((1, 0), r"\mathbf{x}_0", pos="right", color="ink", r=1.7)
    for k, text, p, pos in LABELS:
        c.label(p, text, pos=pos, color=f"series{k + 1}", size="footnotesize", halo=True)
