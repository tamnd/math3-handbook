"""P2, Chapter 5, fig:cint-chi-squared (02-cint-pivots.md). The chi-squared cut points and the interval for sigma^2.

Left: the chi-squared(9) density (drawn 100 times higher, as the vertical axis has no scale), with the tails of mass 0.025 below 2.700 and above 19.023. The program integrates
the density numerically and asserts both tail masses. Right: for the sleep differences, s^2 = 1.513, so
9 s^2 / 19.023 and 9 s^2 / 2.700 give the interval [0.716, 5.042] for sigma^2; the program asserts the ends.
"""

import math

from mhb.figlib import FULL, figure, style

K = 9
LOW, HIGH = 2.7003895, 19.0227678
DIFF = [1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4]
M = sum(DIFF) / 10
S2 = sum((d - M) ** 2 for d in DIFF) / 9
LOG_C = -(K / 2) * math.log(2) - math.lgamma(K / 2)


def dens(x):
    return math.exp(LOG_C + (K / 2 - 1) * math.log(x) - x / 2) if x > 0 else 0.0


def mass(a, b, n=20000):
    h = (b - a) / n
    return sum(dens(a + (i + 0.5) * h) for i in range(n)) * h


assert abs(mass(0, LOW) - 0.025) < 2e-4
assert abs(mass(HIGH, 80) - 0.025) < 2e-4
LO, HI = 9 * S2 / HIGH, 9 * S2 / LOW
assert abs(S2 - 1.513) < 1e-3
assert round(LO, 3) == 0.716 and round(HI, 3) == 5.042

ALT = ("Left: a skewed chi-squared density with 9 degrees of freedom on the axis from 0 to 25, with small shaded tails "
       "below 2.70 and above 19.02. Right: an axis for sigma squared from 0 to 6 with the interval from 0.716 to 5.042 "
       "drawn as a thick segment and the estimate 1.513 marked near its left end.")


@figure("p2-cint-chi-squared", size=(FULL, 1.8), panels=2, share=False, aspect="auto", alt=ALT)
def chi_squared(a, b):
    a.axes(0, 25, 0, 11, xlabel="x", ylabel="", xticks=[LOW, 9, HIGH], xticklabels=["2.70", "9", "19.02"],
           yticks=(), zero="0", over=1)
    for x0, x1 in ((0.001, LOW), (HIGH, 25)):
        pts = [(x0 + i * (x1 - x0) / 60, 0) for i in range(61)]
        a.region(pts + [(x, 100 * dens(x)) for x, _ in reversed(pts)], color="accent", k=style.REGION_STRONG)
    a.function(lambda x: 100 * dens(x), 0.001, 25, n=300, color="ink", width=style.CURVE)
    a.caption = r"$\chi^2(9)$"
    b.axes(0, 6, 0, 1, xlabel=r"\sigma^2", ylabel="", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=(), zero="", over=0.3)
    b.segment((LO, 0.5), (HI, 0.5), color="accent", width=2.0)
    b.point((S2, 0.5), color="ink")
    b.label((S2, 0.5), "s^2", pos="above", size="footnotesize")
    b.label((LO, 0.5), "0.716", pos="below", size="footnotesize")
    b.label((HI, 0.5), "5.042", pos="below", size="footnotesize")
    b.caption = r"interval for $\sigma^2$"
