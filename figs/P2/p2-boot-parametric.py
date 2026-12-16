"""P2, Chapter 9, fig:boot-parametric (06-boot-parametric.md). Parametric and nonparametric bootstrap laws of a median.

A sample of n = 20 values is drawn from the exponential law with mean 1 (numpy generator, seed 32). The parametric
bootstrap draws B = 2000 samples from the exponential law with the mean xbar (seed 21); the nonparametric bootstrap
draws B = 2000 resamples of the data (seed 22). Each panel is the histogram of the 2000 medians, in bins of width
0.05. The program checks the standard errors given in the text and that the nonparametric law sits on fewer values.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N, B = 20, 2000
X = np.random.default_rng(32).exponential(1.0, N)
XBAR, MED = X.mean(), float(np.median(X))
PAR = np.median(np.random.default_rng(21).exponential(XBAR, (B, N)), axis=1)
NON = np.median(X[np.random.default_rng(22).integers(0, N, (B, N))], axis=1)
SEP, SEN = float(PAR.std(ddof=1)), float(NON.std(ddof=1))
assert len(np.unique(NON)) < 300 < len(np.unique(PAR))
assert abs(XBAR - 1.018) < 5e-4 and abs(MED - 0.730) < 5e-4 and abs(SEP - 0.225) < 5e-4 and abs(SEN - 0.190) < 5e-4

ALT = ("Two histograms of bootstrap medians on a common scale from 0 to 2. The left one, parametric, is smooth and "
       "a little skewed to the right. The right one, nonparametric, is ragged, with tall bars at a few values, "
       "because the median of a resample can take only values near the middle of the data.")


@figure("p2-boot-parametric", size=(FULL, 1.9), panels=2, aspect="auto", alt=ALT)
def parametric(a, b):
    edges = np.arange(0, 2.001, 0.05)
    for c, v, name in ((a, PAR, "parametric"), (b, NON, "nonparametric")):
        h, _ = np.histogram(v, bins=edges)
        d = h / (B * 0.05)
        c.axes(0, 2, 0, 4.2, xlabel=r"\text{median}^*", ylabel="", xticks=[0, 0.5, 1, 1.5, 2], yticks=[1, 2, 3, 4],
               zero="")
        for x0, x1, hgt in zip(edges, edges[1:], d):
            if hgt > 0:
                c.region([(x0, 0), (x1, 0), (x1, min(hgt, 4.2)), (x0, min(hgt, 4.2))], color="accent", k=0.7,
                         edge="accent", width=style.CTRL)
        c.segment((MED, 0), (MED, 4.0), color="ink", width=style.CTRL, dash="dashed")
        c.text((1.95, 3.8), name, pos="left", size="scriptsize")
