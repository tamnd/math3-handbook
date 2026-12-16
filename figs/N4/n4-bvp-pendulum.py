"""N4, Chapter 7, fig:bvp-pendulum. The pendulum theta'' = -sin theta with theta(0) = 0 and theta(b) = 1.

For b = 2 the Lipschitz constant 1 of sin gives L (b - a)^2 / 8 = 1/2 < 1, and thm:bvp-nonlinear gives exactly one
solution. For b = 6 the contraction fails, and there are three solutions. The slopes come from a scan of theta'(0) on
[-6, 6] in steps of 0.01 and the secant method on each change of sign (alg:bvp-shooting), with the classical
Runge-Kutta method in 1200 steps. The program checks the number of solutions and their slopes to 1e-5.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style
from n4kit import rk4


def shoot(m, b):
    return rk4(lambda t, x: np.array([x[1], -math.sin(x[0])]), [0.0, m], 0.0, b, 1200)


def miss(m, b):
    return shoot(m, b)[1][-1, 0] - 1.0


def slopes(b):
    ms = np.arange(-6.0, 6.0 + 1e-9, 0.01)
    v = [miss(m, b) for m in ms]
    out = []
    for i in range(len(ms) - 1):
        if v[i] * v[i + 1] < 0:
            m0, m1, f0, f1 = ms[i], ms[i + 1], v[i], v[i + 1]
            while abs(f1) > 1e-12:
                m0, m1 = m1, m1 - f1 * (m1 - m0) / (f1 - f0)
                f0, f1 = f1, miss(m1, b)
            out.append(float(m1))
    return out


S2, S6 = slopes(2.0), slopes(6.0)
assert len(S2) == 1 and abs(S2[0] - 0.996148) < 1e-5, S2
assert len(S6) == 3, S6
LOWS = sorted(float(shoot(m, 6.0)[1][:, 0].min()) for m in S6)
assert abs(LOWS[0] + 2.5948) < 1e-3 and abs(LOWS[1] + 1.2724) < 1e-3 and LOWS[2] == 0.0, LOWS
for got, want in zip(S6, (-1.925728, -1.188247, 1.975844)):
    assert abs(got - want) < 1e-5, S6

ALT = ("Two panels. Left, on the time interval from 0 to 2: one curve rises from angle 0 to angle 1. Right, on the "
       "time interval from 0 to 6: three curves start at angle 0 and all end at angle 1. One swings up to about 2.8 "
       "and comes back down, one swings down to about minus 1.3, up to 1.3 and back to 1, and one swings down to "
       "about minus 2.6 and then rises to 1.")
H_IN = 2.1
COL = ["series1", "series2", "series3"]
DASH = ["solid", "dashed", "dotted"]


@figure("n4-bvp-pendulum", size=(FULL, H_IN), panels=2, aspect="auto", share=False, ratios=(1, 2), alt=ALT)
def pendulum(a, b):
    a.view(-0.25, 2.4, -2.95, 3.2)
    a.axes(0, 2.25, -2.8, 3.0, xlabel="t", ylabel=r"\theta", xticks=[1, 2], yticks=[-2, -1, 1, 2])
    ts, xs = shoot(S2[0], 2.0)
    a.path(list(zip(ts, xs[:, 0])), color=COL[0], width=style.CURVE)
    a.point((2.0, 1.0))
    a.caption = "$b = 2$"
    b.view(-0.5, 6.6, -2.95, 3.2)
    b.axes(0, 6.4, -2.8, 3.0, xlabel="t", ylabel=r"\theta", xticks=[2, 4, 6], yticks=[-2, -1, 1, 2])
    for k, m in enumerate(sorted(S6, key=lambda m: -m)):
        ts, xs = shoot(m, 6.0)
        b.path(list(zip(ts, xs[:, 0])), color=COL[k], width=style.CURVE, dash=DASH[k])
    b.point((6.0, 1.0))
    b.caption = "$b = 6$"
