"""P6, Chapter 7, fig:girs-strict. The strict local martingale N = 1/|B| of ex:girs-strict.

B is a Brownian motion in R^3 from (1, 0, 0), on [0, 4] with 4000 steps; the three coordinates of a step are three
consecutive normals of SplitMix64. (a) Ten paths of N (seed 747). (b) The mean 2 Phi(1/sqrt t) - 1 of N_t (solid),
the mean 1 of the stopped process N_{t ^ tau} (dashed), where tau is the first grid time with |B| <= 1/4, and the sample
means of N_{t ^ tau} at t = 1, 2, 3, 4 over 2000 paths (seed 742, dots). The program checks the mean 0.6827 at t = 1
and 0.3829 at t = 4 of the text, and that each sample mean is within three standard errors of 1.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _girs import Phi, normals, thin

T, STEPS = 4.0, 4000
H = math.sqrt(T / STEPS)
TIMES = np.linspace(0, T, STEPS + 1)
START = np.array([1.0, 0.0, 0.0])


def radii(seed, count, start=0):
    z = normals(seed, count * STEPS * 3, start).reshape(count, STEPS, 3) * H
    r = np.linalg.norm(np.cumsum(z, axis=1) + START, axis=2)
    return np.concatenate([np.ones((count, 1)), r], axis=1)


N = 1 / radii(747, 10)
MARKS = [1000, 2000, 3000, 4000]
SUMS, SQUARES = np.zeros(4), np.zeros(4)
for c in range(20):
    r = radii(742, 100, c * 100 * STEPS * 3)
    below = r <= 0.25
    first = np.where(below.any(axis=1), below.argmax(axis=1), STEPS + 1)
    for j, k in enumerate(MARKS):
        v = 1 / r[np.arange(100), np.minimum(first, k)]
        SUMS[j] += v.sum()
        SQUARES[j] += (v * v).sum()
SAMPLE = SUMS / 2000
SE = np.sqrt((SQUARES / 2000 - SAMPLE ** 2) / 2000)


def mean(t):
    return 1.0 if t == 0 else 2 * Phi(1 / math.sqrt(t)) - 1


assert abs(mean(1) - 0.6827) < 5e-5 and abs(mean(4) - 0.3829) < 5e-5
assert np.all(np.abs(SAMPLE - 1) < 3 * SE) and 6.2 < N.max() < 6.6

ALT = ("Two panels. The first one shows ten random paths that start at the height 1 on the time interval from 0 to 4. "
       "Most of them sink towards 0 and end between about 0.1 and 1, and a few show sharp narrow peaks, the highest at about "
       "6.4. The second one shows a solid curve that starts at 1, stays near it for a short time and falls to about "
       "0.38 at the time 4, a dashed horizontal line at the height 1, and four dots at the times 1, 2, 3 and 4 that lie "
       "close to the dashed line.")


@figure("p6-girs-strict", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def strict(a, b):
    a.axes(0, 4, 0, 6.8, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 4, 6], over=0.15)
    for row in N:
        a.path(thin(TIMES, row, 300), color="series1", width=0.45, opacity=0.8)
    b.axes(0, 4, 0, 1.2, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.38, 0.68, 1], over=0.15)
    b.path([(0, 1), (4, 1)], color="ink", width=0.6, dash="dashed")
    b.curve([(0.0, 1.0)] + [(k / 100, round(mean(k / 100), 5)) for k in range(1, 401)], color="series1", width=1.0)
    for k, m in zip(MARKS, SAMPLE):
        b.point((k / 1000, round(float(m), 4)), color="series2", r=1.6)
