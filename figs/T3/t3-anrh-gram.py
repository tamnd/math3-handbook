"""T3, Chapter 12, fig:anrh-gram. The function Z(t) near the first failure of Gram's law, with the Gram points g_124 to g_129.

The program checks that there is no zero between g_125 and g_126 and that there are two between g_126 and g_127."""

import numpy as np

from _anrh import gram, hardy
from _anzf import zeros
from mhb.figlib import FULL, figure

N = range(124, 130)
P = [gram(n) for n in N]
A, B = P[0] - 0.6, P[-1] + 0.6
G = [float(g) for g in zeros(A, B, 0.01)]
COUNT = [sum(1 for g in G if a < g < b) for a, b in zip(P, P[1:])]
assert COUNT == [1, 0, 2, 1, 1], COUNT
assert np.allclose([hardy(P[k])[0] for k in (1, 2, 3, 4)], [-7.0032, -0.0276, -1.4283, 1.9804], atol=1e-4)
T = np.linspace(A, B, 500)
Z = hardy(T)
ALT = ("The graph of Z(t) for t from 278.5 to 288. Vertical dashed lines mark the Gram points 124 to 129. The curve dips to about minus 7 "
       "at Gram point 125 and comes back to the axis just after Gram point 126, where a small hill with two circles, two zeros, follows. "
       "Then the curve goes on with one zero in each interval.")


@figure("t3-anrh-gram", size=(FULL, 2.8), aspect="auto", alt=ALT)
def gram_figure(c):
    lo, hi = float(np.floor(Z.min())), float(np.ceil(Z.max()))
    c.axes(A, B, lo, hi, xlabel="t", ylabel="Z(t)", xticks=(), yticks=[-8, -4, 4, 8] if hi >= 8 else [-8, -4, 4], origin=(A, 0), over=0.2,
           zero="0")
    for n, g in zip(N, P):
        c.segment((g, lo), (g, hi), color="muted", dash="dashed", width=0.6)
        c.label((g, lo), f"g_{{{n}}}", pos="below", size="footnotesize")
    c.curve(list(zip(T, Z)), color="series1", width=1.2)
    for g in G:
        c.point((g, 0), color="ink", hollow=True, r=1.8)
