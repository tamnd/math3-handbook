"""P3, Chapter 4, fig:slaw-lil. The law of the iterated logarithm on ten paths of fair signs.

For the seeds 1 to 10 of numpy's default generator, 10^6 fair signs and the ratio S_n / sqrt(2 n log log n) on a
grid of 161 values of log10 n from 2 to 6. The lines +-1 are dashed. The program checks that every ratio is below
1.8 in size, and that at least one path comes above 0.7 in size after n = 10^3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 10 ** 6
GRID = np.array(sorted({int(round(10 ** (2 + e / 40))) for e in range(161)}))
SCALE = np.sqrt(2 * GRID * np.log(np.log(GRID)))
PATHS = []
for seed in range(1, 11):
    rng = np.random.default_rng(seed)
    s = np.cumsum(rng.integers(0, 2, N, dtype=np.int8) * 2 - 1, dtype=np.int64)
    PATHS.append(s[GRID - 1] / SCALE)
assert max(float(np.max(np.abs(p))) for p in PATHS) < 1.8
assert max(float(np.max(np.abs(p[GRID > 1000]))) for p in PATHS) > 0.7
LX = np.log10(GRID)

ALT = ("Ten curves against log10 n from 2 to 6, with dashed lines at minus 1 and 1. The curves stay inside the "
       "band most of the time, and several cross a dashed line for a while.")


@figure("p3-slaw-lil", size=(FULL, 2.2), aspect="auto", alt=ALT)
def lil(c):
    c.axes(2, 6.1, -1.8, 1.8, xlabel=r"\log_{10} n", ylabel="", xticks=[3, 4, 5, 6], yticks=[-1, 0, 1],
           origin=(2, -1.8), over=0.45)
    c.segment((2, 1), (6, 1), color="ink", width=0.6, dash="dashed")
    c.segment((2, -1), (6, -1), color="ink", width=0.6, dash="dashed")
    for i, p in enumerate(PATHS):
        c.curve([(float(x), float(y)) for x, y in zip(LX, p)], color="series1" if i % 2 == 0 else "series2",
                width=0.5)
