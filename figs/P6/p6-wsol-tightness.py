"""P6, Chapter 6, fig:wsol-tightness. The law at time 1 of the scheme for three steps.

The equation dX = sigma(X) dB from 0 with sigma(x) = 1 + min(1, sqrt|x|), continuous and bounded and not Lipschitz
at 0, as in ex:wsol-scheme-law. The scheme of Euler and Maruyama with the steps 1/4, 1/16, 1/64 and 1/256, on 100000
paths each, in this order from SplitMix64 with the seed 62 (examples/P6/weaksolutions, TestSchemeLaw). The figure
shows the histograms of X_1 for h = 1/4 (dotted), 1/16 (dashed) and 1/256 (solid), with 48 bins on [-6, 6]. The
program checks E X_1^2 = 2.4601, 2.7935, 2.8772 and 2.8776 for the four steps.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _wsol import euler, normals, sqrt_sigma, steps

P = 100000
ENDS, start = {}, 0
for n in (4, 16, 64, 256):
    w = math.sqrt(1 / n) * normals(62, P * n, start).reshape(P, n)
    start += P * n
    ENDS[n] = euler(lambda x: 0 * x, sqrt_sigma, 0.0, 1 / n, w)[:, -1]
HIST = {n: np.histogram(ENDS[n], bins=48, range=(-6, 6), density=True) for n in (4, 16, 256)}

assert [round(float((ENDS[n] ** 2).mean()), 4) for n in (4, 16, 64, 256)] == [2.4601, 2.7935, 2.8772, 2.8776]
assert max(h.max() for h, _ in HIST.values()) < 0.45

ALT = ("Three histograms on the interval from -6 to 6, all symmetric about 0 with a peak at 0. The dotted one, for "
       "the coarsest step, is lower in the middle and has a peak of about 0.31. The dashed one has a peak of about "
       "0.35, and the solid one, for the finest step, a peak of about 0.42 with narrower shoulders.")


@figure("p6-wsol-tightness", size=(FULL, 2.2), aspect="auto", alt=ALT)
def tightness(c):
    c.axes(-6, 6, 0, 0.45, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.2, 0.4], over=0.3,
           origin=(-6, 0), zero="")
    for n, dash in ((4, "dotted"), (16, "dashed"), (256, "solid")):
        h, edges = HIST[n]
        c.curve(steps(edges, h), color="series1" if n == 256 else "series2", width=0.6, dash=dash)
