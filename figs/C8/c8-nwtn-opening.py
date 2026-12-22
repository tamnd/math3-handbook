"""C8, Chapter 1, fig:nwtn-opening. The running Kepler orbit, integrated and exact.

A unit mass starts at x0 = (1, 0) with the velocity (0, 1.2) in the field -x/|x|^3 (GM = 1). The classical Runge-Kutta
method with 4000 steps per period gives the dots of the orbit. The curve is the ellipse r = p/(1 + e cos theta) with
p = M^2/GM = 1.44 and e = 0.44, as the Kepler problem predicts. The program asserts that the integrated points lie on
the ellipse to 1e-6 in r, that the elements are E = -0.28, a = 25/14 and e = 0.44, and that the motion closes after
one period T = 14.9933.
"""

import math

import numpy as np
from nwtnkit import V0, X0, central, conic, elements, period, rk4

from mhb.figlib import figure, style

E, M, A, P, ECC, AX = elements(X0, V0)
assert abs(E + 0.28) < 1e-12 and abs(M - 1.2) < 1e-12 and abs(P - 1.44) < 1e-12
assert abs(ECC - 0.44) < 1e-12 and abs(AX - 25 / 14) < 1e-12
T = period(AX)
assert abs(T - 14.9933) < 5e-5
N = 4000
ORBIT = rk4(central(), [*X0, *V0], T, N)
TH = np.arctan2(ORBIT[:, 1], ORBIT[:, 0])
R = np.hypot(ORBIT[:, 0], ORBIT[:, 1])
assert np.max(np.abs(R - P / (1 + ECC * np.cos(TH)))) < 1e-6
assert math.hypot(ORBIT[-1, 0] - 1, ORBIT[-1, 1]) < 1e-6
RMAX = AX * (1 + ECC)
assert abs(RMAX - 18 / 7) < 1e-12
B = AX * math.sqrt(1 - ECC ** 2)

ALT = ("An ellipse that is wider than high, with a dot at a focus on the right. Small dots, the steps of a computed "
       "motion, sit on the ellipse all the way round. An arrow at the right end of the ellipse shows the velocity, "
       "straight up. The distances from the focus to the two ends of the long axis are 1 and 2.571.")


@figure("c8-nwtn-opening", size=(4.2, 3.2), alt=ALT)
def opening(c):
    th = np.linspace(-math.pi, math.pi, 721)
    c.curve([tuple(q) for q in conic(P, ECC, th)])
    for q in ORBIT[::160]:
        c.point((float(q[0]), float(q[1])), color="ink", r=1.1)
    c.segment((-RMAX, 0), (1, 0), color="muted", width=style.CONSTR, dash="dashed")
    c.point((0, 0), "F", pos="below", color="ink", r=2.0)
    c.point((1, 0), r"\mathbf{x}_0", pos="below right", color="ink", r=1.7)
    c.arrow((1, 0), (1, 1.2), color="ink", width=style.VECTOR, label=r"\mathbf{v}_0", pos="right")
    c.point((-RMAX, 0), color="ink", r=1.7)
    c.label((0.5, 0), "1", pos="above", size="footnotesize", gap=2)
    c.label((-RMAX / 2, 0), "2.571", pos="above", size="footnotesize", gap=2)
    c.label((-0.4, B), r"e = 0.44", pos="above", size="footnotesize", gap=4)
