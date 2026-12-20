"""C5, Chapter 8, fig:gmm-hard. Simulated data: 60 points from N((0, 0), I) and 60 from N((3, 0), I), seed 20261222.
EM with the weights 1/2 and the covariance sigma^2 I, which updates the means only, from the first two points as
means, for sigma = 2, 0.5 and 0.1. Each run stops when no label of largest responsibility changes. Each point is
coloured by its responsibility for the first component, from series1 (1) to series2 (0), and is a dot or a ring by
its hard cluster; the crosses are the final means. The program checks the numbers of points with a responsibility
between 0.1 and 0.9: 120, 7 and 0; the means (1.60, 0.22) and (1.03, 0.18) for sigma = 2; Lloyd's algorithm from
the same start, with 6 steps and the means (2.87, 0.30) and (-0.35, 0.09); and that for sigma = 0.1 the hard
clusters are the clusters of Lloyd's algorithm."""

import numpy as np

from _gmm import Rng, labels, mix, spherical, uncertain
from _kmc import blobs, lloyd
from mhb.figlib import FULL, figure

X, _ = blobs(Rng(20261222), [(0, 0), (3, 0)], [60, 60], 1.0)
M0 = X[:2].copy()
LAB, LM, _, LSTEPS = lloyd(X, M0)
assert LSTEPS == 6 and np.round(LM, 2).tolist() == [[2.87, 0.30], [-0.35, 0.09]]
SIGMAS = [2, 0.5, 0.1]
RUNS = [spherical(X, M0, s) for s in SIGMAS]
assert [uncertain(g) for g, _, _ in RUNS] == [120, 7, 0]
assert np.round(RUNS[0][1], 2).tolist() == [[1.60, 0.22], [1.03, 0.18]]
assert (labels(RUNS[2][0]) == LAB).all()
assert X[:, 0].min() > -2.8 and X[:, 0].max() < 5.1 and X[:, 1].min() > -2.3 and X[:, 1].max() < 3

ALT = ("Three scatter plots of the same 120 simulated points in two round groups, left and right. In the first, "
       "with sigma = 2, every point has a mixed colour and the two crosses, the means, sit close together near "
       "the middle. In the second, with sigma = 0.5, the groups are blue and orange and only a few points between "
       "them have mixed colours; the means sit in the two groups. In the third, with sigma = 0.1, every point is "
       "clearly blue or orange, as in Lloyd's algorithm.")


def cross(c, p, s=0.2):
    x, y = p
    c.segment((x - s, y - s), (x + s, y + s), color="ink", width=0.9)
    c.segment((x - s, y + s), (x + s, y - s), color="ink", width=0.9)


@figure("c5-gmm-hard", size=(FULL, 1.9), panels=3, alt=ALT)
def hard(*panels):
    for c, s, (g, M, _) in zip(panels, SIGMAS, RUNS):
        c.view(-3, 5.3, -2.5, 3.1)
        for p, gi, j in zip(X, g[:, 0], labels(g)):
            c.point(tuple(p), color=mix(gi), hollow=bool(j), r=1.0)
        for m in M:
            cross(c, m)
        c.caption = rf"$\sigma = {s}$"
