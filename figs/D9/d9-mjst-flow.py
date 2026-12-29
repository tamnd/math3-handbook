"""D9, Chapter 10, fig:mjst-flow. The flow of the proof of Borell's theorem for the interval I = [-c, c],
c = Phi^{-1}(3/4) = 0.674, and rho = 1/2 on the line. Panel (a): f_t = P_t 1_I on x >= 0 (it is even) for t = 0 (the step, muted), 0.1
(solid), 0.5 (dashed) and 2 (dotted). Panel (b): Psi(t) = E[J(f_t(G), f_t(G'))] for 0 <= t <= 3, with the dashed
line 1/3.

Here f_t(x) = Phi((c - r x)/s) - Phi((-c - r x)/s) with r = e^{-t}, s = sqrt(1 - r^2), and J = Lambda_{1/2} is
computed by the angle formula J(a, b) = ab + (1/(2 pi)) int_0^{arcsin rho} exp(-(u^2 - 2 u v sin w + v^2) /
(2 cos^2 w)) dw with u = Phi^{-1}(a), v = Phi^{-1}(b) and Simpson's rule. Psi(t) is a sum over a grid of step 0.05
on [-8, 8]^2 in the variables (x, y) with the weight of the bivariate density. Psi(0) is the integral of the
density over I x I. The program checks the values of the table in Section 10.4 (to 5e-4), that Psi increases, and
that it stays below 1/3.
"""

import math

import numpy as np

from mhb.figlib import figure, style

RHO = 0.5
SIG = math.sqrt(1 - RHO ** 2)
TH = math.asin(RHO)
C = 0.6744897501960817


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


assert abs(Phi(C) - 0.75) < 1e-14


def inv(p):
    lo, hi = -40.0, 40.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if Phi(mid) < p else (lo, mid)
    return (lo + hi) / 2


def ft(t, x):
    if t == 0:
        return 1.0 if -C <= x <= C else 0.0
    r = math.exp(-t)
    s = math.sqrt(1 - r * r)
    return Phi((C - r * x) / s) - Phi((-C - r * x) / s)


H = 0.05
X = np.array([-8 + k * H for k in range(321)])
DENS = np.exp(-(X[:, None] ** 2 - 2 * RHO * X[:, None] * X[None, :] + X[None, :] ** 2) / (2 * SIG ** 2))
DENS = DENS / (2 * math.pi * SIG) * H * H
NW = 40
WS = np.array([TH * k / NW for k in range(NW + 1)])
SW = np.array([1 if k in (0, NW) else (4 if k % 2 else 2) for k in range(NW + 1)]) * (TH / NW) / 3


def psi(t):
    if t == 0:
        n = 2000
        h = 2 * C / n
        tot = 0.0
        for k in range(n + 1):
            x = -C + k * h
            w = 1 if k in (0, n) else (4 if k % 2 else 2)
            tot += w * phi(x) * (Phi((C - RHO * x) / SIG) - Phi((-C - RHO * x) / SIG))
        return tot * h / 3
    a = np.array([ft(t, x) for x in X])
    u = np.array([inv(p) if 0 < p < 1 else (-40.0 if p <= 0 else 40.0) for p in a])
    tot = np.outer(a, a)
    for w, sw in zip(WS, SW):
        e = -(u[:, None] ** 2 - 2 * u[:, None] * u[None, :] * math.sin(w) + u[None, :] ** 2) / (2 * math.cos(w) ** 2)
        tot = tot + sw / (2 * math.pi) * np.exp(e)
    return float((tot * DENS).sum())


TABLE = {0: 0.27660, 0.1: 0.3024, 0.25: 0.3199, 0.5: 0.3292, 1: 0.3328, 2: 0.3333}
for t, v in TABLE.items():
    assert abs(psi(t) - v) < 5e-4, (t, psi(t), v)

TS = [0.0] + [0.02 * k for k in range(1, 51)] + [1 + 0.1 * k for k in range(1, 21)]
PS = [psi(t) for t in TS]
for p0, p1 in zip(PS, PS[1:]):
    assert p0 < p1 < 1 / 3 + 1e-9, (p0, p1)

XS = [0.02 * k for k in range(151)]
CURVES = [(t, [(x, ft(t, x)) for x in XS]) for t in (0.1, 0.5, 2)]
assert abs(ft(2, 0) - 0.5) < 0.06 and abs(ft(2, 3) - 0.5) < 0.08

ALT = ("Two panels. Left: axes x from 0 to 3 and values from 0 to 1. A muted step equal to 1 from 0 to 0.674 "
       "and 0 after it; a solid curve that starts near 0.9 and falls through the step; a dashed curve that starts "
       "near 0.6 and falls slowly; a dotted curve that is almost flat near one half. Right: axes t from 0 to 3 and Psi from 0.27 to "
       "0.34, the vertical axis starting at 0.27. A curve that starts at a dot at 0.2766, rises fast and bends to approach a dashed horizontal line at "
       "one third.")


YA = 2.0
YB = 30.0
B0 = 0.27


@figure("d9-mjst-flow", size=(5.0, 2.45), panels=2, alt=ALT)
def draw(p, q):
    p.axes(0, 3, 0, 2.2, xlabel="x", ylabel="f_t", xticks=[1, 2, 3], yticks=[1, 2], yticklabels=["0.5", "1"],
           over=0.15)
    p.segment((0, YA), (C, YA), color="muted", width=style.CONSTR)
    p.segment((C, 0), (C, YA), color="muted", width=style.CONSTR)
    p.segment((C, 0), (3, 0), color="muted", width=style.CONSTR)
    dashes = {0.1: None, 0.5: "dashed", 2: "dotted"}
    colors = {0.1: "series1", 0.5: "series2", 2: "ink"}
    for t, pts in CURVES:
        pts = [(x, YA * y) for x, y in pts if x >= 0]
        if dashes[t] is None:
            p.curve(pts, color=colors[t])
        else:
            p.curve(pts, color=colors[t], dash=dashes[t])
    q.axes(0, 3, 0, 2.1, xlabel="t", ylabel=r"\Psi", xticks=[1, 2, 3], yticks=[0.3, 0.9, 1.5, 2.1],
           yticklabels=["0.28", "0.30", "0.32", "0.34"], zero="", over=0.15)
    q.segment((0, YB * (1 / 3 - B0)), (3, YB * (1 / 3 - B0)), color="muted", width=style.CONSTR, dash="dashed")
    q.curve([(t, YB * (v - B0)) for t, v in zip(TS, PS)], color="series1")
    q.point((0, YB * (PS[0] - B0)))
