"""C5, Chapter 3, fig:eym-penguins. The biplot of the 342 standardized penguins: each bird at its first two scores
divided by their standard deviations, g_i = (z_i1 / sqrt(lambda_1), z_i2 / sqrt(lambda_2)), with one mark for each
species, and each variable as an arrow h_j = (sqrt(lambda_1) v_j1, sqrt(lambda_2) v_j2), its correlations with the
two scores. The inner product of g_i and h_j approximates the standardized value of variable j for bird i. The
program checks the loadings v_1 = (0.455, -0.400, 0.576, 0.548) and v_2 = (0.597, 0.798, 0.002, 0.084), the
arrows, and the share 88.16 percent of the two components. It also checks the four variances 2.754, 0.773,
0.365 and 0.108, the error 161.54 of the biplot, the correlations 0.871 and -0.235 against the inner products 0.870
and -0.134 of the arrows, and the noise variance 0.2362 of probabilistic PCA with two factors."""

import numpy as np

from _eym import PENGUIN_SPECIES, pca, penguins, standardize
from mhb.figlib import WIDE, figure

P, SP = penguins()
Z = standardize(P)
_, LAM, V, S, _ = pca(Z)
assert np.allclose(V[:, 0], [0.455, -0.400, 0.576, 0.548], atol=0.0005)
assert np.allclose(V[:, 1], [0.597, 0.798, 0.002, 0.084], atol=0.0005)
assert abs(100 * LAM[:2].sum() / 4 - 88.16) < 0.005
assert np.allclose(LAM, [2.754, 0.773, 0.365, 0.108], atol=0.0005)   # the variances quoted in the text
G = S[:, :2] / np.sqrt(LAM[:2])
H = V[:, :2] * np.sqrt(LAM[:2])
assert np.allclose(H, [[0.755, 0.525], [-0.664, 0.701], [0.956, 0.002], [0.910, 0.074]], atol=0.0005)
assert G[:, 0].min() > -1.7 and G[:, 0].max() < 2.35 and G[:, 1].min() > -2.4 and G[:, 1].max() < 3.0
# The rank 2 biplot reproduces the standardized data with the error of the two dropped components.
assert abs(np.linalg.norm(Z - G @ H.T) ** 2 - 341 * LAM[2:].sum()) < 1e-8
assert round(341 * LAM[2:].sum(), 2) == 161.54
# The inner products of the arrows approximate the correlations: well for flipper and mass, badly for the bills.
R = Z.T @ Z / 341
HH = H @ H.T
assert [round(R[2, 3], 3), round(HH[2, 3], 3), round(R[0, 1], 3), round(HH[0, 1], 3)] == [0.871, 0.870, -0.235, -0.134]
# Probabilistic PCA with q = 2: the estimate of the noise variance from the eigenvalues of S_n = 341 S / 342.
LN = LAM * 341 / 342
assert round(LN[2:].mean(), 4) == 0.2362
# No bird lies in the box under the tips of the flipper and mass arrows that holds their shared label.
assert not ((G[:, 0] > -0.42) & (G[:, 0] < 0.9) & (G[:, 1] > -0.44) & (G[:, 1] < -0.05)).any()

ALT = ("A scatter plot of 342 birds in three groups: Adelie filled dots on the left, Chinstrap hollow dots above "
       "the middle, Gentoo crosses on the right. Four arrows start at the origin. Flipper length and body mass point "
       "right, along the first axis, and share one label. Bill length points up and to the right. Bill depth points "
       "up and to the left. The Gentoo birds lie in the direction of flipper and mass, away from bill depth.")


def cross(c, p, s, color):
    x, y = p
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=0.5)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=0.5)


@figure("c5-eym-penguins", size=(WIDE, 3.0), alt=ALT)
def penguins_biplot(c):
    c.axes(-1.8, 2.5, -2.5, 3.1, xlabel="g_1", ylabel="g_2", xticks=[-1, 2], yticks=[-2, -1, 1, 2],
           zero="", over=0.15)
    for g, s in zip(G, SP):
        k = PENGUIN_SPECIES.index(s)
        if k == 0:
            c.point(tuple(g), color="series1", r=0.9)
        elif k == 1:
            c.point(tuple(g), color="series2", hollow=True, r=1.1)
        else:
            cross(c, tuple(g), 0.035, "series3")
    for h, name, pos in zip(H[:2], ("bill length", "bill depth"), ("above right", "left")):
        c.text(tuple(h), name, pos=pos, size="footnotesize", halo=True)
    for h in H:
        c.arrow((0, 0), tuple(h), color="ink", width=0.9)
    # The mass arrow nearly covers the flipper arrow, so the two share a label under their tips, clear of the birds.
    c.text((0.88, -0.03), "flipper", pos="below left", size="footnotesize", halo=True)
    c.text((0.88, -0.24), "and body mass", pos="below left", size="footnotesize", halo=True)
    c.text((-0.45, -1.85), "Adelie", color="series1", size="footnotesize", halo=True)
    c.text((-0.5, 2.7), "Chinstrap", color="series2", size="footnotesize", halo=True)
    c.text((1.95, -1.4), "Gentoo", color="series3", size="footnotesize", halo=True)
