"""C5, Chapter 7, fig:kmc-rings. Two simulated rings of 150 points each, of radii 1 and 3 with normal noise of
standard deviation 0.1 in the radius (seed 20261223). Left: k-means with k = 2 (the best of 20 k-means++ runs, seed
2) cuts the plane by a straight line through the middle, and each cluster takes half of each ring. Right: single
linkage, cut at two clusters, finds the two rings, since the longest edge of the minimum spanning tree, 1.4506,
joins the rings and the next is only 0.5145. The program checks the adjusted Rand indices -0.0012 and 1 and the
within-cluster sum of squares 1005.77 of k-means."""

import numpy as np

from _kmc import Rng, agglomerative, ari, cut, kmeans, mark, mst, rings, wcss
from mhb.figlib import FULL, figure

X, G = rings(Rng(20261223), 150, [1.0, 3.0], 0.1)
KL, KM, KW = kmeans(Rng(2), X, 2, runs=20)
assert round(ari(KL, G), 4) == -0.0012 and round(KW, 2) == 1005.77
SL = cut(agglomerative(X, "single"), len(X), 2)
assert ari(SL, G) == 1
LEN = sorted(e[2] for e in mst(X))
assert [round(LEN[-1], 4), round(LEN[-2], 4)] == [1.4506, 0.5145]
assert wcss(X, G) > KW                              # the rings cost more than the k-means halves
assert np.abs(X).max() < 3.5

ALT = ("Two panels of the same points on two circles, one inside the other. Left: the two k-means clusters are "
       "the left and the right half of the plane, each with half of each circle, and two large dots mark their "
       "centres. "
       "Right: the inner circle is one cluster and the outer circle the other.")


@figure("c5-kmc-rings", size=(FULL, 2.5), panels=2, alt=ALT)
def rings_figure(a, b):
    for c, lab, title in ((a, KL, "k-means, ARI = -0.001"), (b, SL, "single linkage, ARI = 1")):
        c.view(-3.5, 3.5, -3.5, 3.5)
        for x, j in zip(X, lab):
            mark(c, x, j, r=1.0)
        c.caption = title
    for m in KM:
        a.point(tuple(m), color="ink", r=2.2)
