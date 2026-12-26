"""P6, Chapter 4, fig:bdg-histogram. The law of the integral of sgn(B) against B at time 1.

The sample of ex:bdg-sgn-sample: 10000 paths on [0, 1] with 1000 steps each, from SplitMix64 with the seed 41, read in
the order of the function SgnSample of examples/P6/maxima. The histogram of the left sums Y_1, with bins of width 0.25
on [-4, 4], is scaled to area 1 and drawn with the standard normal density (dashed). The program checks the mean square
0.9995 and the fraction 0.8437 of values with Y_1 <= 1 of the test TestSgnSample.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _bdg import bars, curve, normals

PATHS, STEPS, CHUNK = 10000, 1000, 1000
VALUES = []
for c in range(PATHS // CHUNK):
    z = normals(41, CHUNK * STEPS, c * CHUNK * STEPS).reshape(CHUNK, STEPS) * math.sqrt(1 / STEPS)
    b = np.concatenate([np.zeros((CHUNK, 1)), np.cumsum(z, axis=1)], axis=1)
    VALUES.append((np.where(b[:, :-1] > 0, 1.0, -1.0) * z).sum(axis=1))
Y = np.concatenate(VALUES)
EDGES = np.linspace(-4, 4, 33)
COUNTS, _ = np.histogram(Y, bins=EDGES)
HEIGHTS = COUNTS / (PATHS * 0.25)

assert round(float((Y * Y).mean()), 4) == 0.9995 and round(float((Y <= 1).mean()), 4) == 0.8437
assert HEIGHTS.max() < 0.45 and np.abs(Y).max() < 6


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


ALT = ("A histogram of bars over the interval from -4 to 4, highest near 0 at about 0.4 and falling off "
       "symmetrically on both sides, with a dashed bell-shaped curve, the standard normal density, that follows the "
       "tops of the bars closely.")


@figure("p6-bdg-histogram", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def histogram(c):
    c.axes(-4, 4, 0, 0.45, xlabel="y", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.2, 0.4], over=0.2,
           origin=(-4, 0), zero="")
    bars(c, EDGES, HEIGHTS)
    c.path(curve(phi, -4, 4), color="ink", width=0.7, dash="dashed")
