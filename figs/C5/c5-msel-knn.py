"""C5, Chapter 6, fig:msel-knn. The squared bias, the variance and their sum for k-nearest neighbour regression
on the simulated data of fig:msel-bias-variance (50 points, seed 2, noise standard deviation 0.5), averaged over 201
equally spaced points of [-1, 1], against k from 1 to 50, computed exactly. The program checks the numbers that the
text quotes: the sum is least at k = 9, 0.049; the variance is 0.25 at k = 1; at k = 50 the fit is the mean of all
responses and the squared bias is 1.02, the same as for the polynomial of degree 0."""

import numpy as np

from _msel import SIM_KS, knn_bias_var, poly_bias_var
from mhb.figlib import WIDE, figure

BV = np.array([knn_bias_var(k) for k in SIM_KS])
B2, VA = BV[:, 0], BV[:, 1]
TOT = B2 + VA
k = int(np.argmin(TOT))
assert SIM_KS[k] == 9 and round(TOT[k], 3) == 0.049 and VA[0] == 0.25
assert abs(B2[-1] - poly_bias_var(0)[0]) < 1e-12 and round(B2[-1], 2) == 1.02

ALT = ("Three curves against k from 1 to 50. The variance 0.25/k falls from 0.25 toward 0. The squared bias starts "
       "near 0, stays small up to about k = 10, and then climbs to 1.02 at k = 50. Their sum falls from 0.26 to its "
       "least value 0.049 at k = 9 and then climbs with the bias.")


@figure("c5-msel-knn", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def knn(c):
    c.axes(0, 52, 0, 1.05, xlabel="k", ylabel="", xticks=[1, 10, 20, 30, 40, 50], yticks=[0.25, 0.5, 0.75, 1],
           origin=(0, 0), zero="0", over=0.05)
    c.path(list(zip(SIM_KS, B2)), color="series1", width=1.0)
    c.path(list(zip(SIM_KS, VA)), color="series2", width=1.0)
    c.path(list(zip(SIM_KS, TOT)), color="series3", width=1.0)
    c.point((SIM_KS[k], TOT[k]), color="series3", r=1.8)
    c.text((35, 0.82), "bias squared", pos="right", color="series1", size="footnotesize")
    c.text((24, 0.62), "sum", pos="left", color="series3", size="footnotesize")
    c.text((3, 0.22), "variance", pos="right", color="series2", size="footnotesize")
