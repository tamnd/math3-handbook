"""C5, Chapter 10, fig:jll-neighbours. The 1797 bitmaps of 32 by 32 pixels as points of R^1024. For k = 10, 20, ...,
400 the share of the 10 nearest neighbours of each bitmap in the k projected coordinates that are among its true 10
nearest neighbours (a tie in the true distance counts as a hit), averaged over the bitmaps. The random projection
uses the first k rows of one Gaussian matrix of 400 rows (seed 10); the other line uses the scores on the first k
principal directions. The program checks the recalls of the text at k = 40, 160 and 400."""

import numpy as np

from _jll import Rng, bitmaps, gaussian, principal, recall, sqdists
from mhb.figlib import FULL, figure

X, _ = bitmaps()
D2 = sqdists(X)
XC, _, V = principal(X)
KS = list(range(10, 401, 10))
RG = recall(X @ gaussian(Rng(10), 400, 1024).T, D2, KS)
RP = recall(XC @ V[:400].T, D2, KS)
at = KS.index
assert [round(RG[at(k)], 3) for k in (40, 160, 400)] == [0.504, 0.732, 0.827]
assert [round(RP[at(k)], 3) for k in (40, 160, 400)] == [0.859, 0.941, 0.988]
assert np.all(RP > RG) and RG.min() > 0.1

ALT = ("A plot of the recall against k from 10 to 400, from 0 to 1. The line of the principal components rises "
       "fast from 0.63 at k = 10 to 0.86 at k = 40 and to 0.99 at k = 400. The line of the random projection lies "
       "below it everywhere: it rises from 0.17 at k = 10 to 0.50 at k = 40 and to 0.83 at k = 400.")


@figure("c5-jll-neighbours", size=(FULL, 2.2), aspect="auto", alt=ALT)
def neighbours(c):
    c.axes(0, 410, 0, 1, xlabel="k", ylabel="", xticks=[100, 200, 300, 400], yticks=[0.25, 0.5, 0.75, 1],
           over=0.03)
    c.path(list(zip(KS, RP)), color="series1", width=0.9)
    c.path(list(zip(KS, RG)), color="series2", width=0.9, dash="dashed")
    c.label((250, RP[at(250)]), "principal components", pos="above", color="series1", size="scriptsize",
            math=False, gap=3)
    c.label((250, RG[at(250)]), "random projection", pos="below right", color="series2", size="scriptsize",
            math=False)
