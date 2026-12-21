"""N4, Chapter 2, fig:lsys-forced. A damped spring under a periodic force: transient and steady state.

y'' + 0.4 y' + y = cos(1.5 t), y(0) = 2, y'(0) = 0, solved by the classical Runge-Kutta method with the step 0.01
on [0, 40]. The steady state is Re(Y e^{1.5 i t}) with Y = 1/(1 - 2.25 + 0.6 i), of amplitude |Y| = 0.721. The
program checks the solution against the closed form (steady state plus a damped free motion), checks that the
difference decays like e^{-0.2 t}, and draws both.
"""

import cmath
import math

import numpy as np
from n4kit import rk4

from mhb.figlib import FULL, figure, style

W, C = 1.5, 0.4
Y = 1 / complex(1 - W * W, C * W)
assert abs(abs(Y) - 0.721) < 1e-3


def steady(t):
    return (Y * cmath.exp(1j * W * t)).real


def field(t, x):
    return [x[1], -x[0] - C * x[1] + math.cos(W * t)]


TS, XS = rk4(field, [2.0, 0.0], 0.0, 40.0, 4000)
SS = np.array([steady(t) for t in TS])
# free part: y - steady solves y'' + 0.4 y' + y = 0 with y(0) = 2 - Re Y, y'(0) = -Re(1.5 i Y)
b = math.sqrt(1 - 0.04)
u0, v0 = 2 - Y.real, -(1j * W * Y).real
FREE = np.exp(-0.2 * TS) * (u0 * np.cos(b * TS) + (v0 + 0.2 * u0) / b * np.sin(b * TS))
assert np.max(np.abs(XS[:, 0] - SS - FREE)) < 1e-7
assert np.all(np.abs(XS[:, 0] - SS) <= 2.7 * np.exp(-0.2 * TS) + 1e-9)
assert np.max(np.abs(XS[TS > 25, 0] - SS[TS > 25])) < 0.02

ALT = ("A curve against t from 0 to 40 that starts at 2, swings with decaying irregular amplitude, and after "
       "about t = 25 runs on top of a dashed sine-like curve of amplitude about 0.72, the steady state.")
H_IN = 2.2


@figure("n4-lsys-forced", size=(FULL, H_IN), aspect="auto", alt=ALT)
def forced(c):
    c.view(-1.5, 42, -2.05, 2.3)
    c.axes(0, 40, -1.9, 2.1, xlabel="t", ylabel="y", xticks=[10, 20, 30], yticks=[-1, 1, 2], halo=True)
    c.curve(list(zip(TS, SS, strict=True)), color="accent", width=style.VECTOR, dash="dashed")
    c.curve(list(zip(TS, XS[:, 0], strict=True)), color="ink", width=style.VECTOR)
