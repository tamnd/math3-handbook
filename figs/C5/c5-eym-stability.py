"""C5, Chapter 3, fig:eym-stability. The first principal directions of 200 simulated samples of size n = 50 from a
normal law with mean 0 and covariance diag(4, 1) (left, large gap) and diag(1.2, 1) (right, small gap), seed
20260302, each drawn as a segment through the origin. The true first direction is e_1. The program checks the
median angles 3.8 and 28.3 degrees and the largest angles 14.6 and 89.8 degrees, and the sin theta bound of
@thm:eym-direction-stability for every sample with delta = lambda_1(S) - lambda_2(Sigma) > 0 (all 200 on the left,
194 on the right). It also runs the bootstrap of the first direction of the standardized penguins quoted in the
text: 1000 resamples (seed 20260303) with median angle 1.8 degrees and 95th percentile 4.3 degrees."""

import math

import numpy as np

from _eym import angle_deg, pca, penguins, standardize
from mhb.figlib import FULL, figure

RNG = np.random.default_rng(20260302)
CASES = ((4.0, 1.0), (1.2, 1.0))
DIRS, ANG, NPOS = [], [], []
for lams in CASES:
    Sig = np.diag(lams)
    dirs, ang, npos = [], [], 0
    for _ in range(200):
        S = np.cov(RNG.standard_normal((50, 2)) @ np.sqrt(Sig), rowvar=False)
        w, Q = np.linalg.eigh(S)
        u = Q[:, -1]
        dirs.append(u)
        ang.append(angle_deg(u, np.array([1.0, 0.0])))
        delta = w[-1] - lams[1]
        if delta > 0:
            npos += 1
            assert math.sin(math.radians(ang[-1])) <= np.linalg.norm(S - Sig, 2) / delta + 1e-12
    DIRS.append(dirs)
    ANG.append(np.array(ang))
    NPOS.append(npos)
assert NPOS == [200, 194]
assert [round(float(np.median(a)), 1) for a in ANG] == [3.8, 28.3]
assert [round(float(a.max()), 1) for a in ANG] == [14.6, 89.8]

P, _ = penguins()
Z = standardize(P)
V1 = pca(Z)[2][:, 0]
rng = np.random.default_rng(20260303)
BOOT = np.array([angle_deg(pca(Z[rng.integers(0, len(Z), len(Z))])[2][:, 0], V1) for _ in range(1000)])
assert round(float(np.median(BOOT)), 1) == 1.8 and round(float(np.percentile(BOOT, 95)), 1) == 4.3

ALT = ("Two panels, each with 200 thin line segments through the origin. On the left, with the variances 4 and 1, "
       "the segments form a narrow fan around the horizontal axis, all within 15 degrees of it. On the right, with "
       "the variances 1.2 and 1, the segments point in all directions, though more of them lie near the horizontal.")


@figure("c5-eym-stability", size=(FULL, 2.5), panels=2, alt=ALT)
def stability(a, b):
    for c, dirs, lams in zip((a, b), DIRS, CASES):
        c.path([(-1.15, 0), (1.15, 0)], color="light", width=0.4)
        c.path([(0, -1.15), (0, 1.15)], color="light", width=0.4)
        for u in dirs:
            c.segment(tuple(-u), tuple(u), color="accent", width=0.3)
        c.caption = rf"$\Sigma = \operatorname{{diag}}({lams[0]:g}, {lams[1]:g})$"
