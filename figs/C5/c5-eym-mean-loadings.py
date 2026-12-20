"""C5, Chapter 3, fig:eym-mean-loadings. The mean digit and the first six loadings v_1 to v_6 of the digits, each
drawn as an 8 by 8 image. The mean runs from white (0) to black (16). A loading runs from white (-0.4) through grey
(0) to black (0.4). The program checks that each loading is a unit vector, that the loadings are orthogonal, that
their entries lie in [-0.4, 0.4], and the variances 179.01, 163.72, 141.79, 101.10, 69.51 and 59.11."""

import numpy as np

from _eym import digits, grey, pca
from mhb.figlib import FULL, figure

X, _ = digits()
M, LAM, V, _, _ = pca(X)
assert np.allclose(V[:, :6].T @ V[:, :6], np.eye(6), atol=1e-12)
assert np.abs(V[:, :6]).max() < 0.4
assert np.allclose(LAM[:6], [179.01, 163.72, 141.79, 101.10, 69.51, 59.11], atol=0.005)
assert M.max() < 16 and M.min() == 0

ALT = ("Seven small grey squares of 8 by 8 cells. The first is the mean digit, a blurred dark ring with a lighter "
       "centre, wider at the top. The other six are the loadings, mid-grey on average with darker and lighter "
       "patches. The first loading is dark in the middle column and light on the left and right edges. The "
       "second is dark at the top and light in the lower middle. The later ones show finer patterns of patches.")


@figure("c5-eym-mean-loadings", size=(FULL, 1.05), panels=7, alt=ALT)
def mean_loadings(*cs):
    grey(cs[0], M.reshape(8, 8), 0, 0, 1)
    cs[0].caption = "mean"
    for j, c in enumerate(cs[1:]):
        grey(c, V[:, j].reshape(8, 8), 0, 0, 1, lo=-0.4, hi=0.4)
        c.caption = f"$v_{j + 1}$"
