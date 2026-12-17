"""N4, Chapter 10, fig:lyap-basin. A basin and the largest sublevel set of V = x1^2 + x2^2 inside it.

The system x1' = -x1 + x1^2 x2, x2' = -x2 has the basin x1 x2 < 2 of the origin (shaded), bounded by the two
branches of the hyperbola x1 x2 = 2, which are orbits. With V = x1^2 + x2^2, dV/dt = 2 r^2 (r^2 cos^3 s sin s - 1) in
polar coordinates, which is negative for 0 < r^2 < c* = 16 / (3 sqrt 3). The disk V < c* (accent) is the estimate of
the basin; dV/dt vanishes at the two marked points of its edge, at the angles pi/6 and 7 pi/6. The program checks c*
by sampling the angle, that the hyperbola is invariant, and that orbits from inside and outside the basin behave as
drawn.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import WIDE, figure, style

BOX = (-4.0, 4.0, -3.0, 3.0)
CSTAR = 16 / (3 * math.sqrt(3))
RSTAR = math.sqrt(CSTAR)
S = np.linspace(0, 2 * math.pi, 200001)
assert abs(1 / np.max(np.cos(S) ** 3 * np.sin(S)) - CSTAR) < 1e-8
assert abs(RSTAR - 1.7548) < 1e-4


def field(t, x):
    if not np.all(np.abs(x) < 1e6):
        return [math.nan, math.nan]
    return [-x[0] + x[0] ** 2 * x[1], -x[1]]


# on x1 x2 = 2 the derivative of x1 x2 is x1' x2 + x1 x2' = -2 x1 x2 + x1^2 x2^2 = 0
for x in (0.7, 1.5, 3.0):
    p = (x, 2 / x)
    f = field(0, p)
    assert abs(f[0] * p[1] + p[0] * f[1]) < 1e-12


def run(p, t1=12.0):
    return rk4(field, p, 0.0, t1, 2400)[1]


INSIDE = [(4.0, 0.45), (-4.0, -0.45), (2.6, 0.7), (-2.6, -0.7), (-4.0, 2.4), (4.0, -2.4), (-1.0, 3.0), (1.0, -3.0)]
OUT = [(2.4, 0.95), (-2.4, -0.95), (1.4, 1.6), (-1.4, -1.6)]
ORB_IN = [run(p) for p in INSIDE]
assert all(p[0] * p[1] < 2 and np.hypot(*o[-1]) < 1e-3 for p, o in zip(INSIDE, ORB_IN))
ORB_OUT = []
for p in OUT:
    assert p[0] * p[1] > 2
    with np.errstate(over="ignore", invalid="ignore"):
        o = run(p, 1.5)
    o = o[np.all(np.abs(o) < 10, axis=1)]
    assert abs(o[-1][0]) > 4
    ORB_OUT.append(o)


def branch(sign):
    xs = np.linspace(2 / 3.0, 4.0, 200)
    return [(sign * x, sign * 2 / x) for x in xs]


ALT = ("A wide rectangle of the plane. Two hyperbola branches in the first and third quadrants cut off the corners "
       "near (4, 3) and (-4, -3); the rest is shaded as the basin. A disk about the origin of radius about 1.75 is "
       "shaded darker and touches neither branch; two points on its edge are marked. Curves inside the basin run into "
       "the origin, and curves beyond the hyperbolas run off to the right or left.")
H_IN = 2.5


@figure("n4-lyap-basin", size=(WIDE, H_IN), alt=ALT)
def basin(c):
    frame(c, *BOX)
    up, dn = branch(1), branch(-1)
    c.region([(-4.0, -3.0), (-4.0, 3.0), (2 / 3.0, 3.0)] + up + [(4.0, -3.0), (-2 / 3.0, -3.0)] + dn[::-1],
             color="accent", k=0.9)
    c.region([(RSTAR * math.cos(s), RSTAR * math.sin(s)) for s in np.linspace(0, 2 * math.pi, 145)],
             color="accent", k=0.7, edge="accent")
    c.path(up, color="ink", width=style.CTRL)
    c.path(dn, color="ink", width=style.CTRL)
    for o in ORB_IN:
        draw_orbit(c, o, BOX, at=0.3)
    for o in ORB_OUT:
        draw_orbit(c, o, BOX, at=0.6, dash="dashed")
    for s in (math.pi / 6, 7 * math.pi / 6):
        c.point((RSTAR * math.cos(s), RSTAR * math.sin(s)), color="accent", r=1.8)
    c.point((0, 0), r=2.0)
    c.label((1.0, 2.0), r"x_1 x_2 = 2", pos="above right", size="footnotesize")
