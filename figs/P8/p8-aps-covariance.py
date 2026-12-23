"""P8, Chapter 11, fig:aps-covariance. The error of the estimated covariance matrix of a standard Gaussian vector.

For n = 10, 40, 160 and N = 10, 20, 40, ..., 10240 the program computes the mean of the norm of S_N - I over 10 samples
with a fixed seed. It draws these means and the lines 2 sqrt(n/N) + n/N on two logarithmic scales. It checks that each
mean is between 0.65 and 1 times the value of the line.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(11)
DOTS, RATIOS = [], []


def line(n, size):
    return 2 * math.sqrt(n / size) + n / size


for n in (10, 40, 160):
    for k in range(11):
        size = 10 * 2**k
        errors = []
        for _ in range(10):
            x = rng.standard_normal((size, n))
            w = np.linalg.eigvalsh(x.T @ x / size)
            errors.append(max(w[-1] - 1, 1 - w[0]))
        mean = float(np.mean(errors))
        DOTS.append((math.log10(size), math.log10(mean)))
        RATIOS.append(mean / line(n, size))
print("ratios", min(RATIOS), max(RATIOS))
assert 0.65 < min(RATIOS) and max(RATIOS) < 1

ALT = ("Three falling lines, one for each dimension, with dots on them or slightly below them. The line for n = 160 is the highest "
       "one and the line for n = 10 the lowest one. For large N the lines are nearly straight and parallel.")


@figure("p8-aps-covariance", size=(0.75 * FULL, 2.1), aspect="auto", alt=ALT)
def covariance(c):
    c.axes(1, 4.15, -1.4, 1.5, xlabel="N", ylabel=r"\lVert \Sigma_N - I \rVert", xticks=[1, 2, 3, 4],
           xticklabels=["10", "10^2", "10^3", "10^4"], yticks=[-1, 0, 1], yticklabels=["0.1", "1", "10"],
           origin=(1, -1.4), over=0.05, zero="")
    for n in (10, 40, 160):
        c.curve([(float(t), math.log10(line(n, 10**t))) for t in np.linspace(1, 4.1, 63)], color="accent", width=1.0)
    for p in DOTS:
        c.point(p, color="ink", r=1.5)
