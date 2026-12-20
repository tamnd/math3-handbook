"""C5, Chapter 3, fig:eym-reconstruction. The first digit of the file, a zero, and its reconstructions m + V_k V_k^T
(x - m) from k = 1, 2, 5, 10 and 20 components. The program checks the label and the relative errors
||(x - m) - V_k V_k^T (x - m)|| / ||x - m|| of the centred image, 1.00, 0.74, 0.48, 0.38 and 0.26, and the first two
scores -1.26 and -21.27 of the digit."""

import numpy as np

from _eym import digits, grey, pca
from mhb.figlib import FULL, figure

X, LAB = digits()
M, _, V, Z, _ = pca(X)
KS = (1, 2, 5, 10, 20)
x = X[0]
assert LAB[0] == 0
assert np.allclose(Z[0, :2], [-1.26, -21.27], atol=0.005)   # the first two scores of this zero, quoted in the text
REC = {k: M + V[:, :k] @ (V[:, :k].T @ (x - M)) for k in KS}
ERR = [np.linalg.norm(x - REC[k]) / np.linalg.norm(x - M) for k in KS]
assert np.allclose(ERR, [1.00, 0.74, 0.48, 0.38, 0.26], atol=0.005)

ALT = ("Six grey squares of 8 by 8 cells. The first is a handwritten zero, a dark oval ring. The next five are its "
       "reconstructions from 1, 2, 5, 10 and 20 components. With 1 component the picture is close to the blurred "
       "mean digit. With 2 the ring appears, with 5 and 10 its shape sharpens, and with 20 it is close to the zero.")


@figure("c5-eym-reconstruction", size=(FULL, 1.15), panels=6, alt=ALT)
def reconstruction(*cs):
    grey(cs[0], x.reshape(8, 8), 0, 0, 1)
    cs[0].caption = "digit"
    for c, k in zip(cs[1:], KS):
        grey(c, REC[k].reshape(8, 8), 0, 0, 1)
        c.caption = f"$k = {k}$"
