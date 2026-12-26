"""P6, Chapter 5, fig:ssde-ou. The Ornstein-Uhlenbeck process with theta = sigma = 1 settles into N(0, 1/2).

The exact steps of OUExact in examples/P6/sde, X(t + h) = e^{-h} X(t) + ((1 - e^{-2h})/2)^{1/2} Z, with numpy's default
generator and the seed 56. (a) Ten paths from 2 on [0, 6] with 600 steps, the mean 2 e^{-t} and the mean plus and
minus two standard deviations ((1 - e^{-2t})/2)^{1/2}. (b) The histogram of X_6 over 20000 paths from 2, with 12
steps of length 0.5 each, and the density of N(0, 1/2). The program checks that the sample mean and variance of X_6
are within four standard errors of 2 e^{-6} and (1 - e^{-12})/2.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import curve, thin
from _itoi import bars

RNG = np.random.default_rng(56)
STEPS, TMAX = 600, 6.0
H = TMAX / STEPS
A, SD = math.exp(-H), math.sqrt(-math.expm1(-2 * H) / 2)
T = np.linspace(0, TMAX, STEPS + 1)
P = np.empty((10, STEPS + 1))
P[:, 0] = 2.0
Z = RNG.standard_normal((10, STEPS))
for k in range(STEPS):
    P[:, k + 1] = A * P[:, k] + SD * Z[:, k]

A2, SD2 = math.exp(-0.5), math.sqrt(-math.expm1(-1) / 2)
X6 = np.full(20000, 2.0)
for _ in range(12):
    X6 = A2 * X6 + SD2 * RNG.standard_normal(20000)
M, V = float(X6.mean()), float(X6.var(ddof=1))
VAR6 = -math.expm1(-12) / 2
assert abs(M - 2 * math.exp(-6)) < 4 * math.sqrt(VAR6 / 20000)
assert abs(V - VAR6) < 4 * VAR6 * math.sqrt(2 / 20000)

EDGES = np.arange(-2.5, 2.5001, 0.2)
COUNTS, _ = np.histogram(X6, bins=EDGES)
DENS = COUNTS / (20000 * 0.2)
assert int(COUNTS.sum()) > 19950 and 0.5 < DENS.max() < 0.62
assert -2.3 < P.min() and P.max() < 2.6


def sd(t):
    return math.sqrt(-math.expm1(-2 * t) / 2)


ALT = ("Two panels. The first one shows ten ragged paths that start together at 2 and fall toward 0 within about "
       "two time units, then wander around 0 between about -2 and 2. A smooth solid curve, the mean, falls from 2 to "
       "almost 0. Two dashed curves around it form a band: the upper one rises to about 2.4 and falls to about 1.4, "
       "and the lower one falls to about -1.4. The "
       "second one shows a bell shaped histogram centred at 0 whose tops follow a smooth normal density with the "
       "height about 0.56.")


COLORS = ("series1", "series2", "series3", "series4", "series5")


@figure("p6-ssde-ou", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def ou(a, b):
    a.axes(0, 6, -2.5, 2.6, xlabel="t", ylabel="", xticks=[2, 4, 6], yticks=[-2, -1, 0, 1, 2], over=0.15,
           origin=(0, -2.5), zero="")
    a.path([(0, 0), (6, 0)], color="muted", width=0.3)
    for i, p in enumerate(P):
        a.curve(thin(T, p, 200), color=COLORS[i % 5], width=0.35)
    a.curve(curve(lambda t: 2 * math.exp(-t), 0, 6), color="ink", width=1.1)
    a.path(curve(lambda t: 2 * math.exp(-t) + 2 * sd(t), 0, 6), color="ink", width=0.8, dash="dashed")
    a.path(curve(lambda t: 2 * math.exp(-t) - 2 * sd(t), 0, 6), color="ink", width=0.8, dash="dashed")
    b.axes(-2.5, 2.5, 0, 0.65, xlabel="x", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0.25, 0.5], over=0.15,
           origin=(-2.5, 0), zero="")
    bars(b, -2.5, 0.2, [round(float(d), 4) for d in DENS], "series1", 0.35)
    b.curve(curve(lambda x: math.exp(-x * x) / math.sqrt(math.pi), -2.5, 2.5), color="series2", width=0.9)
