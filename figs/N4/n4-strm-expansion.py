"""N4, Chapter 8, fig:strm-expansion. Partial sums of the expansion of the tent f(t) = min(t, 1 - t) in the
eigenfunctions phi_k(t) = sqrt(1+t) sin(k pi ln(1+t) / ln 2) of -y'' = lambda y / (1+t)^2 with y(0) = y(1) = 0
(thm:strm-expansion).

The coefficients are c_k = <f, phi_k>_w / <phi_k, phi_k>_w with the weight w = 1/(1+t)^2, and
<phi_k, phi_k>_w = ln 2 / 2.
The program checks the norm, that the largest error of the partial sums decreases for N = 1, 3, 15, and that the error
in the weighted mean for N = 15 is below 0.003.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

L2 = math.log(2.0)
S = np.linspace(0.0, 1.0, 40001)
W = 1 / (1 + S) ** 2
F = np.minimum(S, 1 - S)


def phi(k, t):
    return np.sqrt(1 + t) * np.sin(k * math.pi * np.log(1 + t) / L2)


for k in range(1, 6):
    assert abs(float(np.trapezoid(phi(k, S) ** 2 * W, S)) - L2 / 2) < 1e-9
C = [float(np.trapezoid(F * phi(k, S) * W, S)) / (L2 / 2) for k in range(1, 16)]


def partial(n, t):
    return sum(C[k - 1] * phi(k, t) for k in range(1, n + 1))


NS = [1, 3, 15]
ERR = [float(np.max(np.abs(partial(n, S) - F))) for n in NS]
assert ERR[0] > ERR[1] > ERR[2]
MEAN = math.sqrt(float(np.trapezoid((partial(15, S) - F) ** 2 * W, S)))
assert MEAN < 3e-3

ALT = ("The tent function, which rises from 0 to one half at t = one half and falls back to 0, drawn in grey. Three "
       "partial sums of its expansion are drawn over it: the sum of one term is a smooth hump that misses the corner, "
       "the sum of three terms is closer, and the sum of fifteen terms almost covers the tent, except near the corner.")
H_IN = 2.0
COL = ["series1", "series2", "series3"]
DASH = ["dotted", "dashed", "solid"]
TS = np.linspace(0.0, 1.0, 601)


@figure("n4-strm-expansion", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def expansion(c):
    c.view(-0.08, 1.12, -0.07, 0.6)
    c.axes(0, 1.06, 0, 0.56, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[0.25, 0.5], over=0.04)
    c.path([(0.0, 0.0), (0.5, 0.5), (1.0, 0.0)], color="muted", width=3 * style.CTRL)
    for i, n in enumerate(NS):
        c.path(list(zip(TS.tolist(), partial(n, TS).tolist())), color=COL[i], width=style.VECTOR, dash=DASH[i])
    for i, (x, pos) in enumerate(((0.2, "above left"), (0.2, "below right"), (0.6, "above right"))):
        c.label((x, float(partial(NS[i], np.array([x]))[0])), f"N = {NS[i]}", pos=pos, color=COL[i],
                size="footnotesize")
