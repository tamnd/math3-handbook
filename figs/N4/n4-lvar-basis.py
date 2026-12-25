"""N4, Chapter 5, fig:lvar-basis. The Airy functions Ai and Bi, a fundamental system of y'' = t y.

The program integrates y'' = t y by rk4 from t = 0 to 2 and to -8 (2000 steps each way) with the initial values
Ai(0) = 0.355028053887817, Ai'(0) = -0.258819403792807, Bi(0) = 0.614926627446001, Bi'(0) = 0.448288357353826. It
checks Ai(2) = 0.0349241, Bi(2) = 3.29810, the first zeros -2.33811 of Ai and -1.17371 of Bi, and that the Wronskian
Ai Bi' - Ai' Bi equals 1/pi on the whole grid to 1e-9. The dotted curve is the solution with y(0) = 1, y'(0) = 0,
which is pi Bi'(0) Ai - pi Ai'(0) Bi = 1.40834 Ai + 0.81311 Bi.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style
from n4kit import rk4

AI0, AI1 = 0.355028053887817, -0.258819403792807
BI0, BI1 = 0.614926627446001, 0.448288357353826
C1, C2 = math.pi * BI1, -math.pi * AI1
assert abs(C1 - 1.40834) < 1e-5 and abs(C2 - 0.81311) < 1e-5


def f(t, x):
    x = np.asarray(x, float)
    out = np.empty_like(x)
    out[0::2] = x[1::2]
    out[1::2] = t * x[0::2]
    return out


X0 = [AI0, AI1, BI0, BI1, 1.0, 0.0]
TP, XP = rk4(f, X0, 0.0, 2.0, 2000)
TM, XM = rk4(f, X0, 0.0, -8.0, 2000)
TS = np.concatenate([TM[::-1], TP[1:]])
XS = np.concatenate([XM[::-1], XP[1:]])
AI, BI, Y = XS[:, 0], XS[:, 2], XS[:, 4]
W = XS[:, 0] * XS[:, 3] - XS[:, 1] * XS[:, 2]
assert np.max(np.abs(W - 1 / math.pi)) < 1e-9
assert abs(XP[-1, 0] - 0.0349241) < 1e-6 and abs(XP[-1, 2] - 3.29810) < 1e-4
assert np.max(np.abs(Y - (C1 * AI + C2 * BI))) < 1e-9


def zeros(col):
    out = []
    for k in range(len(TM) - 1):
        a, b = XM[k, col], XM[k + 1, col]
        if a * b < 0:
            out.append(float(TM[k] + (TM[k + 1] - TM[k]) * a / (a - b)))
    return out


ZA, ZB = zeros(0), zeros(2)
assert abs(ZA[0] + 2.33811) < 1e-4 and abs(ZB[0] + 1.17371) < 1e-4, (ZA[0], ZB[0])
ALL = sorted([(z, "a") for z in ZA] + [(z, "b") for z in ZB])
assert all(p[1] != q[1] for p, q in zip(ALL, ALL[1:]))

ALT = ("Three curves over t from minus 8 to 2. For negative t the solid curve Ai and the dashed curve Bi oscillate "
       "with small amplitude and zeros that alternate and come closer toward the left. For positive t the solid "
       "curve decays toward 0 and the dashed curve rises steeply. A dotted curve passes through height 1 at t = 0; "
       "to the right it also rises, to the left it oscillates with a larger amplitude.")
H_IN = 2.3
YT = 2.0


def clip(ts, ys):
    return [(float(t), float(y)) for t, y in zip(ts, ys) if y <= YT + 0.4]


@figure("n4-lvar-basis", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def basis(c):
    c.view(-8.6, 2.7, -1.0, 2.6)
    c.axes(-8, 2, -0.8, 2.0, xlabel="t", ylabel="y", xticks=[-8, -6, -4, -2, 2], yticks=[-0.5, 0.5, 1, 1.5, 2], halo=True)
    c.path(clip(TS[::4], Y[::4]), color="ink", width=style.CTRL, dash="dotted")
    c.path(clip(TS[::4], BI[::4]), color="series2", width=style.VECTOR, dash="dashed")
    c.path(clip(TS[::4], AI[::4]), color="series1", width=style.CURVE)
    c.label((1.4, 0.15), r"\mathrm{Ai}", pos="above", color="series1", size="footnotesize")
    c.label((1.55, 2.0), r"\mathrm{Bi}", pos="left", color="series2", size="footnotesize")
