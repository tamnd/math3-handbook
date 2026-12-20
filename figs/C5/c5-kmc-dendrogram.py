"""C5, Chapter 7, fig:kmc-dendrogram. The dendrogram of Ward linkage on the 150 iris flowers, four measurements in
cm, unscaled. A merge at height h joins two clusters and raises the within-cluster sum of squares by h; the vertical
axis shows sqrt(h) so that the low merges stay visible. Under each leaf the mark of the species: setosa filled,
versicolor hollow, virginica a cross. The dashed line cuts the tree into three clusters. The program checks that the
heights sum to 681.3706 = 149 tr S, the five last heights, and the numbers of the text for the cut at three
clusters with all four linkages and for k-means (seed 3, 20 runs)."""

import math

import numpy as np

from _kmc import Rng, agglomerative, ari, contingency, cut, dendrogram, iris, kmeans, mark, misplaced
from mhb.figlib import FULL, figure

X, SP = iris()
N = len(X)
MERGES = agglomerative(X, "ward")
H = [h for _, _, h, _ in MERGES]
assert round(sum(H), 4) == 681.3706 and abs(sum(H) - 149 * np.trace(np.cov(X, rowvar=False))) < 1e-9
assert [round(h, 3) for h in H[-5:]] == [7.327, 11.750, 20.476, 75.650, 526.424]
assert all(a <= b + 1e-12 for a, b in zip(H, H[1:]))     # Ward heights never decrease
CUTS = {L: cut(agglomerative(X, L) if L != "ward" else MERGES, N, 3) for L in ("single", "complete", "average", "ward")}
FACTS = {L: (sorted(np.bincount(v).tolist()), misplaced(v, SP), round(ari(v, SP), 4)) for L, v in CUTS.items()}
assert FACTS == {"single": ([2, 50, 98], 48, 0.5638), "complete": ([28, 50, 72], 24, 0.6423),
                 "average": ([36, 50, 64], 14, 0.7592), "ward": ([36, 50, 64], 16, 0.7312)}, FACTS
KL, _, KW = kmeans(Rng(3), X, 3, runs=20)
assert contingency(CUTS["ward"], SP).tolist() == [[50, 0, 0], [0, 49, 15], [0, 1, 35]]
assert misplaced(KL, SP) == 16 and round(ari(KL, SP), 4) == 0.7302 and round(KW, 3) == 78.851
ORDER, POS = dendrogram(MERGES, N)
CUT = 0.5 * (math.sqrt(H[-3]) + math.sqrt(H[-2]))

ALT = ("A tree drawn upside down over 150 leaves, with the square root of the merge height going up to about 23. "
       "The last merge joins a left branch of 50 leaves, all setosa (filled dots), to a right branch of 100 leaves. "
       "A dashed line near height 6.6 cuts the right branch into two clusters: 64 leaves with 49 versicolor "
       "(hollow dots) and 15 virginica (crosses), and 36 leaves with 35 virginica and one versicolor.")


@figure("c5-kmc-dendrogram", size=(FULL, 2.6), aspect="auto", alt=ALT)
def dendro(c):
    c.axes(-3, 151, 0, 23.5, xlabel="", ylabel=r"\sqrt{h}", xticks=(), yticks=[5, 10, 15, 20], origin=(-3, 0),
           zero="", over=0.8)
    for t, (i, j, h, _) in enumerate(MERGES):
        y = math.sqrt(h)
        (xi, hi), (xj, hj) = POS[i], POS[j]
        c.path([(xi, math.sqrt(hi)), (xi, y), (xj, y), (xj, math.sqrt(hj))], color="ink", width=0.35)
    for x, leaf in enumerate(ORDER):
        mark(c, (x, -0.9), SP[leaf], s=0.6, sy=0.3, r=0.7)
    c.path([(-3, CUT), (151, CUT)], color="muted", width=0.6, dash="dashed")
