"""C8, Chapter 5, fig:symn-spherical-pendulum. The spherical pendulum of ex:symn-spherical from above.

m = g = l = 1, start at the height of the center with the horizontal speed 1, so M_z = 1 and E = 1/2. The program
integrates the motion on the sphere for five periods 3.4731 of theta, asserts M_z = 1, and asserts that the distance
from the axis stays between sin(38.67 degrees) = 0.6248 and 1 and reaches both values.
"""

import math

import numpy as np
from symnkit import circle, points, rk4

from mhb.figlib import figure, style


def f(z):
    x, v = z[:3], z[3:]
    lam = (-v @ v + x[2]) / (x @ x)
    return np.concatenate([v, np.array([0, 0, -1.0]) + lam * x])


S = rk4(f, (1, 0, 0, 0, 1, 0), 5 * 3.4731, 4000)
assert np.max(np.abs(S[:, 0] * S[:, 4] - S[:, 1] * S[:, 3] - 1)) < 1e-9
RHO = np.hypot(S[:, 0], S[:, 1])
U = (math.sqrt(17) - 1) / 4
RI = math.sqrt(1 - U * U)
assert abs(RHO.min() - RI) < 1e-5 and abs(RHO.max() - 1) < 1e-6 and abs(math.degrees(math.acos(U)) - 38.67) < 5e-3
assert abs(RHO[-1] - 1) < 1e-6

ALT = ("Two circles with one center, and between them a smooth curve that touches the outer and the inner circle in "
       "turn, five times each, and goes around the center almost four times. A dot on the right of the outer circle "
       "marks the start.")


@figure("c8-symn-spherical-pendulum", size=(2.9, 2.9), alt=ALT)
def pendulum(c):
    c.view(-1.15, 1.15, -1.15, 1.15)
    c.path(circle(1.0), color="muted", width=style.CONSTR, closed=True)
    c.path(circle(RI), color="muted", width=style.CONSTR, closed=True)
    c.path(points(S[:, :2]), color="accent", width=style.CURVE, arrow="->")
    c.point((0, 0), color="ink", r=1.4)
    c.point((1, 0), color="ink", r=2.2)
