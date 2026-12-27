"""P6, Chapter 9, fig:ltim-occupation. The band estimates of the local time at 0 on one path.

The path of ex:ltim-one-path (seed 2110, 2^16 steps on [0, 1], examples/P6/localtime). (a) The path with the band
|x| < 0.1 shaded. (b) The running estimates (1/(2 eps)) h #{j < k : |B_j| < eps} for eps = 0.1 (dashed), 0.03
(dotted) and 0.01 (dash dot), and the sums of Tanaka's formula (solid). At t = 1 they are 1.0691, 0.7680, 0.7591 and
0.7582, the numbers of TestOnePath.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _ltim import STEPS, band, path, tanaka, thin

X = path(2110)
T = np.linspace(0, 1, STEPS + 1)
H = 1.0 / STEPS
EST = {e: band(X, H, e) for e in (0.1, 0.03, 0.01)}
LT = tanaka(X)

assert abs(EST[0.1][-1] - 1.0691) < 1e-4 and abs(EST[0.03][-1] - 0.7680) < 1e-4
assert abs(EST[0.01][-1] - 0.7591) < 1e-4 and abs(LT[-1] - 0.7582) < 1e-4
assert abs(X.min() + 1.1316) < 1e-4 and abs(X.max() - 0.5862) < 1e-4 and abs(X[-1] + 0.0741) < 1e-4
assert max(EST[0.1].max(), LT.max()) < 1.1

ALT = ("Two panels. The first one shows a ragged path from 0 over [0, 1], between about -1.13 and 0.59, with a "
       "shaded horizontal band from -0.1 to 0.1. The path stays near the band at first, rises to about 0.59, makes a "
       "long excursion below the band down to about -1.13, and comes back to the band near the end. The second one shows four increasing curves that rise in the "
       "same stretches of time and stay flat in between; the dashed one ends highest, near 1.07, and the other "
       "three end close together near 0.76.")


@figure("p6-ltim-occupation", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def occupation(a, b):
    a.axes(0, 1, -1.2, 0.7, xlabel="t", ylabel="B_t", xticks=[0.5, 1], yticks=[-1, -0.5, 0.5], over=0.06,
           origin=(0, -1.2), zero="")
    a.region([(0, -0.1), (1, -0.1), (1, 0.1), (0, 0.1)], color="series1")
    a.curve(thin(T, X, 300), color="series1", width=0.5)
    b.axes(0, 1, 0, 1.15, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06, zero="0")
    b.curve(thin(T, EST[0.1], 300), color="series2", width=0.7, dash="dashed")
    b.curve(thin(T, EST[0.03], 300), color="series3", width=0.7, dash="dotted")
    b.curve(thin(T, EST[0.01], 300), color="series4", width=0.7, dash="dash dot")
    b.curve(thin(T, LT, 300), color="series1", width=0.7)
