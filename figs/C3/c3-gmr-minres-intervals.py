"""C3, Chapter 11, fig:gmr-minres-intervals. MINRES on A = diag(-linspace(1, 2, 100), linspace(1, 2, 100)) with
b = (1, ..., 1)/sqrt(200), as in the Go test TestMINRES.

(a) The polynomial q_6(x) = T_3((5 - 2x^2)/3)/T_3(5/3) of prop:gmr-minres-intervals on [-2.05, 2.05], with the two
intervals [-2, -1] and [1, 2] marked; the program checks that |q_6| <= 1/T_3(5/3) = 0.074 = 2 (1/3)^3/(1 +
(1/3)^6) on them. (b) The MINRES residuals, which agree with GMRES to 1e-12, the bound 2 (1/3)^floor(k/2), and
MINRES on diag(linspace(1, 2, 200)) for comparison. The program checks the agreement, the bound, that MINRES
needs 26 steps to reduce the residual by 1e-6 on the two intervals and 8 steps on [1, 2]."""

import math

import numpy as np

from _arn import cheb, ylog_axes
from _gmr import first_below, gmres, minres
from mhb.figlib import WIDE, figure

LAM = np.concatenate([-np.linspace(1, 2, 100), np.linspace(1, 2, 100)])
B = np.ones(200) / math.sqrt(200)
RM, _ = minres(lambda x: LAM * x, B, 60, 1e-13)
RG, _ = gmres(lambda x: LAM * x, B, 200, 60, 1e-13)
K = min(len(RM), len(RG))
assert abs(RM[:K] - RG[:K]).max() < 1e-12
assert all(RM[k] <= 2 * (1 / 3) ** (k // 2) * RM[0] for k in range(len(RM)))
POS = np.linspace(1, 2, 200)
RP, _ = minres(lambda x: POS * x, B, 60, 1e-13)
assert first_below(RM, 1e-6) == 26 and first_below(RP, 1e-6) == 8


def q6(x):
    return cheb(3, (5 - 2 * x * x) / 3) / cheb(3, 5 / 3)


TOP = 1 / cheb(3, 5 / 3)
assert abs(TOP - 2 * (1 / 3) ** 3 / (1 + (1 / 3) ** 6)) < 1e-12 and abs(TOP - 0.074) < 1e-3
assert max(abs(q6(x)) for x in np.linspace(1, 2, 1001)) <= TOP + 1e-12

ALT = ("Two panels. (a) The polynomial q_6 on [-2.05, 2.05]: it equals 1 at 0, is even, and oscillates with small "
       "amplitude on the two marked intervals [-2, -1] and [1, 2]. (b) On a log scale against k from 0 to 30: the "
       "MINRES residual on the two intervals falls in steps of two below the staircase bound 2 (1/3)^{k/2}; MINRES "
       "on [1, 2] alone falls much faster, below 10^{-6} after 8 steps.")


@figure("c3-gmr-minres-intervals", size=(WIDE, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def minres_fig(a, b):
    a.axes(-2.3, 2.3, -0.3, 1.1, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1], origin=(0, 0),
           zero="0", grid=False, over=0.2)
    for lo, hi in ((-2, -1), (1, 2)):
        a.region([(lo, -0.06), (hi, -0.06), (hi, 0.06), (lo, 0.06)], color="accent", k=0.8)
    xs = np.linspace(-2.05, 2.05, 411)
    a.polyline([(x, q6(x)) for x in xs], color="ink", width=0.9)
    a.label((0.15, 0.95), "q_6", pos="right", size="footnotesize")
    ylog_axes(b, 0, 31, -12, 0.6, "k", "", [0, 10, 20, 30], [-12, -8, -4, 0], over=0.3)
    b.polyline([(k, math.log10(v)) for k, v in enumerate(RM) if k <= 30], color="accent", width=1.0)
    b.polyline([(k, math.log10(2) + (k // 2) * math.log10(1 / 3)) for k in range(31)], color="muted", width=0.7,
               dash="dashed")
    b.polyline([(k, math.log10(v)) for k, v in enumerate(RP)], color="ink", width=0.9)
    b.label((8, math.log10(RP[8])), "[1, 2]", pos="right", size="footnotesize", math=False)
