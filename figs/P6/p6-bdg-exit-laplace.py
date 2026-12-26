"""P6, Chapter 4, fig:bdg-exit-laplace. The Laplace transform of the exit time of (-1, 1).

The exact transform E exp(-lambda tau) = 1/cosh sqrt(2 lambda) for lambda in [0, 6] (solid), and sample means of
exp(-lambda tau) at lambda = 0.5, 1, ..., 6 over 4000 exit times (dots). The exit times come from paths with the step
h = 0.001 from numpy's default generator with the seed 63. As in the function ExitTime of examples/P6/maxima, a step from
x to y inside the interval counts as an exit with the probability exp(-2 (1 - x)(1 - y)/h) + exp(-2 (1 + x)(1 + y)/h)
that the path crossed 1 or -1 in between. The program checks that each dot is within three standard errors of the curve.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _bdg import curve

COUNT, H = 4000, 1e-3
RNG = np.random.default_rng(63)
X = np.zeros(COUNT)
TAU = np.zeros(COUNT)
ALIVE = np.ones(COUNT, dtype=bool)
STEP = 0
while ALIVE.any():
    STEP += 1
    idx = np.flatnonzero(ALIVE)
    x = X[idx]
    y = x + math.sqrt(H) * RNG.standard_normal(len(idx))
    p = np.exp(-2 * (1 - x) * (1 - y) / H) + np.exp(-2 * (1 + x) * (1 + y) / H)
    out = (np.abs(y) >= 1) | (RNG.uniform(size=len(idx)) < p)
    TAU[idx[out]] = STEP * H
    ALIVE[idx[out]] = False
    X[idx] = y


def exact(lam):
    return 1 / math.cosh(math.sqrt(2 * lam))


LAMS = [0.5 * k for k in range(1, 13)]
DOTS = [(lam, float(np.exp(-lam * TAU).mean()), float(np.exp(-lam * TAU).std() / math.sqrt(COUNT))) for lam in LAMS]

assert all(abs(m - exact(lam)) < 3 * se for lam, m, se in DOTS)
assert abs(TAU.mean() - 1) < 0.1

ALT = ("A plot against lambda from 0 to 6. A solid curve falls from 1 at lambda = 0, steeply at first and then "
       "slowly, to about 0.06 at lambda = 6. Dots at lambda = 0.5, 1, and so on up to 6 lie on the curve.")


@figure("p6-bdg-exit-laplace", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def exit_laplace(c):
    c.axes(0, 6, 0, 1.05, xlabel="\\lambda", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1], over=0.2)
    c.path(curve(exact, 0, 6), color="series1", width=0.8)
    c.scatter([(lam, m) for lam, m, _ in DOTS], color="ink", r=1.6)
