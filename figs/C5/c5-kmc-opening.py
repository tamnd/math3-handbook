"""C5, Chapter 7, fig:kmc-opening. The 342 penguins with all four body measurements, drawn by bill length and bill
depth. Left: the birds with the species hidden. Right: the three clusters that k-means finds on the four
standardized measurements (k-means++ seeding, the best of 20 runs, seed 1), with the mark of the species each
cluster matches, and a ring around each of the 29 birds whose cluster is not the cluster of its species. The
program checks the within-cluster sum of squares 378.2832 out of the total 1364, the table of clusters against
species, the cluster sizes 123, 87 and 132, the adjusted Rand index 0.7928 and the raw means of the clusters."""

import numpy as np

from _kmc import ari, contingency, kmeans, mark, matching, misplaced, penguins, Rng, standardize
from mhb.figlib import FULL, figure

P, SP = penguins()
Z = standardize(P)
assert abs((Z ** 2).sum() - 1364) < 1e-9          # the total sum of squares 4 (n - 1)
LAB, M, W = kmeans(Rng(1), Z, 3, runs=20)
assert round(W, 4) == 378.2832
T = contingency(LAB, SP)
assert sorted(T.tolist()) == [[0, 0, 123], [24, 63, 0], [127, 5, 0]]
assert sorted(np.bincount(LAB).tolist()) == [87, 123, 132]
assert misplaced(LAB, SP) == 29 and round(ari(LAB, SP), 4) == 0.7928
MATCH = matching(LAB, SP)                          # the species of each cluster
WRONG = MATCH[LAB] != SP
assert WRONG.sum() == 29
RAW = sorted(np.round([P[LAB == j].mean(0) for j in range(3)], 1).tolist())
assert RAW == [[38.2, 18.1, 188.4, 3584.7], [47.5, 15.0, 217.2, 5076.0], [47.5, 18.8, 196.9, 3902.0]]
assert P[:, 0].min() > 32 and P[:, 0].max() < 60 and P[:, 1].min() > 13 and P[:, 1].max() < 21.6

ALT = ("Two scatter plots of the same 342 penguins, bill length across and bill depth up. On the left all birds are "
       "grey dots, and two or three loose clouds show. On the right each bird has the mark of its cluster: filled "
       "dots at short bills, hollow dots at long and deep bills, crosses at long and shallow bills. Rings mark 29 "
       "birds, most of them where the filled and hollow dots meet.")


@figure("c5-kmc-opening", size=(FULL, 2.5), panels=2, aspect="auto", alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.axes(31, 61, 12.5, 22, xlabel=r"\text{bill length (mm)}", ylabel=r"\text{bill depth (mm)}",
               xticks=[35, 40, 45, 50, 55, 60], yticks=[14, 16, 18, 20], origin=(31, 12.5), zero="", over=0.8)
    for p in P[:, :2]:
        a.point(tuple(p), color="muted", r=0.9)
    a.caption = "species hidden"
    for p in P[WRONG, :2]:                         # the rings first, so that the marks stay on top
        b.point(tuple(p), color="ink", hollow=True, r=2.4)
    for p, k in zip(P[:, :2], MATCH[LAB]):
        mark(b, p, k, s=0.28, sy=0.09, r=0.9)
    b.caption = "three k-means clusters"
