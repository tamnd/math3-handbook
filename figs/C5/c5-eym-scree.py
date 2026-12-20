"""C5, Chapter 3, fig:eym-scree. The scree plot of the digits: the variances lambda_1 to lambda_30 of the principal
components, with Kaiser's line at their mean 18.78 and the parallel analysis curve, the mean eigenvalues of the
sample covariance of 50 simulated matrices of size 1797 by 64 with independent normal columns of the same variances
(seed 20260301). The program checks that Kaiser's rule keeps 14 components and parallel analysis 9, with lambda_9 =
40.31 above the curve (38.31) and lambda_10 = 37.01 below it (37.35), and the ends 47 and 19 of the curve that
the ALT text quotes."""

import numpy as np

from _eym import digits, parallel, pca
from mhb.figlib import WIDE, figure

X, _ = digits()
_, LAM, _, _, _ = pca(X)
NULL, _ = parallel(X)
MEAN = LAM.mean()
K_KAISER = int((LAM > MEAN).sum())
K_PA = int(np.argmax(LAM <= NULL))
assert abs(MEAN - 18.78) < 0.005 and K_KAISER == 14 and K_PA == 9
assert np.allclose([LAM[8], NULL[8], LAM[9], NULL[9]], [40.31, 38.31, 37.01, 37.35], atol=0.005)
N = 30
assert round(LAM[0]) == 179 and round(LAM[5]) == 59 and round(LAM[N - 1]) == 5
assert round(NULL[0]) == 47 and round(NULL[N - 1]) == 19

ALT = ("A plot of 30 accent dots, the variances of the digit components against their number. They fall fast from "
       "179 to 59 over the first six and then slowly to about 5. A grey dashed curve, the parallel analysis curve, "
       "falls slowly from 47 to about 19 and crosses the dots between components 9 and 10. A grey horizontal line at "
       "18.8, Kaiser's line, crosses them between components 14 and 15.")


@figure("c5-eym-scree", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def scree(c):
    c.axes(0, 31, 0, 185, xlabel=r"j", ylabel=r"\lambda_j", xticks=[1, 5, 9, 14, 20, 25, 30],
           yticks=[50, 100, 150], over=1)
    c.path([(1, MEAN), (N, MEAN)], color="muted", width=0.6)
    c.text((1, MEAN), "Kaiser", pos="above right", color="muted", size="footnotesize")
    c.curve([(j + 1, NULL[j]) for j in range(N)], color="muted", dash="dashed")
    c.text((22, NULL[21]), "parallel analysis", pos="above", color="muted", size="footnotesize")
    for j in range(N):
        c.point((j + 1, LAM[j]), color="accent", r=1.4)
