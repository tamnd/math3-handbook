"""C5, Chapter 8, fig:gmm-missing. Horsepower against weight for the 398 cars of Auto MPG, 6 of which have no
horsepower. EM for the bivariate normal distribution of (weight, horsepower) starts from the mean and covariance
(divisor n) of the data with each missing horsepower replaced by the mean 104.47 of the 392 observed ones, and stops
after 5 steps. The program checks the start log-likelihood -4964.4461 and the final -4964.3451, the least squares
line -12.18 + 0.03918 weight of the 392 complete cars, that the EM slope equals the least squares slope, the
conditional standard deviation tau = 19.32, and the six EM fills, which lie on the line."""

import math

import numpy as np

from _gmm import cars, complete_case, em_missing, loglik_missing, start_missing
from mhb.figlib import FULL, figure

X, Y = cars()
MISS = np.isnan(Y)
assert MISS.sum() == 6 and len(X) == 398
D0 = start_missing(X, Y)
assert round(D0.my, 2) == 104.47 and round(loglik_missing(X, Y, D0), 4) == -4964.4461
D, FILL, TRACE, STEPS = em_missing(X, Y, D0)
assert STEPS == 5 and round(TRACE[-1], 4) == -4964.3451
A, B, RSS, M = complete_case(X, Y)
assert M == 392 and round(A, 2) == -12.18 and round(B, 5) == 0.03918 and abs(D.beta() - B) < 1e-9
TAU = math.sqrt(D.tau2())
assert round(TAU, 2) == 19.32
FILLS = FILL[MISS]
assert [round(v, 2) for v in FILLS] == [67.97, 100.45, 59.71, 101.63, 78.71, 106.72]
assert np.allclose(FILLS, A + B * X[MISS], atol=1e-6)
assert X.min() >= 1600 and X.max() <= 5200 and np.nanmin(Y) >= 40 and np.nanmax(Y) <= 230
assert (FILLS - TAU).min() > 40

ALT = ("A scatter plot of horsepower against weight for 392 cars, rising from lower left to upper right, with a "
       "straight line through the cloud. Six cars without a horsepower, at weights from about 1800 to 3000 "
       "pounds, are drawn twice: as hollow dots on a level of 104.47, and as filled dots on the line, five of them "
       "lower. A vertical bar of about 19 above and below each filled dot shows the spread of horsepower at that "
       "weight.")


@figure("c5-gmm-missing", size=(FULL, 2.5), aspect="auto", alt=ALT)
def missing(c):
    c.axes(1500, 5300, 30, 240, xlabel=r"\text{weight (lb)}", ylabel=r"\text{horsepower}",
           xticks=[2000, 3000, 4000, 5000], yticks=[50, 100, 150, 200], origin=(1500, 30), zero="", over=0.3)
    for x, y in zip(X[~MISS], Y[~MISS]):
        c.point((x, y), color="muted", r=0.8)
    c.segment((1600, A + B * 1600), (5200, A + B * 5200), color="ink", width=0.8)
    for x, f in zip(X[MISS], FILLS):
        c.segment((x, f - TAU), (x, f + TAU), color="series1", width=0.6)
        c.point((x, D0.my), color="series2", hollow=True, r=1.8)
        c.point((x, f), color="series1", r=1.8)
