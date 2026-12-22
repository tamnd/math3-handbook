"""C8, Chapter 1, fig:nwtn-two-body. Two bodies of mass ratio 3 around their center of mass.

The masses are m1 = 3/4 and m2 = 1/4 with G = 1, so G(m1 + m2) = 1 and the reduced mass is m1 m2/(m1 + m2) = 3/16.
The bodies start at x1 = x0/4 and x2 = -3 x0/4 with the velocities v0/4 and -3 v0/4, where x0 = (1, 0) and
v0 = (0, 1.2) is the running example; the center of mass is at rest at 0. The program integrates the two bodies by
the classical Runge-Kutta method and asserts that the center of mass stays at 0 to 1e-12, that x1 - x2 runs on the
running ellipse r = 1.44/(1 + 0.44 cos theta) to 1e-6, and that x1 = (1/4)(x1 - x2) and x2 = -(3/4)(x1 - x2).
"""

import math

import numpy as np
from nwtnkit import V0, X0, conic, period, rk4

from mhb.figlib import figure, style

M1, M2 = 0.75, 0.25
MU = M1 * M2 / (M1 + M2)
assert abs(MU - 3 / 16) < 1e-15
X0V, V0V = np.array(X0), np.array(V0)


def field(z):
    x1, x2, v1, v2 = z[0:2], z[2:4], z[4:6], z[6:8]
    d = x1 - x2
    r3 = math.hypot(*d) ** 3
    return np.concatenate([v1, v2, -M2 * d / r3, M1 * d / r3])


T = period(25 / 14)
Z0 = np.concatenate([X0V / 4, -3 * X0V / 4, V0V / 4, -3 * V0V / 4])
PATH = rk4(field, Z0, T, 4000)
X1, X2 = PATH[:, 0:2], PATH[:, 2:4]
assert np.max(np.abs(M1 * X1 + M2 * X2)) < 1e-12
REL = X1 - X2
TH = np.arctan2(REL[:, 1], REL[:, 0])
assert np.max(np.abs(np.hypot(REL[:, 0], REL[:, 1]) - 1.44 / (1 + 0.44 * np.cos(TH)))) < 1e-6
assert np.max(np.abs(X1 - REL / 4)) < 1e-12 and np.max(np.abs(X2 + 3 * REL / 4)) < 1e-12

ALT = ("Two ellipses with a common focus at a cross, the center of mass. The small ellipse of the heavy body is a "
       "third of the size of the large ellipse of the light body and points the other way. Thin segments join the "
       "two bodies at five equal times; each passes through the center of mass.")


@figure("c8-nwtn-two-body", size=(4.6, 2.5), alt=ALT)
def twobody(c):
    th = np.linspace(-math.pi, math.pi, 721)
    rel = conic(1.44, 0.44, th)
    c.path([tuple(q / 4) for q in rel], color="series1", width=style.CURVE)
    c.path([tuple(-3 * q / 4) for q in rel], color="series2", width=style.CURVE, dash="dashed")
    for k in (0, 400, 900, 1700, 2600):
        p1, p2 = X1[k], X2[k]
        c.segment(tuple(p1), tuple(p2), color="muted", width=style.CONSTR)
        c.point(tuple(p1), color="series1", r=2.4)
        c.point(tuple(p2), color="series2", r=1.6)
    c.segment((-0.07, -0.07), (0.07, 0.07), color="ink", width=style.VECTOR)
    c.segment((-0.07, 0.07), (0.07, -0.07), color="ink", width=style.VECTOR)
    c.label((float(X1[0][0]), 0), "m_1", pos="right", size="footnotesize", gap=4)
    c.label((float(X2[0][0]), 0), "m_2", pos="left", size="footnotesize", gap=4)
