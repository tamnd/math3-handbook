"""P2, Chapter 5, fig:cint-pivot (02-cint-pivots.md). From the central 95 percent of t(9) to an interval for mu.

Top panel: the t(9) density, with the area between -2.2622 and 2.2622 shaded. The program integrates the density
numerically and asserts that this area is 0.95. Bottom panel: the first column of the sleep data, xbar = 0.75 and
s/sqrt(10) = 0.566, maps the range to the interval [-0.53, 2.03] of ex:cint-drug-one; the program asserts the ends.
"""

import math

from mhb.figlib import FULL, figure, style

K = 9
T9 = 2.2621571627409915
DRUG1 = [0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0.0, 2.0]
XBAR = sum(DRUG1) / 10
S = math.sqrt(sum((x - XBAR) ** 2 for x in DRUG1) / 9)
SE = S / math.sqrt(10)
C = math.exp(math.lgamma((K + 1) / 2) - math.lgamma(K / 2)) / math.sqrt(K * math.pi)


def tdens(t):
    return C * (1 + t * t / K) ** (-(K + 1) / 2)


STEP = 1e-4
AREA = sum(tdens(-T9 + (i + 0.5) * STEP) for i in range(int(2 * T9 / STEP))) * STEP
assert abs(AREA - 0.95) < 1e-3
LO, HI = XBAR - T9 * SE, XBAR + T9 * SE
assert abs(XBAR - 0.75) < 1e-9 and abs(SE - 0.566) < 1e-3
assert round(LO, 2) == -0.53 and round(HI, 2) == 2.03

ALT = ("Top: a bell-shaped t density on the axis from minus 4 to 4, with the central area between minus 2.262 and "
       "2.262 shaded. Bottom: an axis for mu with the interval from minus 0.53 to 2.03 drawn as a thick segment, and "
       "the estimate 0.75 marked by a point.")


@figure("p2-cint-pivot", size=(FULL, 2.4), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def pivot(a, b):
    a.axes(-4, 4, 0, 0.42, xlabel="t", ylabel="", xticks=[-T9, 0, T9], xticklabels=["-2.262", "0", "2.262"],
           yticks=(), origin=(-4, 0), zero="", over=0.2)
    pts = [(-T9 + i * 2 * T9 / 120, 0) for i in range(121)]
    top = [(x, tdens(x)) for x, _ in reversed(pts)]
    a.region(pts + top, color="accent", k=style.REGION)
    a.function(tdens, -4, 4, n=300, color="ink", width=style.CURVE)
    a.label((0, 0.15), "0.95", pos="center", size="footnotesize")
    b.axes(-2, 3, 0, 1, xlabel=r"\mu", ylabel="", xticks=[-2, -1, 0, 1, 2, 3], yticks=(), origin=(-2, 0), zero="",
           over=0.2)
    b.segment((LO, 0.5), (HI, 0.5), color="accent", width=2.0)
    b.point((XBAR, 0.5), color="ink")
    b.label((LO, 0.5), "-0.53", pos="above", size="footnotesize")
    b.label((HI, 0.5), "2.03", pos="above", size="footnotesize")
    b.label((XBAR, 0.5), r"\bar x", pos="below", size="footnotesize")
