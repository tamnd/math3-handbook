"""N4, Chapter 8, fig:strm-interlace. Two independent solutions of y'' + (1 + t) y = 0 on [0, 10], with
u(0) = 0, u'(0) = 1 and v(0) = 1, v'(0) = 0 (thm:strm-separation).

The program solves both initial value problems with the classical Runge-Kutta method, finds the zeros by linear
interpolation, checks that the Wronskian u v' - u' v stays equal to -1, and checks that the zeros of u and v alternate.
"""

import numpy as np
from n4kit import rk4

from mhb.figlib import WIDE, figure, style


def field(t, x):
    return np.array([x[1], -(1 + t) * x[0], x[3], -(1 + t) * x[2]])


TS, XS = rk4(field, [0.0, 1.0, 1.0, 0.0], 0.0, 10.0, 4000)
U, V = XS[:, 0], XS[:, 2]
W = XS[:, 0] * XS[:, 3] - XS[:, 1] * XS[:, 2]
assert np.max(np.abs(W + 1.0)) < 1e-8


def zeros(y):
    out = []
    for i in range(1, len(y)):
        if y[i - 1] * y[i] < 0:
            out.append(float(TS[i - 1] - y[i - 1] * (TS[i] - TS[i - 1]) / (y[i] - y[i - 1])))
    return out


ZU, ZV = [0.0] + zeros(U), zeros(V)
ALL = sorted([(z, "u") for z in ZU] + [(z, "v") for z in ZV])
assert all(ALL[i][1] != ALL[i + 1][1] for i in range(len(ALL) - 1))
assert len(ZU) == 8 and len(ZV) == 7
for a, b in zip(ZU, ZU[1:]):
    assert 3.14159 / 11 ** 0.5 < b - a < 3.14159

ALT = ("Two oscillating curves on the interval from 0 to 10. One starts at 0 and the other at 1. Both oscillate "
       "faster and with a smaller height as t grows, and their zeros, marked on the axis, alternate: between two "
       "zeros of one curve lies exactly one zero of the other.")
H_IN = 2.0


@figure("n4-strm-interlace", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def interlace(c):
    c.view(-0.7, 10.7, -1.35, 1.35)
    c.axes(0, 10.4, -1.2, 1.2, xlabel="t", ylabel="y", xticks=[2, 4, 6, 8, 10], yticks=[-1, 1], over=0.3, halo=True)
    c.path([(float(t), float(y)) for t, y in zip(TS, U)], color="series1", width=style.CURVE)
    c.path([(float(t), float(y)) for t, y in zip(TS, V)], color="series2", width=style.VECTOR, dash="dashed")
    for z in ZU:
        c.point((z, 0.0), color="series1")
    for z in ZV:
        c.point((z, 0.0), color="series2", hollow=True)
