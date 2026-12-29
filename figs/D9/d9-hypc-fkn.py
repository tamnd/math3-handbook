"""D9, Chapter 6, fig:hypc-fkn. For f = sgn(t x_1 + x_2 + ... + x_101) with odd t = 1, 3, ..., 45: the distance
Pr[f != x_1] against eps = 1 - W^1[f], on logarithmic scales, with the lines 14 eps (dashed) and eps/4 (solid).

With Y the sum of the 100 small terms, hat f(1) = Pr[|Y| < t], hat f(j) = Pr[Y' = t] for the sum Y' of 99 signs,
and Pr[f != x_1] = (1 - hat f(1))/2. All values are exact sums of binomial coefficients. The program checks that
every dot lies below the dashed line, that the ratio to eps/4 falls with t, and that it is below 1.15 for t >= 21.
"""

import math

from mhb.figlib import figure, style

M = 100
TS = list(range(1, 46, 2))


def point(t):
    f1 = sum(math.comb(M, k) for k in range(M + 1) if abs(2 * k - M) < t) / 2 ** M
    fj = math.comb(M - 1, (M - 1 + t) // 2) / 2 ** (M - 1)
    return 1 - f1 * f1 - M * fj * fj, (1 - f1) / 2


DOTS = [point(t) for t in TS]
ratios = [d / (e / 4) for e, d in DOTS]
assert all(d <= 14 * e for e, d in DOTS)
assert all(a > b for a, b in zip(ratios, ratios[1:]))
assert all(r < 1.15 for t, r in zip(TS, ratios) if t >= 21) and ratios[TS.index(19)] > 1.15
assert abs(DOTS[TS.index(21)][0] - 0.0616356) < 5e-7 and abs(DOTS[TS.index(21)][1] - 0.0176001) < 5e-7
assert min(e for e, _ in DOTS) > 1e-6 and min(d for _, d in DOTS) > 1e-6 and max(e for e, _ in DOTS) < 1

LX, HX = -6, 0
TICKX = [-6, -5, -4, -3, -2, -1, 0]
TICKY = [-7, -6, -5, -4, -3, -2, -1, 0]


def lab(k):
    return "10^{%d}" % k if k else "1"


ALT = ("Twenty-three dots and two parallel lines on logarithmic scales. The horizontal axis is epsilon from 10 to "
       "the -6 up to 1, the vertical axis is the distance from 10 to the -7 up to 1. The dashed line 14 epsilon lies "
       "high above the dots. The solid line epsilon over 4 runs through the dots at the lower left, and the dots at "
       "the upper right lie a little above it.")


@figure("d9-hypc-fkn", size=(3.8, 2.6), aspect="auto", alt=ALT)
def fkn(c):
    c.axes(LX, HX, -7, 0, xlabel=r"\varepsilon", ylabel=r"\Pr[f \ne x_1]", xticks=TICKX, yticks=TICKY,
           xticklabels=[lab(k) for k in TICKX], yticklabels=[lab(k) for k in TICKY], over=0.3, origin=(LX, -7),
           zero="")
    top = math.log10(1 / 28)
    c.curve([(LX, LX + math.log10(14)), (top, top + math.log10(14))], color="series2", width=style.CURVE,
            dash="dashed")
    c.curve([(LX, LX + math.log10(0.25)), (HX, HX + math.log10(0.25))], color="series1", width=style.CURVE)
    for e, d in DOTS:
        c.point((math.log10(e), math.log10(d)))
    c.label((-4.2, -4.2 + math.log10(14) + 0.25), r"14 \varepsilon", pos="above left", size="footnotesize", halo=True)
    c.label((-4.6, -4.6 + math.log10(0.25) - 0.25), r"\varepsilon / 4", pos="below right", size="footnotesize",
            halo=True)
