"""P2, Chapter 5, fig:cint-wilson (04-cint-proportion.md). The Wilson limits as the roots of a quadratic in p.

For 7 successes in 20 trials, phat = 0.35 and z = 1.96, q(p) = (phat - p)^2 - (z^2/n) p (1 - p). The program finds
its roots by the formula of prop:cint-wilson-solves and asserts them (0.181 and 0.567), checks that q is 0 there,
and computes the Wald interval [0.141, 0.559] that is drawn below the axis.
"""

import math

from mhb.figlib import FULL, figure, style

N, X, Z = 20, 7, 1.959963984540054
PH = X / N


def q(p):
    return (PH - p) ** 2 - Z * Z / N * p * (1 - p)


D = 1 + Z * Z / N
C = (PH + Z * Z / (2 * N)) / D
H = Z / D * math.sqrt(PH * (1 - PH) / N + Z * Z / (4 * N * N))
LO, HI = C - H, C + H
assert abs(q(LO)) < 1e-12 and abs(q(HI)) < 1e-12
assert round(LO, 3) == 0.181 and round(HI, 3) == 0.567
HW = Z * math.sqrt(PH * (1 - PH) / N)
WLO, WHI = PH - HW, PH + HW
assert round(WLO, 3) == 0.141 and round(WHI, 3) == 0.559
S = 100   # q is drawn 100 times higher

ALT = ("An upward parabola q of p on the axis from 0 to 1. It dips below the axis between 0.181 and 0.567, the "
       "Wilson interval, which is marked on the axis. Below the axis a second segment marks the Wald interval from "
       "0.141 to 0.559.")


@figure("p2-cint-wilson", size=(FULL, 2.0), aspect="auto", alt=ALT)
def wilson(a):
    a.axes(0, 1, -4, 12, xlabel="p", ylabel="", xticks=[0, PH, 1], xticklabels=["0", r"\hat p", "1"],
           yticks=(), zero="", over=0.04)
    a.function(lambda p: S * q(p), 0, 0.75, n=300, color="ink", width=style.CURVE)
    a.segment((LO, 0), (HI, 0), color="accent", width=2.0)
    a.label((LO, 0), "0.181", pos="below left", size="footnotesize")
    a.label((HI, 0), "0.567", pos="below right", size="footnotesize")
    a.segment((WLO, -3), (WHI, -3), color="muted", width=style.CURVE, dash="dashed")
    a.label((WHI, -3), "Wald", pos="right", size="footnotesize", math=False)
    a.label((0.72, S * q(0.72)), "q(p)", pos="right", size="footnotesize")
