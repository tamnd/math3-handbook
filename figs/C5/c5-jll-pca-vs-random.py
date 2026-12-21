"""C5, Chapter 10, fig:jll-pca-vs-random. The 1797 bitmaps of 32 by 32 pixels as points of R^1024. For k = 40, 50,
..., 400 the figure shows the least and the largest ratio of the projected to the true squared distance over all
pairs, for the scores on the first k principal directions of the centred bitmaps (Chapter 3) and for the Gaussian
map x -> G x / sqrt(k) with the first k rows of one matrix of 400 rows (seed 10). The program checks the ratios of
the text at k = 40 and k = 360, and the share 0.748 of the total variance in the first 40 directions."""

import numpy as np

from _jll import Rng, bitmaps, extremes, gaussian, principal, sqdists
from mhb.figlib import FULL, figure

X, _ = bitmaps()
D2 = sqdists(X)
XC, VALS, V = principal(X)
KS = list(range(40, 401, 10))
LP, HP = extremes(XC @ V[:400].T, D2, KS, lambda k: 1)
LG, HG = extremes(X @ gaussian(Rng(10), 400, 1024).T, D2, KS, lambda k: 1 / k)
at = KS.index
assert [round(LP[0], 3), round(HP[0], 3), round(LP[at(360)], 3), round(HP[at(360)], 3)] == [0.112, 0.888, 0.673,
                                                                                          0.982]
assert [round(LG[0], 3), round(HG[0], 3)] == [0.295, 2.425]
assert round(VALS[:40].sum() / VALS.sum(), 3) == 0.748
assert HP.max() < 1 and HG.max() < 2.5 and np.all(np.diff(HP) >= 0) and np.all(np.diff(LP) >= 0)

ALT = ("A plot of ratios against k from 40 to 400. Two solid lines for the principal components stay "
       "below 1: the largest ratio rises from 0.89 to 0.99 and the least from 0.11 to 0.71. Two dashed lines for "
       "the random projection surround 1: the largest falls from 2.4 to 1.35 and the least rises from 0.3 to 0.67.")


@figure("c5-jll-pca-vs-random", size=(FULL, 2.3), aspect="auto", alt=ALT)
def pca_vs_random(c):
    c.axes(0, 410, 0, 2.5, xlabel="k", ylabel="", xticks=[100, 200, 300, 400], yticks=[0.5, 1, 1.5, 2, 2.5],
           zero="0", over=0.06)
    c.segment((0, 1), (410, 1), color="muted", width=0.4, dash="dotted")
    for lo, hi, col, dash in ((LP, HP, "series1", "solid"), (LG, HG, "series2", "dashed")):
        c.path(list(zip(KS, lo)), color=col, width=0.9, dash=dash)
        c.path(list(zip(KS, hi)), color=col, width=0.9, dash=dash)
    c.label((250, HP[at(250)]), "principal components", pos="below", color="series1", size="scriptsize",
            math=False, gap=4)
    c.label((120, HG[at(120)]), "random projection", pos="above right", color="series2", size="scriptsize",
            math=False)
