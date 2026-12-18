"""P3, Chapter 5, fig:wconv-skorokhod. Quantile functions of standardized binomial laws on one interval (0, 1).

For S binomial with p = 0.3 and n = 5, 20 and 100, the quantile function of X_n = (S - np) / sqrt(np(1-p)) is a
step function on (0, 1). The dashed curve is the normal quantile function. With one uniform U, the variables
F_n^{-1}(U) have the laws of X_n and tend to the normal quantile of U for each U that is not a jump point. The
program checks that the mean gap over a grid of u falls as n grows.
"""

import math
from statistics import NormalDist

from mhb.figlib import FULL, figure

P = 0.3
NS = (5, 20, 100)
U0, U1 = 0.005, 0.995
NQ = NormalDist().inv_cdf


def quantile(n):
    mu, sd = n * P, math.sqrt(n * P * (1 - P))
    cum, xs = [], []
    c = 0.0
    for k in range(n + 1):
        lg = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
        c += math.exp(lg + k * math.log(P) + (n - k) * math.log(1 - P))
        cum.append(c)
        xs.append((k - mu) / sd)

    def q(u):
        for ck, x in zip(cum, xs):
            if ck >= u:
                return x
        return xs[-1]
    return q, cum, xs


GRID = [U0 + (U1 - U0) * (i + 0.5) / 2000 for i in range(2000)]
GAPS = []
for n in NS:
    q, _, _ = quantile(n)
    GAPS.append(sum(abs(q(u) - NQ(u)) for u in GRID) / len(GRID))
assert GAPS[0] > GAPS[1] > GAPS[2]

ALT = ("Three panels over u from 0 to 1, each with a rising staircase and a dashed S-shaped curve from about -2.6 "
       "to 2.6. For n = 5 the staircase has five coarse steps. For n = 20 and n = 100 the steps get finer and hug "
       "the dashed curve.")


@figure("p3-wconv-skorokhod", size=(FULL, 2.0), panels=3, share=False, aspect="auto", alt=ALT)
def skorokhod(*cs):
    for cv, n, g in zip(cs, NS, GAPS):
        _, cum, xs = quantile(n)
        cv.axes(0, 1, -3, 3.4, xlabel="u", ylabel="", xticks=[0.5, 1], yticks=[-2, 0, 2], origin=(0, -3),
                over=0.1)
        pts, prev = [], U0
        for ck, x in zip(cum, xs):
            lo, hi = max(prev, U0), min(ck, U1)
            if hi > lo:
                pts += [(lo, min(max(x, -3), 3.4)), (hi, min(max(x, -3), 3.4))]
            prev = ck
        cv.path(pts, color="accent", width=0.7)
        cv.function(NQ, U0, U1, n=300, color="ink", width=0.7, dash="dashed")
        cv.caption = rf"$n = {n}$, mean gap ${g:.3f}$"
