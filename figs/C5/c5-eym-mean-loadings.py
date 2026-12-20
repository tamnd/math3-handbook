"""C5, Chapter 3, fig:eym-mean-loadings. The mean digit and the first six loadings v_1 to v_6 of the digits, each
drawn as an 8 by 8 image. The mean runs from white (0) to black (16). A loading runs from white (-0.4) through grey
(0) to black (0.4). The program checks that each loading is a unit vector, that the loadings are orthogonal, that
their entries lie in [-0.4, 0.4], and the variances 179.01, 163.72, 141.79, 101.10, 69.51 and 59.11. It checks the
patterns that the text and the ALT text describe: v_1 is positive at the left of the lower middle (rows 5 and 6,
columns 2 to 5, counted from 1) and negative at the top and bottom of column 3 and at the upper right; v_2 is a
positive bar in columns 4 and 5 and negative at the lower right and in column 3. It also checks the class means of
the scores that the text quotes: 22.3, 16.2 and 5.4 on z_1 for the fours, sixes and ones, and 15.8, 12.7 and -21.1
on z_2 for the sevens, ones and zeros."""

import numpy as np

from _eym import digits, grey, pca
from mhb.figlib import FULL, figure

X, LABEL = digits()
M, LAM, V, _, _ = pca(X)
assert np.allclose(V[:, :6].T @ V[:, :6], np.eye(6), atol=1e-12)
assert np.abs(V[:, :6]).max() < 0.4
assert np.allclose(LAM[:6], [179.01, 163.72, 141.79, 101.10, 69.51, 59.11], atol=0.005)
assert M.max() < 16 and M.min() == 0
B1, B2 = V[:, 0].reshape(8, 8), V[:, 1].reshape(8, 8)
assert B1[4:6, 1:5].mean() > 0.15 and B1[[0, 1, 7], 2].max() < -0.2 and B1[1:4, 4:6].mean() < -0.1
assert B2[2:7, 3:5].min() > 0.04 and B2[4:8, 5:7].mean() < -0.1 and B2[2:7, 2].mean() < -0.1
Z = (X - M) @ V[:, :2]
ZBAR = {d: Z[LABEL == d].mean(axis=0) for d in range(10)}
assert [round(ZBAR[d][0], 1) for d in (4, 6, 1)] == [22.3, 16.2, 5.4]
assert [round(ZBAR[d][1], 1) for d in (7, 1, 0)] == [15.8, 12.7, -21.1]
assert max(ZBAR, key=lambda d: ZBAR[d][0]) == 4 and max(ZBAR, key=lambda d: ZBAR[d][1]) == 7

ALT = ("Seven small grey squares of 8 by 8 cells. The first is the mean digit, a blurred dark ring with a lighter "
       "centre, wider at the top. The other six are the loadings, mid-grey on average with darker and lighter "
       "patches. The first loading is dark at the left of the lower middle, and light at the top and bottom "
       "of the centre columns and at the upper right. The second is a dark vertical bar in the two middle columns, "
       "light at the lower right and in the column left of the bar. The later ones show finer patterns of patches.")


@figure("c5-eym-mean-loadings", size=(FULL, 1.05), panels=7, alt=ALT)
def mean_loadings(*cs):
    grey(cs[0], M.reshape(8, 8), 0, 0, 1)
    cs[0].caption = "mean"
    for j, c in enumerate(cs[1:]):
        grey(c, V[:, j].reshape(8, 8), 0, 0, 1, lo=-0.4, hi=0.4)
        c.caption = f"$v_{j + 1}$"
