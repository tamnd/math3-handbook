"""C5, Chapter 9, fig:spc-rings. The two simulated rings of Chapter 7, 150 points each on radii 1 and 3 with normal
noise 0.1 in the radius (seed 20261223). Left: k-means with k = 2 (the best of 20 k-means++ runs, seed 2) splits
the plane into halves, with adjusted Rand index -0.0012 and 143 points misplaced. Right: spectral clustering
(Ng, Jordan and Weiss, the same runs and seed) on the 10-nearest-neighbour graph, with 1674 edges and the two rings
as its two components, finds the rings. The program checks these numbers."""

from _kmc import mark
from _spc import Rng, ari, components, edges, kmeans, knn, misplaced, njw, rings
from mhb.figlib import FULL, figure

X, G = rings(Rng(20261223), 150, [1.0, 3.0], 0.1)
KL = kmeans(Rng(2), X, 2, runs=20)[0]
assert round(ari(KL, G), 4) == -0.0012 and misplaced(KL, G) == 143
WK = knn(X, 10)
assert (edges(WK), components(WK)) == (1674, 2)
SL, _ = njw(Rng(2), WK, 2, 20)
assert ari(SL, G) == 1

ALT = ("Two panels of the same points on two circles, one inside the other. Left: the two k-means clusters are "
       "the left and the right half of the plane, each with half of each circle. Right: spectral clustering puts "
       "the inner circle in one cluster and the outer circle in the other.")


@figure("c5-spc-rings", size=(FULL, 2.5), panels=2, alt=ALT)
def rings_figure(a, b):
    for c, lab, title in ((a, KL, "k-means, ARI $= -0.0012$"), (b, SL, "spectral clustering, ARI $= 1$")):
        c.view(-3.5, 3.5, -3.5, 3.5)
        for x, j in zip(X, lab):
            mark(c, x, j, r=1.0)
        c.caption = title
