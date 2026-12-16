"""P2, Chapter 9, fig:boot-intervals (04-boot-intervals.md). Four bootstrap intervals for the mean of the sleep data.

B = 2000 bootstrap samples of the sleep data (numpy generator, seed 2026) give the means x-bar* and the studentized
values (x-bar* - x-bar)/(s*/sqrt(n)). The histogram is that of the means, in bins of width 0.1. Below it are the 95
percent normal, percentile, basic and bootstrap-t intervals, with quantiles of the empirical law of the replicates
(the smallest value v with at least a fraction p of the replicates at most v), and Student's t interval for
comparison, with t_{9, 0.025} = 2.262. The program checks the endpoints given in the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

X = np.array([1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4])
N = 10
XB = X[np.random.default_rng(2026).integers(0, N, (2000, N))]
M = XB.mean(axis=1)
SB = XB.std(axis=1, ddof=1)
XBAR, S = X.mean(), X.std(ddof=1)
SE = M.std(ddof=1)


def q(v, p):
    return float(np.quantile(v, p, method="inverted_cdf"))


T = (M - XBAR) / (SB / math.sqrt(N))
ROWS = [("normal", XBAR - 1.96 * SE, XBAR + 1.96 * SE),
        ("percentile", q(M, 0.025), q(M, 0.975)),
        ("basic", 2 * XBAR - q(M, 0.975), 2 * XBAR - q(M, 0.025)),
        ("bootstrap-t", XBAR - q(T, 0.975) * S / math.sqrt(N), XBAR - q(T, 0.025) * S / math.sqrt(N)),
        ("Student t", XBAR - 2.262 * S / math.sqrt(N), XBAR + 2.262 * S / math.sqrt(N))]
WANT = [(0.85, 2.31), (0.96, 2.42), (0.74, 2.20), (0.93, 3.05), (0.70, 2.46)]
for (_, lo, hi), (wl, wh) in zip(ROWS, WANT):
    assert abs(lo - wl) < 0.005 and abs(hi - wh) < 0.005, (lo, hi)
assert abs(SE - 0.371) < 0.0005

ALT = ("A histogram of 2000 bootstrap means of the sleep data, from about 0.7 to 3, skewed to the right. Below it "
       "five horizontal bars: the normal interval from 0.85 to 2.31, the percentile interval from 0.96 to 2.42, the "
       "basic interval from 0.74 to 2.20, the bootstrap-t interval from 0.93 to 3.05, which reaches farthest to the "
       "right, and Student's t interval from 0.70 to 2.46.")


@figure("p2-boot-intervals", size=(FULL, 2.6), aspect="auto", alt=ALT)
def intervals(a):
    a.axes(-0.3, 3.3, -1.55, 1.3, xlabel=r"\mu", ylabel="", xticks=[0.5, 1, 1.5, 2, 2.5, 3], yticks=[],
           origin=(-0.3, -1.55), zero="")
    edges = np.arange(0.5, 3.31, 0.1)
    h, _ = np.histogram(M, bins=edges)
    for x0, x1, c in zip(edges, edges[1:], h / (len(M) * 0.1)):
        if c > 0:
            a.region([(x0, 0), (x1, 0), (x1, c), (x0, c)], color="accent", k=0.7, edge="accent", width=style.CTRL)
    a.segment((0.5, 0), (3.3, 0), color="muted", width=style.CTRL)
    for i, (name, lo, hi) in enumerate(ROWS):
        y = -0.25 - 0.28 * i
        col = "muted" if name == "Student t" else "ink"
        a.segment((lo, y), (hi, y), color=col, width=style.CURVE)
        a.point((lo, y), color=col, r=1.2)
        a.point((hi, y), color=col, r=1.2)
        a.text((lo - 0.05, y), name, pos="left", size="scriptsize")
    a.segment((XBAR, -1.45), (XBAR, 1.2), color="ink", width=style.CTRL, dash="dashed")
