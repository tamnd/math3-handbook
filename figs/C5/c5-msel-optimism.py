"""C5, Chapter 6, fig:msel-optimism. Ridge regression of the 1199 training wines of Chapter 4 for the weights
lam = 10^(k/20), k = -40, ..., 120: the training error, the error on the 400 test wines (seed 4) and Mallows's Cp
with sigma^2 = 0.416 from least squares and the trace 1 + df(lam), against df(lam). The program checks the numbers
the text quotes: Cp is least at lam = 35.5, df 10.2, where it is 0.420, the training error 0.412 and the test error
0.433; the test error is least, 0.430, at df 8.07; at df near 0 the training error is 0.656 and the test error
0.634."""

import numpy as np

from _msel import RidgeWines
from mhb.figlib import WIDE, figure

R = RidgeWines()
T = R.table()
DF = np.array([t["df"] for t in T])
TR = np.array([t["train"] for t in T])
TE = np.array([t["test"] for t in T])
CP = np.array([t["cp"] for t in T])
i, j = int(np.argmin(CP)), int(np.argmin(TE))
assert round(R.sigma2, 3) == 0.416
assert round(T[i]["lam"], 1) == 35.5 and round(DF[i], 1) == 10.2 and round(CP[i], 3) == 0.420
assert round(TR[i], 3) == 0.412 and round(TE[i], 3) == 0.433
assert round(TE[j], 3) == 0.430 and round(DF[j], 2) == 8.07
assert round(TR[-1], 3) == 0.656 and round(TE[-1], 3) == 0.634 and DF[-1] < 0.02
assert np.all(np.diff(TR) > 0) and np.all(CP > TR) and round(TE[0], 3) == 0.436

ALT = ("Three curves against the effective degrees of freedom of ridge regression, from 0 to 11. The training error "
       "falls from 0.656 to 0.412. The test error falls from 0.634 to 0.430 at 8.07 degrees of freedom and then rises "
       "a little to 0.436. Mallows's Cp lies above the training error, close to the test error, and is least at 10.2 "
       "degrees of freedom.")


@figure("c5-msel-optimism", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def optimism(c):
    c.axes(0, 11.2, 0.4, 0.67, xlabel=r"\operatorname{df}(\lambda)", ylabel=r"\text{error}",
           xticks=[0, 2, 4, 6, 8, 10], yticks=[0.45, 0.5, 0.55, 0.6, 0.65], origin=(0, 0.4), zero="", over=0.012)
    c.path(list(zip(DF, TR)), color="series1", width=1.0)
    c.path(list(zip(DF, TE)), color="series2", width=1.0)
    c.path(list(zip(DF, CP)), color="series3", width=1.0, dash="dashed")
    c.point((DF[i], CP[i]), color="series3", r=1.8)
    c.point((DF[j], TE[j]), color="series2", r=1.8)
    c.text((3.0, 0.50), "training", pos="below left", color="series1", size="footnotesize")
    c.text((2.0, 0.60), "test", pos="left", color="series2", size="footnotesize")
    c.text((4.6, 0.49), "Cp", pos="right", color="series3", size="footnotesize")
