"""C5, Chapter 9, fig:spc-graphs. Three similarity graphs on the same 60 simulated points, 30 on each of two moons
with normal noise 0.08 (seed 20261901). Left: the epsilon-neighbourhood graph, epsilon = 0.3, with 134 edges and 4
components. Middle: the 5-nearest-neighbour graph, 175 edges, whose 2 components are the moons. Right: the Gaussian
graph, sigma = 0.1, with the 137 edges of weight above 0.01 drawn darker for larger weights; its largest degree is
4.2270. The program checks these numbers."""

import numpy as np

from _kmc import mark
from _spc import Rng, components, edges, epsilon, gaussian, knn, moons
from mhb.figlib import FULL, figure

X, G = moons(Rng(20261901), 30, 0.08)
WE, WK, WG = epsilon(X, 0.3), knn(X, 5), gaussian(X, 0.1)
assert (edges(WE), components(WE)) == (134, 4)
assert (edges(WK), components(WK)) == (175, 2)
assert all(G[i] == G[j] for i, j in zip(*np.nonzero(WK)))      # no 5-NN edge joins the moons
assert edges(WG, 0.01) == 137 and round(WG.sum(1).max(), 4) == 4.2270
assert X[:, 0].min() > -1.3 and X[:, 0].max() < 2.3 and X[:, 1].min() > -0.8 and X[:, 1].max() < 1.3

ALT = ("Three panels of the same 60 points on two interleaved arcs, dots on the upper arc and rings on the lower. "
       "Left: grey edges join close points, and the graph falls into four pieces, two on each arc. Middle: each "
       "point is joined to its nearest points, and the two arcs are the two pieces. Right: edges of many shades "
       "join close points, darker for closer points, with no edge between the arcs except faint ones near their "
       "tips.")


@figure("c5-spc-graphs", size=(FULL, 1.6), panels=3, alt=ALT)
def graphs(a, b, c):
    for p, W, title in ((a, WE, r"$\varepsilon = 0.3$: 134 edges"), (b, WK, "5 nearest: 175 edges"),
                        (c, WG, r"Gaussian, $\sigma = 0.1$")):
        p.view(-1.3, 2.3, -0.8, 1.3)
        for i, j in zip(*np.nonzero(np.triu(W, 1) > 0.01)):
            w = W[i, j]
            col = "muted" if w == 1 else f"ink!{int(15 + 70 * w)}"
            p.segment(tuple(X[i]), tuple(X[j]), color=col, width=0.4)
        for x, g in zip(X, G):
            mark(p, x, g, r=1.0)
        p.caption = title
