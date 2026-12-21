"""N4, Chapter 5, fig:lvar-opening. Parametric resonance in y'' + (1 - 0.2 cos 2t) y = 0.

The Mathieu equation with a = 1 and q = 0.1, from y(0) = 1, y'(0) = 0, on [0, 60] by rk4 (12000 steps). The
dashed curve is the free oscillation cos t. The program finds the local maxima of |y|, fits a line to their
logarithms, and checks that the slope is 0.05 to 0.003 (the exponent ln(1.1699)/pi = 0.0499 of the multiplier of
the monodromy matrix, also computed here). The thin envelope is the fitted exponential.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style
from n4kit import rk4

A, Q = 1.0, 0.1
T1, N = 60.0, 12000


def f(t, x):
    return np.array([x[1], -(A - 2 * Q * math.cos(2 * t)) * x[0]])


TS, XS = rk4(f, [1.0, 0.0], 0.0, T1, N)
Y = XS[:, 0]


def monodromy():
    cols = []
    for e in np.eye(2):
        _, xs = rk4(f, e, 0.0, math.pi, 2000)
        cols.append(xs[-1])
    return np.column_stack(cols)


M = monodromy()
RHO = max(abs(np.linalg.eigvals(M)))
MU = math.log(RHO) / math.pi
assert abs(np.trace(M) + 2.0247) < 1e-3 and abs(MU - 0.0499) < 1e-3, (np.trace(M), MU)
AY = np.abs(Y)
PK = [i for i in range(1, N) if AY[i] >= AY[i - 1] and AY[i] > AY[i + 1]]
SLOPE, ICPT = np.polyfit(TS[PK], np.log(AY[PK]), 1)
assert abs(SLOPE - 0.05) < 3e-3, SLOPE
YMAX = float(AY.max())
assert 12 < YMAX < 13, YMAX

ALT = ("A curve that oscillates about the time axis from 0 to 60. Its amplitude starts at 1 and grows steadily to "
       "about " + f"{YMAX:.0f}" + ", inside a thin exponential envelope. A dashed cosine curve of amplitude 1 "
       "oscillates with the same frequency and does not grow.")
H_IN = 2.3


@figure("n4-lvar-opening", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def opening(c):
    top = 13
    c.view(-2.5, 66, -top - 1.5, top + 1.5)
    c.axes(0, 63, -top, top, xlabel="t", ylabel="y", xticks=[20, 40, 60], yticks=[-10, -5, 5, 10], halo=True)
    env = np.exp(ICPT + SLOPE * TS[::40])
    c.path([(float(t), float(e)) for t, e in zip(TS[::40], env)], color="muted", width=style.CTRL)
    c.path([(float(t), -float(e)) for t, e in zip(TS[::40], env)], color="muted", width=style.CTRL)
    c.path([(float(t), math.cos(t)) for t in TS[::10]], color="ink", width=style.CTRL, dash="dashed")
    c.path([(float(t), float(y)) for t, y in zip(TS[::5], Y[::5])], color="accent", width=style.CURVE)
