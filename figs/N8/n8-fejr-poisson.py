"""N8, Chapter 2, fig:fejr-poisson. The Poisson kernels P_r and the Abel means of the square wave, r = 0.8, 0.95.

P_r(t) = (1 - r^2)/(1 - 2r cos t + r^2), with P_r(0) = (1 + r)/(1 - r) = 9 and 39. A_r w(theta) =
(2/pi) arctan(2r sin(theta)/(1 - r^2)) by eq:fejr-square-abel. The program checks the closed form of P_r against
sum r^|n| e^{int}, its mean 1, the closed form of A_r w against (4/pi) sum_{k odd} r^k sin(k theta)/k, and that
|A_r w| < 1.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def P(r, t):
    return (1 - r * r) / (1 - 2 * r * math.cos(t) + r * r)


def Aw(r, x):
    return 2 / PI * math.atan(2 * r * math.sin(x) / (1 - r * r))


M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]
for r, peak in ((0.8, 9), (0.95, 39)):
    assert abs(P(r, 0) - peak) < 1e-9
    for t in (0.3, 2.0):
        assert abs(P(r, t) - (1 + 2 * sum(r ** n * math.cos(n * t) for n in range(1, 2000)))) < 1e-9
        assert abs(Aw(r, t) - 4 / PI * sum(r ** k * math.sin(k * t) / k for k in range(1, 4000, 2))) < 1e-9
    assert abs(sum(P(r, t) for t in MID) / M - 1) < 1e-9
    assert all(abs(Aw(r, t)) < 1 for t in MID)

ALT = ("Two panels. Left: the Poisson kernels for r = 0.8 and r = 0.95, positive bell shaped curves with peaks 9 and "
       "39 at 0, close to 0 away from it. Right: the Abel means of the square wave for the same two values of r, "
       "smooth curves through 0 at the jump that approach -1 and 1 and stay between them.")


@figure("n8-fejr-poisson", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def poisson(left, right):
    left.axes(-PI - 0.1, PI + 0.3, 0, 42, xlabel="t", ylabel="", xticks=[-PI, PI], xticklabels=[r"-\pi", r"\pi"],
              yticks=[9, 39], over=2)
    left.function(lambda t: P(0.8, t), -PI, PI, n=600, color="series1", width=0.9, dash="dashed")
    left.function(lambda t: P(0.95, t), -PI, PI, n=1200, color="series2", width=0.9)
    left.label((0.3, P(0.8, 0.3)), "r = 0.8", pos="right", size="scriptsize", color="series1", gap=3)
    left.label((0.1, 36), "r = 0.95", pos="right", size="scriptsize", color="series2", gap=3)
    left.caption = "$P_r$"
    right.axes(-PI - 0.1, PI + 0.3, -1.3, 1.4, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
               xticklabels=[r"-\pi", r"\pi"], yticks=[-1, 1], over=0.2, zero="")
    right.function(lambda x: Aw(0.8, x), -PI, PI, n=600, color="series1", width=0.9, dash="dashed")
    right.function(lambda x: Aw(0.95, x), -PI, PI, n=900, color="series2", width=0.9)
    right.label((2.2, Aw(0.8, 2.2)), "r = 0.8", pos="below", size="scriptsize", color="series1", gap=4)
    right.label((-1.7, Aw(0.95, -1.7)), "r = 0.95", pos="above", size="scriptsize", color="series2", gap=4)
    right.caption = "$A_r w$"
