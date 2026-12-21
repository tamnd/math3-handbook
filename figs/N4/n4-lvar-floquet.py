"""N4, Chapter 5, fig:lvar-floquet. A Floquet solution y = e^{mu t} p(t) of y'' + (-0.2 - cos 2t) y = 0.

The Mathieu equation with a = -0.2 and q = 0.5, period pi. The program computes M by rk4 (2000 steps), checks the
multipliers 2.531 and 0.395, takes the eigenvector of 2.531 scaled to (1, 0.447), and solves from it on [0, 3 pi]
(6000 steps). It checks that p(t) = e^{-mu t} y(t) with mu = ln(2.531)/pi = 0.296 has the period pi to 1e-6.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style
from n4kit import rk4

A, Q = -0.2, 0.5


def f(t, x):
    k = A - 2 * Q * math.cos(2 * t)
    return np.array([x[1], -k * x[0]])


cols = [rk4(f, e, 0.0, math.pi, 2000)[1][-1] for e in np.eye(2)]
M = np.column_stack(cols)
W, V = np.linalg.eig(M)
assert np.max(np.abs(W.imag)) == 0
W, V = W.real, V.real
k = int(np.argmax(W))
RHO = float(W[k])
assert abs(RHO - 2.531) < 1e-3 and abs(float(W[1 - k]) - 0.395) < 1e-3
X0 = V[:, k] / V[0, k]
assert abs(X0[1] - 0.447) < 1e-3, X0
MU = math.log(RHO) / math.pi
assert abs(MU - 0.296) < 1e-3
TS, XS = rk4(f, X0, 0.0, 3 * math.pi, 6000)
Y = XS[:, 0]
P = np.exp(-MU * TS) * Y
for j in range(1, 3):
    assert np.max(np.abs(P[2000 * j:2000 * (j + 1) + 1] - P[:2001])) < 1e-6
YMAX = float(np.max(np.abs(Y)))
assert 15 < YMAX < 18, YMAX
assert 0.95 < float(P.min()) and float(P.max()) < 1.65

ALT = ("Over t from 0 to 3 pi: a solid curve that oscillates and grows, reaching about " + f"{YMAX:.0f}" + " at "
       "the end, and a dashed curve between about 1 and 1.6 that repeats the same shape in each interval of "
       "length pi. Dotted vertical lines mark pi, 2 pi and 3 pi.")
H_IN = 2.2


@figure("n4-lvar-floquet", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def floquet(c):
    c.view(-0.6, 10.2, -1.5, 18.5)
    c.axes(0, 3 * math.pi, 0, 17, xlabel="t", ylabel="y", xticks=[math.pi, 2 * math.pi, 3 * math.pi],
           xticklabels=[r"\pi", r"2\pi", r"3\pi"], yticks=[5, 10, 15], halo=True)
    for j in (1, 2, 3):
        c.segment((j * math.pi, 0), (j * math.pi, 17), color="light", width=style.CTRL, dash="dotted")
    c.path([(float(t), float(p)) for t, p in zip(TS[::10], P[::10])], color="ink", width=style.VECTOR,
           dash="dashed")
    c.path([(float(t), float(y)) for t, y in zip(TS[::10], Y[::10])], color="accent", width=style.CURVE)
    c.label((1.2, float(P[800]) + 0.3), "p(t)", pos="above", size="footnotesize", halo=True)
    c.label((8.6, float(Y[5480])), "y(t)", pos="left", color="accent", size="footnotesize", halo=True)
