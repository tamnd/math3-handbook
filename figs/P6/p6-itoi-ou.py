"""P6, Chapter 2, fig:itoi-ou. Paths of the Ornstein-Uhlenbeck process from 1, with the mean and a band.

Five paths of X_t = e^{-t} + int_0^t e^{-(t-s)} dB_s on [0, 3], by the exact steps of OUPath in examples/P6/itointegral:
600 steps, X(t + h) = e^{-h} X(t) + sqrt((1 - e^{-2h})/2) Z, with numpy's default generator and the seed 22. The mean is
e^{-t} and the band is the mean plus and minus 2 ((1 - e^{-2t})/2)^{1/2}. The program checks 0.3679 and 0.4323 at t = 1.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itoi import thin

STEPS, TMAX = 600, 3.0
H = TMAX / STEPS
A, SD = math.exp(-H), math.sqrt(-math.expm1(-2 * H) / 2)
T = np.linspace(0, TMAX, STEPS + 1)
RNG = np.random.default_rng(22)
PATHS = []
for _ in range(5):
    x = [1.0]
    for z in RNG.standard_normal(STEPS).tolist():
        x.append(A * x[-1] + SD * z)
    PATHS.append(np.array(x))


def mean(t):
    return math.exp(-t)


def var(t):
    return -math.expm1(-2 * t) / 2


assert round(mean(1), 4) == 0.3679 and round(var(1), 4) == 0.4323
assert abs(A ** 200 - mean(1)) < 1e-12
assert abs(sum(A ** (2 * k) for k in range(200)) * SD ** 2 - var(1)) < 1e-12
assert all(-2.2 < p.min() and p.max() < 2.2 for p in PATHS)

GRID = np.linspace(0, TMAX, 121)
MEAN = [(round(float(t), 4), round(mean(t), 4)) for t in GRID]
UP = [(round(float(t), 4), round(mean(t) + 2 * math.sqrt(var(t)), 4)) for t in GRID]
DOWN = [(round(float(t), 4), round(mean(t) - 2 * math.sqrt(var(t)), 4)) for t in GRID]

ALT = ("Five ragged paths start together at the value 1 at time 0 and spread out. A smooth curve, the mean, falls from 1 "
       "toward 0. Two dashed curves start at 1 and open into a band: the upper one rises to about 1.7 and then falls "
       "slowly to about 1.5, and the lower one falls to about -1.4 by the time 3. The paths stay inside the band.")


@figure("p6-itoi-ou", size=(FULL, 2.2), aspect="auto", alt=ALT)
def ou(c):
    c.axes(0, 3, -2.2, 2.2, xlabel="t", ylabel="X_t", xticks=[1, 2, 3], yticks=[-2, -1, 0, 1, 2], over=0.1,
           origin=(0, -2.2), zero="")
    c.path([(0, 0), (3, 0)], color="muted", width=0.3)
    colors = ("series1", "series2", "series3", "series4", "series5")
    for p, color in zip(PATHS, colors):
        c.curve(thin(T, p, 300), color=color, width=0.45)
    c.curve(MEAN, color="ink", width=1.2)
    c.path(UP, color="ink", width=0.8, dash="dashed")
    c.path(DOWN, color="ink", width=0.8, dash="dashed")
