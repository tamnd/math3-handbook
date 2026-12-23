"""P8, Chapter 10, fig:chn-rates. The largest error over all Lipschitz functions for uniform samples.

For a sample of N uniform numbers the largest error over all 1-Lipschitz functions is the integral of |F_N(t) - t| over
[0, 1]. The program finds it exactly, for four samples with a fixed seed for each N. It checks the integral against a
sum over a fine grid, and that the mean over 4000 samples with N = 1000 is within 3 percent of 0.313/sqrt(N).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(12)
LIMIT = math.sqrt(math.pi / 32)
assert round(LIMIT, 3) == 0.313


def error(xs):
    """Integral of |F_N(t) - t| for each row of xs."""
    n = xs.shape[1]
    xs = np.sort(xs, axis=1)
    ends = np.concatenate([np.zeros((len(xs), 1)), xs, np.ones((len(xs), 1))], axis=1)
    level = np.arange(n + 1) / n
    left, right = ends[:, :-1] - level, ends[:, 1:] - level
    return ((right * np.abs(right) - left * np.abs(left)) / 2).sum(axis=1)


test = rng.random((1, 20))
fine = (np.arange(400_000) + 0.5) / 400_000
assert abs(float(np.abs(np.searchsorted(np.sort(test[0]), fine) / 20 - fine).mean()) - float(error(test)[0])) < 1e-5
assert abs(float(error(rng.random((4000, 1000))).mean()) * math.sqrt(1000) / LIMIT - 1) < 0.03

SIZES = [10, 30, 100, 300, 1000, 3000, 10_000, 30_000, 100_000]
DOTS = [(n, float(e)) for n in SIZES for e in error(rng.random((4, n)))]

ALT = ("Two parallel falling lines on logarithmic axes, a solid one and a dashed one a little above it. Four dots for "
       "each N scatter around the solid line, and some are above the dashed line.")


@figure("p8-chn-rates", size=(0.7 * FULL, 2.1), aspect="auto", alt=ALT)
def rates(a):
    lg = math.log10
    a.axes(0.8, 5.2, -3.3, -0.6, xlabel="N", ylabel="", xticks=[1, 3, 5], xticklabels=["10", "10^3", "10^5"],
           yticks=[-3, -2, -1], yticklabels=["0.001", "0.01", "0.1"], origin=(0.8, -3.3), over=0.12)
    a.segment((1, lg(LIMIT) - 0.5), (5, lg(LIMIT) - 2.5), color="ink", width=1.0)
    a.segment((1, lg(0.5) - 0.5), (5, lg(0.5) - 2.5), color="ink", width=0.8, dash="dashed")
    for n, e in DOTS:
        a.point((lg(n), lg(e)), color="accent", r=1.4)
    a.label((3, lg(0.5) - 1.5), "1/(2\\sqrt N)", pos="above right", size="footnotesize")
