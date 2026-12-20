"""C5, Chapter 7, fig:kmc-elbow. Three ways to choose k for the 342 standardized penguins, k = 1, ..., 8. Left: the
least within-cluster sum of squares W_k found by 20 k-means++ runs, from W_1 = 1364 down. Middle: the mean
silhouette of the best of 20 runs with seed 1 for each k = 2, ..., 8. Right: the gap statistic with B = 20
reference sets uniform in the bounding box of the data and 20 runs for each fit (seed 20261220), with bars of one
standard error s_k. The program checks the numbers of the text: W_k, the mean silhouettes, Gap(k), s_k, and the
choices k = 2 by the largest mean silhouette and k = 5 by the rule of Tibshirani, Walther and Hastie."""

import math

import numpy as np

from _kmc import Rng, gap, kmeans, penguins, silhouette, standardize
from mhb.figlib import FULL, figure

P, _ = penguins()
Z = standardize(P)
LOGW, GAP, SE = gap(Rng(20261220), Z, 8, B=20, runs=20)
W = np.exp(LOGW)
assert np.allclose(W, [1364, 564.0535, 378.2832, 299.5212, 231.9248, 203.7950, 186.4896, 170.9831], atol=5e-5)
assert np.allclose(GAP, [0.5191, 1.1268, 1.3552, 1.4405, 1.5750, 1.5931, 1.5807, 1.5761], atol=5e-5)
assert np.allclose(SE, [0.0220, 0.0218, 0.0187, 0.0221, 0.0196, 0.0241, 0.0242, 0.0213], atol=5e-5)
CHOICE = min(k for k in range(1, 8) if GAP[k - 1] >= GAP[k] - SE[k])
assert CHOICE == 5
SIL = [float(silhouette(Z, kmeans(Rng(1), Z, k, runs=20)[0]).mean()) for k in range(2, 9)]
assert [round(s, 4) for s in SIL] == [0.5315, 0.4472, 0.3996, 0.3789, 0.3693, 0.3309, 0.2855]
assert int(np.argmax(SIL)) + 2 == 2

ALT = ("Three small plots against k from 1 to 8. Left: the within-cluster sum of squares falls from 1364 at k = 1 to "
       "564 at k = 2 and 378 at k = 3, then slowly to 171; the bend is at k = 2 or 3. Middle: the mean silhouette "
       "is largest, 0.53, at k = 2 and falls to 0.29 at k = 8. Right: the gap statistic rises from 0.52 to a flat "
       "top near 1.58 at k = 5 to 8, with short error bars. Rings mark k = 2 in the middle plot and k = 5, the choice of the gap rule, on the right.")


@figure("c5-kmc-elbow", size=(FULL, 1.9), panels=3, aspect="auto", share=False, alt=ALT)
def elbow(a, b, c):
    a.axes(0.3, 8.6, 0, 1450, xlabel="k", ylabel="W_k", xticks=range(1, 9), yticks=[500, 1000], origin=(0.3, 0),
           zero="", over=0.3)
    a.path([(k, w) for k, w in zip(range(1, 9), W)], color="accent", width=0.8)
    for k, w in zip(range(1, 9), W):
        a.point((k, w), color="accent", r=1.4)
    b.axes(0.3, 8.6, 0.2, 0.56, xlabel="k", ylabel=r"\bar{s}", xticks=range(1, 9), yticks=[0.3, 0.4, 0.5],
           origin=(0.3, 0.2), zero="", over=0.3)
    b.point((2, SIL[0]), color="ink", hollow=True, r=3.0)   # the choice, ringed under the dots
    b.path([(k, s) for k, s in zip(range(2, 9), SIL)], color="accent", width=0.8)
    for k, s in zip(range(2, 9), SIL):
        b.point((k, s), color="accent", r=1.4)
    c.axes(0.3, 8.6, 0.4, 1.7, xlabel="k", ylabel=r"\operatorname{Gap}(k)", xticks=range(1, 9),
           yticks=[0.5, 1.0, 1.5], origin=(0.3, 0.4), zero="", over=0.3)
    c.point((CHOICE, GAP[CHOICE - 1]), color="ink", hollow=True, r=3.0)
    c.path([(k, g) for k, g in zip(range(1, 9), GAP)], color="accent", width=0.8)
    for k, g, s in zip(range(1, 9), GAP, SE):
        c.segment((k, g - s), (k, g + s), color="ink", width=0.6)
        for e in (g - s, g + s):
            c.segment((k - 0.12, e), (k + 0.12, e), color="ink", width=0.6)
        c.point((k, g), color="accent", r=1.4)
    a.caption = "within-cluster sum of squares"
    b.caption = "mean silhouette"
    c.caption = "gap statistic"
    assert math.isclose(W[0], 1364, abs_tol=1e-9)
