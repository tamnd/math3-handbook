"""P2, Chapter 6, fig:hyt-p-uniform (02-hyt-p-values.md). Histograms of 10,000 p-values under the null and under an
alternative.

Each p-value is 1 - Phi(Z) for the one-sided z test, with Z simulated from N(0, 1) (null) or N(2, 1) (alternative),
with a fixed seed. Bars have width 0.05 and show the fraction of p-values in each bin times 20, so a flat histogram has
height 1. The program asserts that the first bin holds about 5 percent of the null p-values and about 64 percent of
the others, as Phi(2 - 1.645) = 0.639.
"""

import math
import random

from mhb.figlib import FULL, figure, style

R = random.Random(2026)
M, BINS = 10000, 20


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def pvalues(shift):
    return [1 - Phi(R.gauss(shift, 1)) for _ in range(M)]


def hist(ps):
    h = [0] * BINS
    for p in ps:
        h[min(int(p * BINS), BINS - 1)] += 1
    return [BINS * c / M for c in h]


H0, H1 = hist(pvalues(0)), hist(pvalues(2))
assert abs(H0[0] / BINS - 0.05) < 0.006
assert abs(H1[0] / BINS - 0.639) < 0.015 and abs(Phi(2 - 1.6448536) - 0.639) < 1e-3

ALT = ("Two histograms of p-values between 0 and 1. Left, under the null: twenty bars all near height 1, a flat shape. "
       "Right, under an alternative: the first bar is about 13 high and the bars fall fast towards 0.")


def bars(a, h, col):
    for i, v in enumerate(h):
        x0, x1 = i / BINS, (i + 1) / BINS
        a.path([(x0, 0), (x1, 0), (x1, v), (x0, v)], color=col, width=style.CONSTR, closed=True)
        a.region([(x0, 0), (x1, 0), (x1, v), (x0, v)], color=col, k=style.REGION)


@figure("p2-hyt-p-uniform", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def p_uniform(a, b):
    a.axes(0, 1, 0, 1.6, xlabel="p", ylabel="", xticks=[0, 0.5, 1], yticks=[1], zero="0", over=0.08)
    bars(a, H0, "ink")
    a.caption = r"null: $\mu = 0$"
    b.axes(0, 1, 0, 14, xlabel="p", ylabel="", xticks=[0, 0.5, 1], yticks=[1, 5, 10], zero="0", over=0.08)
    bars(b, H1, "accent")
    b.caption = r"alternative: $\mu = 2$"
