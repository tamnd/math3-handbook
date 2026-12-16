"""P2, Chapter 7, fig:conj-predictive (06-conj-predictive.md). The beta-binomial predictive law beside the plug-in.

The posterior after 14 of 20 is Beta(16, 8). The predictive law of the germinations in 10 new seeds is
BetaBin(10, 16, 8); the plug-in law is Bin(10, 0.7). The program asserts the means 6.67 and 7, the variances 3.02 and
2.10, and P(at least 8) = 0.339 against 0.383.
"""

import math

from conjkit import betabin_pmf

from mhb.figlib import FULL, figure, style

M = 10
PRED = [betabin_pmf(j, M, 16, 8) for j in range(M + 1)]
PLUG = [math.comb(M, j) * 0.7 ** j * 0.3 ** (M - j) for j in range(M + 1)]
mean = sum(j * q for j, q in enumerate(PRED))
var = sum(j * j * q for j, q in enumerate(PRED)) - mean ** 2
assert abs(sum(PRED) - 1) < 1e-12 and round(mean, 2) == 6.67 and round(var, 2) == 3.02
assert round(10 * 0.7 * 0.3, 2) == 2.10
assert round(sum(PRED[8:]), 3) == 0.339 and round(sum(PLUG[8:]), 3) == 0.383
assert all(PRED[j] > PLUG[j] for j in range(5)) and PRED[7] < PLUG[7] and PRED[8] < PLUG[8]

ALT = ("Paired bars for 0 to 10 germinations. The dark bars of the predictive law peak at 7 and spread wider; the "
       "light bars of the binomial law peak at 7 and are taller there and at 8.")


@figure("p2-conj-predictive", size=(FULL, 2.0), aspect="auto", alt=ALT)
def predictive(a):
    a.axes(-0.6, 10.6, 0, 30, xlabel="j", ylabel="", xticks=list(range(11)), yticks=[10, 20],
           yticklabels=["0.1", "0.2"], origin=(-0.6, 0), zero="", over=0.5)
    for j in range(M + 1):
        p, q = 100 * PLUG[j], 100 * PRED[j]
        a.region([(j - 0.38, 0), (j - 0.02, 0), (j - 0.02, q), (j - 0.38, q)], color="accent",
                 k=style.REGION_STRONG, edge="accent", width=style.CTRL)
        a.region([(j + 0.02, 0), (j + 0.38, 0), (j + 0.38, p), (j + 0.02, p)], color="light", k=style.REGION,
                 edge="muted", width=style.CONSTR)
