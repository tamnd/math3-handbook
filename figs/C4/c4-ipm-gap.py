"""C4, Chapter 9, fig:ipm-gap. The duality measure mu_k = <x_k, s_k>/n against k on the diet problem of Chapter 5 for
the short-step method and for Mehrotra's predictor-corrector method.

The short-step method starts at the point of the central path with mu = 1 (from _c4ipm.central_point), uses
theta = 0.4 and sigma = 1 - 0.4/sqrt 5 = 0.821, and takes 94 steps to mu < 10^-8 (TestShortStep); the bound
2.5 sqrt(5) log(10^8) of thm:ipm-short-step is 103. Mehrotra's method starts at x = s = e, y = 0, so mu_0 = 1 too,
and reaches mu = 4.9 10^-11 in 6 steps (TestDiet); from the third step mu falls by the factor 100 at each step,
the effect of the step 0.99 to the boundary."""

import math

from _c4ipm import DIET, central_point, primal_dual, short_step
from mhb.figlib import WIDE, figure

A, B, C = DIET
x, y, s = central_point(A, B, C, 1.0)
SS = short_step(A, B, C, x, y, s, 0.4, 1e-8)
PD = primal_dual(A, B, C)
assert len(SS) - 1 == 94 and 94 <= 2.5 * math.sqrt(5) * math.log(1e8) < 104
assert all(abs(mu - (1 - 0.4 / math.sqrt(5)) ** k) < 1e-9 * mu for k, (_, _, mu) in enumerate(SS))
assert len(PD) - 1 == 6 and PD[0][3] == 1 and abs(PD[-1][3] - 4.9e-11) < 1e-12
assert all(abs(PD[k + 1][3] / PD[k][3] - 0.01) < 1e-3 for k in range(2, 6))
LS = [(k, math.log10(mu)) for k, (_, _, mu) in enumerate(SS)]
LP = [(k, math.log10(r[3])) for k, r in enumerate(PD)]

ALT = ("A plot of the duality measure on a logarithmic scale, from 1 down to 10^-11, against the step k from 0 to "
       "100. The short-step method gives a straight line of slowly falling dots that reaches 10^-8 at k = 94. "
       "Mehrotra's method gives a steep line of seven dots at the left edge that reaches 10^-10 by k = 6.")


@figure("c4-ipm-gap", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def gap(c):
    c.view(-8, 106, -11.8, 1.0)
    c.axes(0, 100, -11, 0, xlabel="k", ylabel="", origin=(0, -11), zero="", over=3,
           xticks=[0, 20, 40, 60, 80, 100], yticks=[-10, -8, -6, -4, -2, 0],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"])
    for yv in (-10, -8, -6, -4, -2, 0):
        c.segment((0, yv), (100, yv), color="light", width=0.3)
    c.polyline(LS, color="series1", width=0.8)
    c.polyline(LP, color="series2", width=0.8)
    for p in LP:
        c.point(p, color="series2", r=1.4)
    c.point(LS[-1], color="series1", r=1.4)
    c.label((60, LS[60][1]), r"\text{short step}", pos="above right", color="series1", size="footnotesize")
    c.label(LP[4], r"\text{Mehrotra}", pos="right", color="series2", size="footnotesize")
