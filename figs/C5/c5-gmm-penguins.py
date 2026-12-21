"""C5, Chapter 8, fig:gmm-penguins. The 342 penguins with all four body measurements, drawn by bill length and bill
depth, with the clusters of the mixture of three normal distributions fitted by EM to the four standardized
measurements (the best of 20 runs from k-means++ starts, seed 1). Each bird has the mark of the species that its
cluster matches, as in Chapter 7; a ring marks each bird whose cluster is not the cluster of its species, and a
square each bird whose largest responsibility is below 0.9. The dashed ellipses are the bill marginals of the three
fitted normal laws, mapped back to mm, at Mahalanobis distance 2, in the colour of the matched species, centred at
(38.8, 18.3), (49.0, 18.5) and (47.5, 15.0). The program checks the log-likelihood -1146.4345, the table of clusters
against species, the 5 misplaced birds, the adjusted Rand index 0.960 against the species and 0.8242 against the
k-means clusters of Chapter 7, and the 8 uncertain birds, all Adelie or Chinstrap."""

import numpy as np

from _gmm import Rng, ellipse, estep, fit, labels
from _kmc import ari, contingency, kmeans, mark, matching, misplaced, penguins, standardize
from mhb.figlib import FULL, figure

P, SP = penguins()
Z = standardize(P)
M, LL, FINALS = fit(Rng(1), Z, 3)
assert round(LL, 4) == -1146.4345 and sum(abs(v - LL) < 0.005 for v in FINALS) == 13
G, _ = estep(Z, M)
LAB = labels(G)
assert sorted(contingency(LAB, SP).tolist()) == [[0, 0, 123], [2, 65, 0], [149, 3, 0]]
assert misplaced(LAB, SP) == 5 and round(ari(LAB, SP), 3) == 0.960
KLAB, _, _ = kmeans(Rng(1), Z, 3, runs=20)
assert misplaced(KLAB, SP) == 29 and round(ari(LAB, KLAB), 4) == 0.8242
MATCH = matching(LAB, SP)
WRONG = MATCH[LAB] != SP
assert WRONG.sum() == 5
DOUBT = np.flatnonzero(G.max(1) < 0.9)
assert DOUBT.tolist() == [72, 130, 277, 282, 304, 306, 328, 338]
assert SP[DOUBT].tolist() == [0, 0, 1, 1, 1, 1, 1, 1]
assert np.round(G.max(1)[DOUBT], 3).tolist() == [0.711, 0.797, 0.881, 0.662, 0.832, 0.553, 0.621, 0.898]
assert P[:, 0].min() > 32 and P[:, 0].max() < 60 and P[:, 1].min() > 13 and P[:, 1].max() < 21.6
# the bill marginals of the fitted laws in mm: x = mean + sd z, so the mean is mean + sd mu and the covariance D S D
MEAN, SD = P[:, :2].mean(0), P[:, :2].std(0, ddof=1)
ELL = [(MATCH[j], ellipse(MEAN + SD * M.mu[j][:2], np.diag(SD) @ M.S[j][:2, :2] @ np.diag(SD))) for j in range(3)]
assert sorted(MATCH.tolist()) == [0, 1, 2]
assert all(31 < x < 61 and 12.5 < y < 22 for _, e in ELL for x, y in e)
CENTRES = sorted(np.round(MEAN + SD * M.mu[j][:2], 1).tolist() for j in range(3))
assert CENTRES == [[38.8, 18.3], [47.5, 15.0], [49.0, 18.5]]

ALT = ("A scatter plot of the 342 penguins, bill length across and bill depth up, in three clouds: short and deep "
       "bills at the left with filled dots, long and deep bills at the upper right with hollow dots, and long "
       "shallow bills at the lower right with crosses. Five rings mark the birds whose cluster is not their species,"
       " and eight squares mark the uncertain birds. All of them lie where the dots and the hollow dots meet, at "
       "bill lengths of about 41 to 46 mm. A dashed ellipse in the colour of each cluster surrounds its cloud.")


def square(c, p, sx=0.22, sy=0.16):
    x, y = p
    c.path([(x - sx, y - sy), (x + sx, y - sy), (x + sx, y + sy), (x - sx, y + sy)], color="ink", width=0.5,
           closed=True)


@figure("c5-gmm-penguins", size=(FULL, 2.6), aspect="auto", alt=ALT)
def peng(c):
    c.axes(31, 61, 12.5, 22, xlabel=r"\text{bill length (mm)}", ylabel=r"\text{bill depth (mm)}",
           xticks=[35, 40, 45, 50, 55, 60], yticks=[14, 16, 18, 20], origin=(31, 12.5), zero="", over=0.8)
    for p in P[WRONG, :2]:
        c.point(tuple(p), color="ink", hollow=True, r=2.6)
    for i in DOUBT:
        square(c, P[i, :2])
    for p, k in zip(P[:, :2], MATCH[LAB]):
        mark(c, p, k, s=0.14, sy=0.09, r=0.9)
    for k, e in ELL:
        c.path(e, color=f"series{k + 1}", width=0.8, dash="dashed", closed=True)
