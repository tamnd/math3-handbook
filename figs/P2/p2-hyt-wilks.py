"""P2, Chapter 6, fig:hyt-wilks (06-hyt-likelihood-ratio.md). The law of -2 log Lambda against chi-squared(1).

For an exponential sample of size n = 10 and H0: lambda = 1, the statistic is -2 log Lambda = 2n(xbar - 1 - log xbar).
The program simulates 20,000 samples under H0 with a fixed seed, draws the histogram of the statistic on [0, 8] in
bins of width 0.25 as a density, and the chi-squared(1) density over it. It asserts that the fraction of values above
3.841 is 0.053 to three digits.
"""

import math
import random

from mhb.figlib import FULL, figure, style

R = random.Random(6)
N, M, W = 10, 20000, 0.25


def stat():
    xbar = sum(R.expovariate(1.0) for _ in range(N)) / N
    return 2 * N * (xbar - 1 - math.log(xbar))


VALS = [stat() for _ in range(M)]
FRAC = sum(v > 3.841 for v in VALS) / M
assert round(FRAC, 3) == 0.053, FRAC
H = [0] * 32
for v in VALS:
    if v < 8:
        H[int(v / W)] += 1
H = [h / (M * W) for h in H]


def chi1(x):
    return math.exp(-x / 2) / math.sqrt(2 * math.pi * x)


ALT = ("A histogram of the likelihood ratio statistic on 0 to 8, tall near 0 and falling fast, with the chi-squared "
       "density with one degree of freedom drawn over it. The curve follows the tops of the bars closely.")


@figure("p2-hyt-wilks", size=(FULL, 2.0), aspect="auto", alt=ALT)
def wilks(a):
    a.axes(0, 8, 0, 1.6, xlabel="x", ylabel="", xticks=[0, 2, 3.841, 6, 8], xticklabels=["0", "2", "3.84", "6", "8"],
           yticks=[0.5, 1, 1.5], zero="", over=0.3)
    for i, h in enumerate(H):
        x0, x1 = i * W, (i + 1) * W
        hh = min(h, 1.6)
        a.path([(x0, 0), (x1, 0), (x1, hh), (x0, hh)], color="muted", width=style.CONSTR, closed=True)
        a.region([(x0, 0), (x1, 0), (x1, hh), (x0, hh)], color="muted", k=style.REGION)
    a.function(chi1, 0.1, 8, n=300, color="accent", width=style.CURVE)
    a.segment((3.841, 0), (3.841, 0.5), color="ink", width=style.CONSTR, dash="dashed")
    a.label((4.6, 0.55), r"\chi^2(1)", pos="right", size="footnotesize", color="accent")
