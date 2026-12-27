"""P7, Chapter 8, fig:mnlb-bandwidths. Kernel estimates with the normal kernel and three bandwidths from one sample of 200 values
from the mixture of N(-1.5, 0.6^2) and N(1.5, 0.8^2) with equal weights. The program computes the three squared errors.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 200
RNG = np.random.default_rng(8)
FIRST = RNG.random(N) < 0.5
DATA = np.where(FIRST, RNG.normal(-1.5, 0.6, N), RNG.normal(1.5, 0.8, N))
XS = np.linspace(-4, 4.5, 214)


def normal(x, m, s):
    return np.exp(-(((x - m) / s) ** 2) / 2) / (s * math.sqrt(2 * math.pi))


TRUE = (normal(XS, -1.5, 0.6) + normal(XS, 1.5, 0.8)) / 2
BANDS = (0.08, 0.35, 1.2)
FITS = [normal(XS[:, None], DATA[None, :], h).mean(axis=1) for h in BANDS]
ERRORS = [float(((f - TRUE) ** 2).sum() * (XS[1] - XS[0])) for f in FITS]
assert ERRORS[1] < 0.4 * min(ERRORS[0], ERRORS[2])


def peaks(f):
    return sum(1 for i in range(1, len(f) - 1) if f[i - 1] < f[i] > f[i + 1])


assert peaks(FITS[0]) > 8 and peaks(FITS[1]) == 2 and peaks(FITS[2]) == 1
ALT = ("Three pictures with the same dashed curve, which has two peaks. (a) The solid curve has many narrow spikes around the "
       "dashed one. (b) The solid curve has two peaks and stays near the dashed one. (c) The solid curve is one low, wide hill "
       "that misses both peaks and the valley.")


@figure("p7-mnlb-bandwidths", size=(FULL, 1.7), panels=3, share=False, aspect="auto", alt=ALT)
def bandwidths(*panels):
    for c, f in zip(panels, FITS):
        c.axes(-4, 4.5, 0, 0.45, xlabel="x", ylabel="", xticks=[-2, 0, 2, 4], yticks=[0.2, 0.4], over=0.03, zero="", origin=(-4, 0))
        c.curve(list(zip(XS.tolist(), TRUE.tolist())), color="ink", width=0.9, dash="dashed")
        c.curve(list(zip(XS.tolist(), f.tolist())))
