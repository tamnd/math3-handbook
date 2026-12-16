"""P2, Chapter 9, fig:boot-correlation (03-boot-standard-error.md). The bootstrap law of a correlation of 15 pairs.

Fifteen pairs are simulated from the bivariate normal law with means 0, variances 1 and correlation 0.6 (numpy
generator, seed 15). A bootstrap sample draws 15 pairs with replacement, so each pair keeps its two coordinates. The
right panel is the histogram of r* for B = 2000 bootstrap samples (seed 16), in bins of width 0.05. The program
prints nothing; it checks r = 0.569 for this sample, that the bootstrap law is skewed to the left (the mean of r* is
below the median), and that the bootstrap standard error 0.202 is within 0.03 of the normal theory value (1 - r^2)/sqrt(n).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N, RHO = 15, 0.6
rng = np.random.default_rng(15)
Z = rng.standard_normal((N, 2))
XY = np.column_stack([Z[:, 0], RHO * Z[:, 0] + math.sqrt(1 - RHO ** 2) * Z[:, 1]])


def corr(p):
    return float(np.corrcoef(p[:, 0], p[:, 1])[0, 1])


R = corr(XY)
IDX = np.random.default_rng(16).integers(0, N, (2000, N))
RS = np.array([corr(XY[i]) for i in IDX])
SE = float(RS.std(ddof=1))
assert abs(R - 0.569) < 0.0005, R
assert RS.mean() < np.median(RS)
assert abs(SE - 0.202) < 0.0005 and abs(SE - (1 - R * R) / math.sqrt(N)) < 0.03, SE

ALT = ("Left: a scatter of 15 points rising from lower left to upper right. Right: a histogram of 2000 bootstrap "
       "correlations between about minus 0.7 and 0.95, with a peak near 0.65 and a long tail to the left. A dashed "
       "line marks the sample correlation 0.569.")


@figure("p2-boot-correlation", size=(FULL, 2.0), panels=2, share=False, ratios=(1, 1.4), aspect="auto", alt=ALT)
def correlation(a, b):
    a.axes(-2.5, 2.5, -2.5, 2.5, xlabel="x", ylabel="y", xticks=[-2, 0, 2], yticks=[-2, 0, 2], origin=(-2.5, -2.5),
           zero="")
    for x, y in XY:
        a.point((float(x), float(y)), color="accent", r=1.5)
    edges = np.arange(-0.7, 1.001, 0.05)
    h, _ = np.histogram(RS, bins=edges)
    d = h / (len(RS) * 0.05)
    b.axes(-0.7, 1.0, 0, 2.6, xlabel=r"r^*", ylabel="", xticks=[-0.5, 0, 0.5, 1.0], yticks=[1, 2],
           origin=(-0.7, 0), zero="")
    for x0, x1, hgt in zip(edges, edges[1:], d):
        if hgt > 0:
            b.region([(x0, 0), (x1, 0), (x1, hgt), (x0, hgt)], color="accent", k=0.7, edge="accent",
                     width=style.CTRL)
    b.segment((R, 0), (R, 2.5), color="ink", width=style.CTRL, dash="dashed")
    b.label((R, 2.5), r"r = 0.569", pos="left", size="scriptsize")
