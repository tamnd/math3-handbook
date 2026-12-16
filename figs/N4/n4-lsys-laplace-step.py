"""N4, Chapter 2, fig:lsys-laplace-step. A step input and the charge of an RLC circuit.

L q'' + R q' + q/C = E u(t) with L = 1, R = 0.5, C = 1, E = 1 and q(0) = q'(0) = 0. The Laplace transform gives
q = 1 - e^{-t/4} (cos(beta t) + sin(beta t) / (4 beta)) with beta = sqrt(15)/4. The program solves the equation by
the classical Runge-Kutta method with the step 0.01, checks it against the formula, and checks the overshoot
1 + e^{-pi/(4 beta)} = 1.44 at t = pi/beta = 3.24.
"""

import math

import numpy as np
from n4kit import rk4

from mhb.figlib import WIDE, figure, style

BETA = math.sqrt(15) / 4


def field(t, x):
    return [x[1], 1.0 - 0.5 * x[1] - x[0]]


TS, XS = rk4(field, [0.0, 0.0], 0.0, 20.0, 2000)
Q = 1 - np.exp(-TS / 4) * (np.cos(BETA * TS) + np.sin(BETA * TS) / (4 * BETA))
assert np.max(np.abs(XS[:, 0] - Q)) < 1e-8
k = int(np.argmax(Q))
assert abs(TS[k] - math.pi / BETA) < 0.01 and abs(Q[k] - 1.44) < 0.005
assert abs(Q[k] - 1 - math.exp(-math.pi / (4 * BETA))) < 1e-4

ALT = ("Against t from 0 to 20: a dashed step that jumps from 0 to 1 at t = 0, and a solid curve that starts at 0, "
       "rises past 1 to a peak of about 1.44 near t = 3.2, and settles at 1 with decaying oscillations.")
H_IN = 2.2


@figure("n4-lsys-laplace-step", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def laplace_step(c):
    c.view(-1.5, 21.5, -0.2, 1.75)
    c.axes(0, 20, 0, 1.6, xlabel="t", ylabel="q", xticks=[5, 10, 15, 20], yticks=[0.5, 1, 1.5])
    c.path([(-1.2, 0), (0, 0), (0, 1), (20, 1)], color="muted", width=style.CTRL, dash="dashed")
    c.curve(list(zip(TS, XS[:, 0], strict=True)), color="accent", width=style.VECTOR)
    c.point((TS[k], Q[k]), color="ink", r=1.8)
    c.label((TS[k], Q[k]), "1.44", pos="above right")
