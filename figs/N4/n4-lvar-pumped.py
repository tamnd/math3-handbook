"""N4, Chapter 5, fig:lvar-pumped. A stable and an unstable solution of the Mathieu equation.

Both start at y(0) = 1, y'(0) = 0 and run on [0, 6 pi] by rk4 (6000 steps). Solid: a = -0.1, q = 0.5, where the
program finds the trace 1.762 of the monodromy matrix (2000 steps) and checks that |y| stays below 3. Dashed:
a = -0.1, q = 0.4, with the trace 2.232 and the multiplier 1.611, and the solution grows past 10.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style
from n4kit import rk4


def field(a, q):
    def f(t, x):
        return np.array([x[1], -(a - 2 * q * math.cos(2 * t)) * x[0]])
    return f


def trace(a, q):
    f = field(a, q)
    return rk4(f, [1.0, 0.0], 0.0, math.pi, 2000)[1][-1][0] + rk4(f, [0.0, 1.0], 0.0, math.pi, 2000)[1][-1][1]


TR_S, TR_U = trace(-0.1, 0.5), trace(-0.1, 0.4)
assert abs(TR_S - 1.762) < 1e-3 and abs(TR_U - 2.232) < 1e-3, (TR_S, TR_U)
RHO = (TR_U + math.sqrt(TR_U ** 2 - 4)) / 2
assert abs(RHO - 1.611) < 1e-3
TS, YS = rk4(field(-0.1, 0.5), [1.0, 0.0], 0.0, 6 * math.pi, 6000)
_, YU = rk4(field(-0.1, 0.4), [1.0, 0.0], 0.0, 6 * math.pi, 6000)
S, U = YS[:, 0], YU[:, 0]
assert float(np.max(np.abs(S))) < 3 and float(np.max(np.abs(U))) > 10, (np.max(np.abs(S)), np.max(np.abs(U)))
UMAX = float(np.max(U))

ALT = ("Over t from 0 to 6 pi: a solid curve that stays between about minus 1.5 and 1.6 and oscillates slowly with a "
       "fast ripple, and a dashed curve that starts at the same point and grows to about " + f"{UMAX:.0f}" + ".")
H_IN = 2.2


@figure("n4-lvar-pumped", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def pumped(c):
    top = 12
    c.view(-0.8, 21.2, -3.2, top + 1.2)
    c.axes(0, 6 * math.pi + 1.0, -2.5, top, xlabel="t", ylabel="y",
           xticks=[2 * math.pi, 4 * math.pi, 6 * math.pi], xticklabels=[r"2\pi", r"4\pi", r"6\pi"],
           yticks=[-2, 2, 4, 6, 8, 10], halo=True)
    c.path([(float(t), float(u)) for t, u in zip(TS[::5], U[::5]) if u < top + 1], color="series2",
           width=style.VECTOR, dash="dashed")
    c.path([(float(t), float(s)) for t, s in zip(TS[::5], S[::5])], color="series1", width=style.CURVE)
