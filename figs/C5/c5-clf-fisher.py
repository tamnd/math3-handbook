"""C5, Chapter 5, fig:clf-fisher. The 342 penguins, with the four measurements standardized, on their two
discriminant coordinates z = (w_1^T x, w_2^T x). The directions are the eigenvectors of S_W^{-1} B for the eigenvalues
15.02 and 2.32, scaled so that the pooled variance within the species along each is 1: w_1 = (-0.48, 2.05, -1.21,
-1.04) and w_2 = (2.28, 0.04, -0.19, -1.37). LDA fitted to all 342 penguins misplaces 4, circled: one Adelie called a
Chinstrap and three Chinstraps called Adelie. The program checks these numbers."""

import numpy as np

from _clf import Gaussian, confusion, fisher, mark, penguins_std
from mhb.figlib import WIDE, figure

X, Y = penguins_std()
VALS, W = fisher(X, Y, 3)
assert np.allclose(VALS[:2], [15.02, 2.32], atol=0.005) and np.abs(VALS[2:]).max() < 1e-10
assert np.allclose(W[0], [-0.48, 2.05, -1.21, -1.04], atol=0.005)
assert np.allclose(W[1], [2.28, 0.04, -0.19, -1.37], atol=0.005)
Z = X @ W[:2].T
WIN = sum((Z[Y == k] - Z[Y == k].mean(0)).T @ (Z[Y == k] - Z[Y == k].mean(0)) for k in range(3)) / (342 - 3)
assert np.allclose(WIN, np.eye(2), atol=1e-12)
PRED = Gaussian(X, Y, 3, True).predict(X)
CM = confusion(PRED, Y, 3)
BAD = np.flatnonzero(PRED != Y)
assert BAD.tolist() == [72, 294, 304, 328] and CM[0, 1] == 1 and CM[1, 0] == 3
MEANS = np.array([Z[Y == k].mean(0) for k in range(3)])
assert np.allclose(MEANS, [[3.29, -1.11], [1.93, 2.95], [-5.10, -0.26]], atol=0.005)
assert Z[:, 0].min() > -7 and Z[:, 0].max() < 6.1 and Z[:, 1].min() > -4.2 and Z[:, 1].max() < 7.1

ALT = ("A scatter plot of 342 penguins on two axes. The Gentoo crosses form a cloud on the far left around (-5, 0). "
       "The Adelie filled dots lie on the right around (3, -1), and the Chinstrap hollow dots above them around "
       "(2, 3). Four points near the border of the Adelie and Chinstrap clouds are circled.")


@figure("c5-clf-fisher", size=(WIDE, 2.9), aspect="equal", alt=ALT)
def fisher_plot(c):
    c.axes(-7.5, 6.5, -4.5, 7.5, xlabel="z_1", ylabel="z_2", xticks=[-6, -4, -2, 2, 4, 6], yticks=[-4, -2, 2, 4, 6],
           over=0.4, halo=("x-6", "x-4", "x2", "x4", "x6"))
    for z, y in zip(Z, Y):
        mark(c, z, y, s=0.11, r=0.9)
    for i in BAD:
        c.circle(tuple(Z[i]), 0.24, color="ink", width=0.5)
    c.text((-5.1, 3.4), "Gentoo", color="series3", size="footnotesize", halo=True)
    c.text((-1.3, -3.0), "Adelie", color="series1", size="footnotesize", halo=True)
    c.text((1.0, 6.4), "Chinstrap", color="series2", size="footnotesize", halo=True)
