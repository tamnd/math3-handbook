"""A1, Chapter 14, fig:pca-opening. The iris flowers in the plane of the petal length and the sepal length.

The 150 flowers of examples/A1/pca/testdata/iris.csv, with the petal length (cm) across and the sepal length (cm) up.
The arrows start at the mean (3.758, 5.843) and are 2 sqrt(lambda_k) w_k, where lambda_k and w_k are the eigenvalues
and the eigenvectors of the 2 x 2 covariance matrix of these two features. The ellipse is the set of points at two
standard deviations from the mean, m + 2 S^{1/2} (cos t, sin t). The method: c14kit.pca computes and checks S, the
eigenvalues 3.662 and 0.140, and the directions.
"""

import math

import numpy as np
from c14kit import ellipse, iris, pca

from mhb.figlib import WIDE, figure, style

X, _ = iris()
P = X[:, [2, 0]]
M, S, LAM, W, _ = pca(P)
assert np.allclose(M, [3.758, 5.84333], atol=1e-5)
assert np.allclose(S, [[3.1163, 1.2743], [1.2743, 0.6857]], atol=1e-4)
assert np.allclose(LAM, [3.6619, 0.1401], atol=1e-4)
ALT = ("A cloud of 150 points with the petal length from 1 to 7 cm across and the sepal length from 4.3 to 7.9 cm up. "
       "A small group sits at the lower left and a longer band runs up to the right. From the mean point a long "
       "coloured arrow points up the band, and a short black arrow points across it. A thin ellipse surrounds most "
       "points.")


@figure("a1-pca-opening", size=(WIDE, 2.9), alt=ALT)
def opening(c):
    c.view(0.0, 8.0, 3.6, 8.6)
    c.axes(0.4, 7.4, 4.0, 8.2, xlabel=r"\text{petal length}", ylabel=r"\text{sepal length}",
           xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[4, 5, 6, 7, 8], origin=(0.4, 4.0), zero="", over=0.3)
    c.curve(ellipse(M, S, 2.0), color="muted", width=style.CTRL)
    for p in P:
        c.point(p, color="ink", r=0.9)
    c.arrow(M, M + 2 * math.sqrt(LAM[0]) * W[:, 0], color="accent", width=style.CURVE, label=r"\mathbf{w}_1",
            pos="below right")
    c.arrow(M, M + 2 * math.sqrt(LAM[1]) * W[:, 1], color="ink", width=style.CURVE)
    c.label(M + 2 * math.sqrt(LAM[1]) * W[:, 1], r"\mathbf{w}_2", pos="above left", gap=4.0)  # outside the ellipse
