"""P7, Chapter 6, fig:dlth-correlation. The exact density of the correlation r of 20 normal pairs with the correlation 0.8, by
Hotelling's integral, and of Fisher's value z(r), with the normal densities of the delta method. The program checks that the
exact density has the integral 1, and compares each exact law with the normal law of the same mean and variance: the largest
distances of the distribution functions are 0.074 and 0.003, and z(r) has the mean 1.121 in place of 1.099.
"""

import math
from statistics import NormalDist

import numpy as np

from mhb.figlib import FULL, figure

N, RHO = 20, 0.8
W = np.linspace(0, 12, 6001)
SIMPSON = np.ones(6001)
SIMPSON[1:-1:2], SIMPSON[2:-1:2] = 4, 2
SIMPSON *= W[1] / 3


def exact(r):
    inner = float(np.sum(SIMPSON / (np.cosh(W) - RHO * r) ** (N - 1)))
    return (N - 2) / math.pi * (1 - RHO**2) ** ((N - 1) / 2) * (1 - r * r) ** ((N - 4) / 2) * inner


A = NormalDist(RHO, (1 - RHO**2) / math.sqrt(N))
B = NormalDist(math.atanh(RHO), 1 / math.sqrt(N - 3))
CELL = 0.002
MIDS = -1 + CELL * (np.arange(1000) + 0.5)
MASS = np.array([CELL * exact(m) for m in MIDS])
assert abs(MASS.sum() - 1) < 1e-4


def shape(change):
    """The mean of change(r), and its largest distance from the normal law with the same mean and variance."""
    v, total = change(MIDS), np.cumsum(MASS)
    mean = float(np.sum(MASS * v))
    law = NormalDist(mean, math.sqrt(float(np.sum(MASS * (v - mean) ** 2))))
    edges = change(MIDS[:-1] + CELL / 2)
    return mean, max(abs(float(t) - law.cdf(float(e))) for t, e in zip(total, edges, strict=False))


(MEAN_R, FAR_R), (MEAN_Z, FAR_Z) = shape(lambda r: r), shape(np.arctanh)
assert abs(FAR_R - 0.074) < 1e-3 and abs(FAR_Z - 0.003) < 1e-3 and abs(MEAN_Z - 1.121) < 1e-3 and abs(B.mean - 1.099) < 5e-4

RS = [0.3 + 0.005 * i for i in range(140)] + [0.9995]
ZS = [0.2 + 0.015 * i for i in range(121)]
ALT = ("(a) A solid density of r that leans to the right, with its top near 0.84 and a long tail to the left, and a dashed bell curve "
       "around 0.8 that also has mass above 1. (b) A solid density of z(r), nearly the same as the dashed bell curve around 1.1.")


@figure("p7-dlth-correlation", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def correlation(a, b):
    a.axes(0.3, 1.1, 0, 6, xlabel="r", ylabel="", xticks=[0.4, 0.6, 0.8, 1], yticks=[2, 4], over=0.04, zero="", origin=(0.3, 0))
    a.curve([(0.3 + 0.005 * i, A.pdf(0.3 + 0.005 * i)) for i in range(161)], color="ink", width=0.9, dash="dashed")
    a.curve([(r, exact(r)) for r in RS] + [(1, 0)])
    a.caption = "$r$"
    b.axes(0.2, 2, 0, 1.9, xlabel="z", ylabel="", xticks=[0.5, 1, 1.5], yticks=[1], over=0.08, zero="", origin=(0.2, 0))
    b.curve([(z, B.pdf(z)) for z in ZS], color="ink", width=0.9, dash="dashed")
    b.curve([(z, exact(math.tanh(z)) * (1 - math.tanh(z) ** 2)) for z in ZS])
    b.caption = "$z(r)$"
