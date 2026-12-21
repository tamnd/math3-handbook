"""C5, Chapter 10, fig:jll-opening. The 1797 bitmaps of 32 by 32 pixels of the digits of Alpaydin and Kaynak
(examples/C5/data/digits32-part1.csv and digits32-part2.csv) as points of R^1024, mapped by x -> G x / sqrt(k) with
the first k rows of one Gaussian matrix G of 400 rows (seed 10). For 2000 random pairs of distinct bitmaps (seed
12) the three panels show histograms of the ratio of the projected to the true squared distance for k = 10, 40 and
160, as densities in bins of width 0.1. The program checks the least and the largest ratio and the standard
deviation of the ratios for each k, and the values sqrt(2/k) of the text."""

import math

import numpy as np

from _jll import Rng, bitmaps, gaussian, random_pairs, sqdists
from mhb.figlib import FULL, figure

X, _ = bitmaps()
D2 = sqdists(X)
Z = X @ gaussian(Rng(10), 400, 1024).T
I, J = random_pairs(Rng(12), 1797, 2000)
KS = (10, 40, 160)
R = {k: ((Z[I, :k] - Z[J, :k]) ** 2).sum(1) / k / D2[I, J] for k in KS}
GOT = {k: [round(R[k].min(), 3), round(R[k].max(), 3), round(R[k].std(ddof=1), 3)] for k in KS}
assert GOT == {10: [0.071, 3.201, 0.399], 40: [0.344, 1.836, 0.218], 160: [0.673, 1.515, 0.119]}, GOT
assert [round(math.sqrt(2 / k), 3) for k in KS] == [0.447, 0.224, 0.112]
EDGES = np.arange(0, 3.35, 0.1)
HIST = {k: np.histogram(R[k], EDGES)[0] / (2000 * 0.1) for k in KS}
assert max(h.max() for h in HIST.values()) < 3.6 and R[10].max() < EDGES[-1]

ALT = ("Three histograms side by side, each over ratios from 0 to 3.3, with a dotted line at 1. For k = 10 the bars "
       "spread from near 0 to about 3.2 with a long right tail. For k = 40 they lie between about 0.3 and 1.8. For "
       "k = 160 they form a narrow peak around 1, between about 0.7 and 1.5.")


@figure("c5-jll-opening", size=(FULL, 1.7), panels=3, aspect="auto", alt=ALT)
def opening(*cs):
    for c, k in zip(cs, KS):
        c.axes(0, 3.3, 0, 3.6, xlabel="", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.1)
        for a, h in zip(EDGES[:-1], HIST[k]):
            if h > 0:
                c.polygon([(a, 0), (a + 0.1, 0), (a + 0.1, h), (a, h)], color="ink", width=0.3,
                          fill="accent!35")
        c.segment((1, 0), (1, 3.6), color="muted", width=0.5, dash="dotted")
        c.label((2.2, 3.1), f"k = {k}", size="footnotesize")
