"""C13, Chapter 3, fig:vred-opening. Four estimators of the integral of e^x over [0, 1], each with four values of f:
the crude mean of four points, the mean of two antithetic pairs, the mean of four points with the control x and
beta* = 12 (1 - (e - 1)/2), and one point in each of four strata. Each row shows 300 replicates, from numpy's
generator with the seed 3100 + row. Checked: the sample variance of 20000 replicates of each estimator, with the
seed 3200 + row, lies within 5 per cent of the exact variance 0.060509, 0.001956, 0.000985, 0.004134."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

E = math.e
THETA = E - 1
BETA = 12 * (1 - THETA / 2)


def crude(u):
    return np.exp(u).mean(axis=1)


def anti(u):
    v = u[:, :2]
    return ((np.exp(v) + np.exp(1 - v)) / 2).mean(axis=1)


def control(u):
    return (np.exp(u) - BETA * (u - 0.5)).mean(axis=1)


def strata(u):
    return np.exp((np.arange(4) + u) / 4).mean(axis=1)


METHODS = [("crude", crude, 0.060509), ("antithetic", anti, 0.001956), ("control", control, 0.000985),
           ("strata", strata, 0.004134)]
ROWS = []
for i, (name, g, exact) in enumerate(METHODS):
    check = g(np.random.default_rng(3200 + i).random((20000, 4)))
    assert abs(check.var(ddof=1) - exact) <= 0.05 * exact, (name, check.var(ddof=1))
    ROWS.append(g(np.random.default_rng(3100 + i).random((300, 4))))
JIT = [np.random.default_rng(3300 + i).uniform(-0.28, 0.28, 300) for i in range(4)]
LO, HI = 1.1, 2.5
assert all(r.min() > LO and r.max() < HI for r in ROWS)

ALT = ("Four rows of dots on a common horizontal axis from 1.1 to 2.5, with a dashed vertical line at e - 1. "
       "The top row, crude Monte Carlo, is spread over most of the axis. The rows for antithetic pairs, the control "
       "x and four strata are narrow clusters around the dashed line; the control row is the narrowest.")


@figure("c13-vred-opening", size=(FULL, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(LO, 2.95, 0.4, 4.6, xlabel=r"\text{estimate}", ylabel="", xticks=[1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4],
           yticks=(), origin=(LO, 0.4), over=0.05)
    c.segment((THETA, 0.4), (THETA, 4.6), color="muted", width=style.CTRL, dash="dashed")
    cols = ["series2", "series1", "series3", "series4"]
    for i, (name, _, _) in enumerate(METHODS):
        y = 4 - i
        c.scatter(np.c_[ROWS[i], y + JIT[i]], color=cols[i], r=0.9)
        c.text((2.56, y), name, pos="right", size="footnotesize")
    c.label((THETA, 4.6), r"e - 1", pos="above", size="footnotesize")
