"""P2, Chapter 12, fig:nlm-gauss-markov (03-nlm-gauss-markov.md). Least squares against the end-point line.

The method: numpy seed 12, 300 sets of five spring readings y = 1.3 + 0.9 x + e at x = 1, ..., 5 with e normal of sd
0.8. For each set, the end-point line (slope (y5 - y1)/4, intercept ybar - 3 slope) and least squares. The ellipses
hold 95 percent of the normal laws N(beta, 0.64 Sigma) with Sigma the matrices of ex:nlm-endpoint, so k = 5.991.
The program checks those matrices, that their difference is positive semidefinite, that the two ellipses touch in
the direction (1, 3), and that 92 to 98 percent of each cloud lies in its ellipse.
"""

import math

import numpy as np
from nlmkit import SPRING, SX, ellipse

from mhb.figlib import FULL, figure, style

BETA, SIG, K = np.array([1.3, 0.9]), 0.8, 5.991
G = np.linalg.inv(SPRING.T @ SPRING)
LT = np.array([[0.2 - 3 * np.array([-0.25, 0, 0, 0, 0.25])[i] for i in range(5)], [-0.25, 0, 0, 0, 0.25]])
ST, SH = LT @ LT.T, G
assert np.allclose(ST, [[1.325, -0.375], [-0.375, 0.125]]) and np.allclose(SH, [[1.1, -0.3], [-0.3, 0.1]])
assert np.linalg.eigvalsh(ST - SH).min() > -1e-12
A = np.array([1.0, 3])
assert abs(A @ ST @ A - A @ SH @ A) < 1e-12
TOUCH = [BETA + s * SIG * math.sqrt(K) * SH @ A / math.sqrt(A @ SH @ A) for s in (1, -1)]

RNG = np.random.default_rng(12)
Ys = (SPRING @ BETA)[None, :] + RNG.normal(0, SIG, (300, 5))
BH = Ys @ (G @ SPRING.T).T
BT = Ys @ LT.T
assert np.allclose(LT @ SPRING, np.eye(2)) and abs(SX @ np.ones(5) - 15) < 1e-12


def inside(B, S):
    D = B - BETA
    return float(np.mean(np.einsum("ij,jk,ik->i", D, np.linalg.inv(SIG ** 2 * S), D) <= K))


assert 0.92 <= inside(BH, SH) <= 0.98 and 0.92 <= inside(BT, ST) <= 0.98
ALT = ("Two clouds of 300 points each in the plane of intercept and slope, both centred at (1.3, 0.9) and tilted "
       "down to the right. The cloud of the end-point line is wider. Its ellipse contains the least squares ellipse, "
       "and the two ellipses touch at two marked points.")


@figure("p2-nlm-gauss-markov", size=(FULL, 2.6), aspect="auto", alt=ALT)
def gm(a):
    a.axes(-1.5, 4.5, -0.1, 1.9, xlabel=r"\beta_0", ylabel=r"\beta_1", xticks=[-1, 0, 1, 2, 3, 4],
           yticks=[0.5, 1, 1.5], origin=(-1.5, -0.1), zero="", over=0.15)
    for b in BT:
        a.point(tuple(b), color="series2", r=0.7, hollow=True)
    for b in BH:
        a.point(tuple(b), color="series1", r=0.6)
    a.path(ellipse(BETA, SIG ** 2 * ST, K), color="series2", width=style.CURVE, dash="dashed", closed=True)
    a.path(ellipse(BETA, SIG ** 2 * SH, K), color="series1", width=style.CURVE, closed=True)
    for p in TOUCH:
        a.point(tuple(p), color="ink", r=1.8)
    a.label((3.3, 1.75), r"\text{end points}", pos="right", size="footnotesize", color="series2")
    a.label((3.3, 1.6), r"\text{least squares}", pos="right", size="footnotesize", color="series1")


for p in TOUCH:
    for S in (SH, ST):
        d = p - BETA
        assert abs(d @ np.linalg.inv(SIG ** 2 * S) @ d - K) < 1e-9
