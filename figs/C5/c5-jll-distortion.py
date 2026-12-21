"""C5, Chapter 10, fig:jll-distortion. The 1797 bitmaps of 32 by 32 pixels as points of R^1024, mapped by
x -> G x / sqrt(k) with the first k rows of one Gaussian matrix of 400 rows (seed 10), and of one sign matrix of 400
rows (seed 11). For k = 10, 20, ..., 400 the figure shows the distortion over all 1613706 pairs: the largest of
1 - r and r - 1 over the ratios r of the projected to the true squared distance. The dashed curve is the eps that the
Johnson-Lindenstrauss lemma gives for k rows, the solution of 4 ln 1797 / (eps^2/2 - eps^3/3) = k, which exists
from k = 180. The program checks the bound 359.706 for eps = 0.5, the ratios at k = 360, the distortions of the text
and the first k from which each draw keeps every ratio in [0.5, 1.5]."""

import math

import numpy as np

from _jll import Rng, bitmaps, bound, eps_for, extremes, gaussian, signs, sqdists
from mhb.figlib import FULL, figure

X, _ = bitmaps()
D2 = sqdists(X)
KS = list(range(10, 401, 10))
LO, HI = extremes(X @ gaussian(Rng(10), 400, 1024).T, D2, KS, lambda k: 1 / k)
LOS, HIS = extremes(X @ signs(Rng(11), 400, 1024).T, D2, KS, lambda k: 1 / k)
DG, DS = np.maximum(1 - LO, HI - 1), np.maximum(1 - LOS, HIS - 1)
at = KS.index
assert len(X) * (len(X) - 1) // 2 == 1613706
assert round(bound(1797, 0.5), 3) == 359.706 and math.ceil(bound(1797, 0.5)) == 360
assert round(bound(1797, 1), 3) == 179.853 and eps_for(1797, 179) is None
assert [round(eps_for(1797, 360), 4), round(eps_for(1797, 400), 4)] == [0.4997, 0.4664]
assert [round(LO[at(360)], 3), round(HI[at(360)], 3), round(DS[at(360)], 3)] == [0.677, 1.388, 0.36]
assert [round(DG[at(k)], 3) for k in (10, 290, 300, 400)] == [2.729, 0.496, 0.501, 0.347]
assert round(DS[at(230)], 3) == 0.471


def first(d):
    """The least k from which the distortion stays at most 0.5."""
    c = len(d)
    while c > 0 and d[c - 1] <= 0.5:
        c -= 1
    return KS[c]


assert (first(DG), first(DS)) == (310, 230)
EPS = [(k, eps_for(1797, k)) for k in range(180, 401, 5)]
assert all(DG[at(k)] < e and DS[at(k)] < e for k, e in EPS if k % 10 == 0)

ALT = ("A plot of the distortion against k from 10 to 400 on a logarithmic vertical scale from 0.25 to 4. The solid "
       "line of the Gaussian matrix and the dashed-dotted line of the sign matrix fall together from about 3 at "
       "k = 10 to about 0.35 at k = 400. The dashed curve of the lemma starts at 1 for k = 180 and falls to 0.47 at "
       "k = 400, above both lines. A dotted line marks the distortion 0.5 and a vertical line k = 360.")


def y(v):
    return math.log10(v)


@figure("c5-jll-distortion", size=(FULL, 2.3), aspect="auto", alt=ALT)
def distortion(c):
    c.axes(0, 410, y(0.25), y(4), xlabel="k", ylabel="", xticks=[100, 200, 300, 400],
           yticks=[y(v) for v in (0.25, 0.5, 1, 2, 4)], yticklabels=["0.25", "0.5", "1", "2", "4"],
           origin=(0, y(0.25)), zero="", over=0.04)
    c.segment((0, y(0.5)), (410, y(0.5)), color="muted", width=0.4, dash="dotted")
    c.segment((360, y(0.25)), (360, y(4)), color="muted", width=0.4, dash="dotted")
    c.path([(k, y(d)) for k, d in zip(KS, DG)], color="series1", width=0.9)
    c.path([(k, y(d)) for k, d in zip(KS, DS)], color="series2", width=0.9, dash="dash dot")
    c.path([(k, y(e)) for k, e in EPS], color="ink", width=0.8, dash="dashed")
    c.label((60, y(DG[at(60)])), "Gaussian", pos="above right", color="series1", size="scriptsize", math=False)
    c.label((120, y(DS[at(120)])), "signs", pos="below left", color="series2", size="scriptsize", math=False)
    c.label((200, y(eps_for(1797, 200))), "the lemma", pos="above right", size="scriptsize", math=False)
    c.label((360, y(4)), "k = 360", pos="right", size="scriptsize")
