"""C5, Chapter 7, fig:kmc-local-min. Lloyd's algorithm on 100 simulated points, 25 around each corner of the
rectangle with corners (0, 0), (6, 0), (0, 5), (6, 5), standard deviation 0.6 (seed 20261225). Left: from the
start (0, -0.5), (0, 0.5), (0, 5), (6, 2.5) the algorithm stops after one step at a local minimum: two centres
share the lower left group, and one centre sits between the two right groups. Right: the four groups, one centre in
each, the least cost that any run finds. The program checks the objectives 377.35 and 76.6746, that the left
partition is stable, and that 133 of 200 runs from random starts (seed 9) reach the four groups while the rest stop
between 364.21 and 529.88."""

import numpy as np

from _kmc import Rng, ari, blobs, lloyd, mark, seed_random, wcss
from mhb.figlib import FULL, figure

X, G = blobs(Rng(20261225), [(0, 0), (6, 0), (0, 5), (6, 5)], [25] * 4, 0.6)
BAD, MB, TB, SB = lloyd(X, [[0, -0.5], [0, 0.5], [0, 5], [6, 2.5]])
assert SB == 1 and round(TB[-1], 2) == 377.35
assert np.allclose(MB, [[-0.09, -0.53], [0.03, 0.44], [0.07, 4.84], [6.05, 2.56]], atol=0.005)
WSTAR = wcss(X, G)
assert round(WSTAR, 4) == 76.6746
GOOD, MG, TG, _ = lloyd(X, [[0, 0], [6, 0], [0, 5], [6, 5]])
assert X[:, 0].min() > -1.5 and X[:, 0].max() < 8 and X[:, 1].min() > -2.2 and X[:, 1].max() < 7.2
assert ari(GOOD, G) == 1 and abs(TG[-1] - WSTAR) < 1e-9
r = Rng(9)
VALS = np.array([lloyd(X, seed_random(r, X, 4))[2][-1] for _ in range(200)])
OPT = np.abs(VALS - WSTAR) < 1e-9
assert OPT.sum() == 133
assert round(VALS[~OPT].min(), 2) == 364.21 and round(VALS[~OPT].max(), 2) == 529.88

ALT = ("Two panels of the same 100 points in four round groups at the corners of a rectangle. Left: two centres "
       "split the lower left group, one centre sits in the upper left group, and one centre sits in the empty middle "
       "of the right side, so that the two right groups form one cluster; the cost is 377.35. Right: one centre in "
       "each group, with cost 76.67.")


@figure("c5-kmc-local-min", size=(FULL, 2.3), panels=2, alt=ALT)
def local_min(a, b):
    for c, lab, M, w, title in ((a, BAD, MB, TB[-1], "a local minimum"), (b, GOOD, MG, TG[-1], "the global minimum")):
        c.view(-1.5, 8.0, -2.2, 7.2)
        for x, j in zip(X, lab):                  # three marks and a grey square for the fourth cluster
            if j < 3:
                mark(c, x, j, s=0.08, r=0.9)
            else:
                d = 0.08
                c.polygon([(x[0] - d, x[1] - d), (x[0] + d, x[1] - d), (x[0] + d, x[1] + d), (x[0] - d, x[1] + d)],
                          color="muted", width=0.5)
        for m in M:
            c.point(tuple(m), color="ink", r=2.2)
        c.caption = rf"{title}, $W = {w:.2f}$"
