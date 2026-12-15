"""P1, Chapter 13, fig:qq-plot. Quantile-quantile plots against the standard normal law.

Each panel sorts a sample of 200 values x_(1) <= ... <= x_(200) and plots the point (Phi^{-1}((k - 1/2)/200), x_(k))
for each k. Panel (a): 200 Box-Muller samples, from numpy's default generator with the seed 13; the points follow the
line y = x. Panel (b): 200 exponential samples with the rate 1, standardized to the mean 0 and the variance 1 by
x - 1; the points bend upward at the right end, because the exponential law has a long right tail and a short left
tail, which stops at -1. The program checks the largest distance of the points of (a) from the line in the middle
range |z| <= 2, less than 0.25, and that the largest point of (b) is above 3.
"""

import math
from statistics import NormalDist

import numpy as np

from mhb.figlib import FULL, figure, style

N = 200
RNG = np.random.default_rng(13)
U = RNG.random((N // 2, 2))
R = np.sqrt(-2 * np.log1p(-U[:, 0]))
BM = np.sort(np.concatenate([R * np.cos(2 * np.pi * U[:, 1]), R * np.sin(2 * np.pi * U[:, 1])]))
EX = np.sort(RNG.exponential(1.0, N) - 1)
Z = np.array([NormalDist().inv_cdf((k - 0.5) / N) for k in range(1, N + 1)])
MID = abs(Z) <= 2
assert abs(BM[MID] - Z[MID]).max() < 0.25, abs(BM[MID] - Z[MID]).max()
assert EX.max() > 3 and EX.min() > -1

ALT = ("Two square panels with the dashed line y = x. (a) 200 dots that lie close to the line from end to end. "
       "(b) 200 dots that lie above the line at the left end, near -1, and rise far above it at the right end.")


@figure("p1-qq-plot", size=(FULL, 2.4), panels=2, share=False, aspect="equal", alt=ALT)
def qq(a, b):
    for c, x, cap in ((a, BM, "Box-Muller samples"), (b, EX, "exponential samples, minus 1")):
        c.axes(-3.2, 3.2, -3.2, 4.6, xlabel="z", ylabel="", xticks=[-2, 2], yticks=[-2, 2, 4], zero="", over=0.0)
        c.segment((-3.2, -3.2), (3.2, 3.2), color="muted", dash="dashed", width=style.CTRL)
        for z, v in zip(Z, x):
            if -3.2 <= v <= 4.6:
                c.point((z, v), color="accent", r=1.0)
        c.caption = cap
