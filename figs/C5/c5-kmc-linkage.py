"""C5, Chapter 7, fig:kmc-linkage. One simulated data set (seed 20261232, see strips in _kmc.py): two long thin
strips of 50 points each, with x uniform in [0, 8] at heights 0 and 1.5, and a round group of 25 points around
(10.5, 0.75). Each panel shows the three clusters of one linkage, cut from its dendrogram at three clusters. Single
linkage follows the strips and finds the three groups; complete and Ward linkage cut the strips across, since they
prefer compact clusters. The program checks the adjusted Rand indices 1, 0.206, 0.322 and 0.298 of single,
complete, average and Ward linkage against the groups, and the cluster sizes."""

import numpy as np

from _kmc import agglomerative, ari, cut, mark, strips
from mhb.figlib import FULL, figure

X, G = strips()
N = len(X)
LABS = {L: cut(agglomerative(X, L), N, 3) for L in ("single", "complete", "average", "ward")}
assert [round(ari(LABS[L], G), 3) for L in LABS] == [1.0, 0.206, 0.322, 0.298]
assert sorted(np.bincount(LABS["single"]).tolist()) == [25, 50, 50]
assert sorted(np.bincount(LABS["complete"]).tolist()) == [30, 38, 57]
assert sorted(np.bincount(LABS["ward"]).tolist()) == [25, 46, 54]
assert X[:, 0].min() > -0.1 and X[:, 0].max() < 11.6 and X[:, 1].min() > -0.6 and X[:, 1].max() < 2.1

ALT = ("Three panels of the same points: two long horizontal strips on the left and a round group on the right. "
       "Single linkage gives the lower strip, the upper strip and the round group a mark each. Complete linkage "
       "cuts both strips across into a left part and a middle part, and joins their right ends to the round "
       "group. Ward linkage cuts both strips across in the middle and keeps the round group whole.")


@figure("c5-kmc-linkage", size=(FULL, 3.6), panels=3, cols=1, alt=ALT)
def linkage(*panels):
    for c, L in zip(panels, ("single", "complete", "ward")):
        c.view(-0.3, 11.9, -0.8, 2.3)
        for x, j in zip(X, LABS[L]):
            mark(c, x, j, s=0.07, r=0.9)
        name = "Ward" if L == "ward" else L
        c.caption = f"{name} linkage, ARI = {ari(LABS[L], G):.3f}" if L != "single" else "single linkage, ARI = 1"
