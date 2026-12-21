"""C5, Chapter 4, fig:rgl-recovery. Simulated sparse problems: p = 200 columns, the true vector (1, -1, 1, ...) on
the first k coordinates and 0 elsewhere, the n by p matrix X and the noise of standard deviation 0.5 drawn with the
seed 1000 n + t for the trial t = 0, ..., 99. The lasso with lam = 2 sigma sqrt(2 ln p / n) is solved by coordinate
descent. Each dot is the share of the 100 trials in which its nonzero coefficients are exactly the first k, for
k = 5 and k = 10. The ticks on the axis are n = 2 k ln(p - k). The program checks the shares of the text and the
bound of the slow rate."""

import math

import numpy as np

from _rgl import P_SIM, ROWS_SIM, recovery
from mhb.figlib import FULL, figure

R5, R10 = recovery(5), recovery(10)
at = ROWS_SIM.index
assert [R5[at(n), 0] for n in (20, 60, 100)] == [0.0, 0.48, 0.94] and np.all(R5[at(160):, 0] == 1)
assert [R10[at(n), 0] for n in (60, 100, 200)] == [0.0, 0.42, 0.99]
assert np.all(R5[:, 1] == R10[:, 1]) and round(R5[:, 1].mean(), 2) == 0.78
assert R5[:, 2].max() < 0.29 and R10[:, 2].max() < 0.29
T5, T10 = (2 * k * math.log(P_SIM - k) for k in (5, 10))
assert round(T5) == 53 and round(T10) == 105

ALT = ("Two rows of dots, the share of 100 simulated problems in which the lasso finds the true support, against "
       "the number n of rows from 20 to 300. For 5 true coefficients the share rises from 0 at n = 20 through 0.48 "
       "at n = 60 to 1 from n = 160 on. For 10 true coefficients it stays 0 up to n = 60, is 0.42 at n = 100 and "
       "reaches 0.99 at n = 200. Each rise passes one half near n = 2k ln(p - k), 53 and 105.")


@figure("c5-rgl-recovery", size=(FULL, 2.3), aspect="auto", alt=ALT)
def rec(c):
    c.axes(0, 315, 0, 1.05, xlabel="n", ylabel="", xticks=[0, 50, 100, 150, 200, 250, 300],
           yticks=[0.25, 0.5, 0.75, 1], origin=(0, 0), zero="", over=0.02)
    for R, col, dash, name in ((R5, "series1", "solid", "k = 5"), (R10, "series2", "dashed", "k = 10")):
        pts = list(zip(ROWS_SIM, R[:, 0]))
        c.path(pts, color=col, width=0.8, dash=dash)
        for p in pts:
            c.point(p, color=col, r=1.5)
    c.label((60, 0.75), "k = 5", pos="left", size="footnotesize", color="series1")
    c.label((160, 0.55), "k = 10", pos="right", size="footnotesize", color="series2")
    for t, col in ((T5, "series1"), (T10, "series2")):
        c.path([(t, 0), (t, 0.06)], color=col, width=1.0)
