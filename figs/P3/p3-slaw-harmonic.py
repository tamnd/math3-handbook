"""P3, Chapter 4, fig:slaw-harmonic. The law of the random harmonic series, as a histogram of 10^5 samples.

The samples are sum_{k<=1000} eps_k / k with fair signs from numpy's generator with the seed 12, in blocks of
5000 samples. The histogram has bins of width 0.1 on [-4, 4], scaled to a density, and the dashed curve is the
normal density with the variance pi^2/6 of the full series. The program checks that the density of the histogram
is between 0.22 and 0.29 near 0 and between 0.09 and 0.15 near 2, and that the normal density at 0 is above 0.3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

K, M, W = 1000, 10 ** 5, 0.1
rng = np.random.default_rng(12)
inv = 1.0 / np.arange(1, K + 1)
xs = np.concatenate([(rng.integers(0, 2, (5000, K), dtype=np.int8) * 2 - 1) @ inv for _ in range(M // 5000)])
edges = np.arange(-4, 4 + W / 2, W)
counts, _ = np.histogram(xs, bins=edges)
dens = counts / (M * W)
mid = len(dens) // 2
near0 = (dens[mid - 1] + dens[mid]) / 2
i2 = int(round((2 + 4) / W))
near2 = (dens[i2 - 1] + dens[i2]) / 2
VAR = math.pi ** 2 / 6
NORM0 = 1 / math.sqrt(2 * math.pi * VAR)
assert 0.22 < near0 < 0.29 and 0.09 < near2 < 0.15 and NORM0 > 0.3

ALT = ("A histogram over -4 to 4 that is flat at height about " + f"{near0:.2f}" + " between -1 and 1 and falls "
       "steeply after plus or minus 2, under a dashed bell curve that peaks at " + f"{NORM0:.2f}" + " at 0.")


@figure("p3-slaw-harmonic", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def harmonic(c):
    c.axes(-4, 4, 0, 0.36, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.1, 0.2, 0.3],
           origin=(-4, 0), over=0.02)
    pts = [(float(edges[0]), 0.0)]
    for i, h in enumerate(dens):
        pts += [(float(edges[i]), float(h)), (float(edges[i + 1]), float(h))]
    pts.append((float(edges[-1]), 0.0))
    c.region(pts, color="accent")
    c.path(pts, color="accent", width=0.6)
    c.function(lambda x: math.exp(-x * x / (2 * VAR)) * NORM0, -4, 4, color="ink", width=0.7, dash="dashed")
    c.label((2.4, 0.2), r"\text{normal}, \sigma^2 = \pi^2/6", pos="right", size="footnotesize")
