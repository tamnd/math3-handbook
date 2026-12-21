"""C8, Chapter 1, fig:nwtn-areal. Equal areas in equal times on the running orbit.

The running orbit (GM = 1, x0 = (1, 0), v0 = (0, 1.2)) is integrated by the classical Runge-Kutta method with 4800
steps per period. Six sectors are swept in the same time T/12, starting at the times kT/6. The area of each sector is
the integral of r(theta)^2/2 over the angles of its two ends, with r = p/(1 + e cos theta), by Simpson's rule. The
program asserts that the six areas agree to 1e-6 and equal M T/24, as the law of areas says.
"""

import math

import numpy as np
from nwtnkit import V0, X0, central, conic, elements, period, rk4

from mhb.figlib import figure, style

E, M, A, P, ECC, AX = elements(X0, V0)
T = period(AX)
N = 4800
ORBIT = rk4(central(), [*X0, *V0], T, N)
STEP = N // 12


def ang(k):
    q = ORBIT[k % N]
    return math.atan2(q[1], q[0])


def area(t0, t1, n=2000):
    if t1 < t0:
        t1 += 2 * math.pi
    th = np.linspace(t0, t1, 2 * n + 1)
    f = 0.5 * (P / (1 + ECC * np.cos(th))) ** 2
    h = (t1 - t0) / (2 * n)
    return h / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum())


STARTS = [k * (N // 6) for k in range(6)]
AREAS = [area(ang(s), ang(s + STEP)) for s in STARTS]
assert max(AREAS) - min(AREAS) < 1e-6
assert abs(AREAS[0] - M * T / 24) < 1e-6

ALT = ("The running ellipse with the focus on the right. Six shaded sectors join the focus to arcs of the orbit. "
       "Near the focus the sectors are short and wide, far from it they are long and thin, but all six have the same "
       "area, because each is swept in the same time.")


@figure("c8-nwtn-areal", size=(4.2, 3.2), alt=ALT)
def areal(c):
    th = np.linspace(-math.pi, math.pi, 721)
    for s in STARTS:
        arc = [(float(q[0]), float(q[1])) for q in ORBIT[s:s + STEP + 1]]
        c.region([(0.0, 0.0)] + arc, color="accent", k=0.25, edge="accent")
    c.path([tuple(q) for q in conic(P, ECC, th)], color="ink", width=style.VECTOR)
    c.point((0, 0), "F", pos=-30, color="ink", r=2.0, gap=5)
    q = ORBIT[STARTS[0] + STEP // 2]
    c.label((float(q[0]) * 0.55, float(q[1]) * 0.55), r"\tfrac{1}{2} M \Delta t", pos="center", size="footnotesize")
