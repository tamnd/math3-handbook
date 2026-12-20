"""C5, Chapter 7, fig:kmc-mst. Thirty-six simulated points, 12 around each of (0, 0), (4, 0.5) and (2, 3.5) with
standard deviation 0.5 (seed 20261227). Left: the minimum spanning tree of the complete graph with the Euclidean
distances as weights, by Prim's algorithm. Right: the tree with its two longest edges removed (dashed), and the
points marked by the three remaining components. The program checks the lengths 2.201 and 2.019 of the two longest
edges and 0.934 of the next, that the components are the three groups, that they equal the three clusters of
single linkage, and that the heights of single linkage are the edge lengths of the tree (@thm:kmc-single-mst)."""

import numpy as np

from _kmc import Rng, agglomerative, ari, blobs, cut, mark, mst, mst_cut
from mhb.figlib import FULL, figure

X, G = blobs(Rng(20261227), [(0, 0), (4, 0.5), (2, 3.5)], [12] * 3, 0.5)
EDGES = mst(X)
LEN = sorted(e[2] for e in EDGES)
assert len(EDGES) == 35 and [round(v, 3) for v in LEN[::-1][:3]] == [2.201, 2.019, 0.934]
LAB = mst_cut(X, 3)
SINGLE = agglomerative(X, "single")
assert ari(LAB, G) == 1 and ari(LAB, cut(SINGLE, 36, 3)) == 1
assert np.allclose(sorted(h for _, _, h, _ in SINGLE), LEN, atol=1e-12)
LONG = LEN[-2]                                  # the edges at least this long are removed
assert X[:, 0].min() > -1.3 and X[:, 0].max() < 5.3 and X[:, 1].min() > -1.3 and X[:, 1].max() < 4.8

ALT = ("Two panels of the same 36 points in three loose groups: lower left, lower right and top. Left: a tree of "
       "35 grey segments joins all points with short edges inside the groups and two longer edges between them. "
       "Right: the two long edges are dashed, and the three pieces that remain carry three marks: filled dots, "
       "hollow dots and crosses, one mark for each group.")


@figure("c5-kmc-mst", size=(FULL, 2.4), panels=2, alt=ALT)
def mst_figure(a, b):
    for c in (a, b):
        c.view(-1.3, 5.3, -1.3, 4.8)
    for i, j, w in EDGES:
        a.segment(tuple(X[i]), tuple(X[j]), color="muted", width=0.7)
        b.segment(tuple(X[i]), tuple(X[j]), color="muted", width=0.7, dash="dashed" if w >= LONG else "solid")
    for x in X:
        a.point(tuple(x), color="ink", r=1.1)
    for x, j in zip(X, LAB):
        mark(b, x, j, s=0.08, r=1.1)
    for i, j, w in EDGES:
        if w >= LONG:
            b.label(tuple((X[i] + X[j]) / 2), f"{w:.3f}", pos="right", size="scriptsize", halo=True)
    a.caption = "the minimum spanning tree"
    b.caption = "the two longest edges removed"
