"""P7, Chapter 1, fig:smod-basu. The sum and the share of the first value for 400 samples of size 2.

Panel (a) takes the exponential law with mean 1, where the share is independent of the sum. Panel (b) takes the uniform
law on (0, 1), where a sum s > 1 forces |share - 1/2| <= (2 - s) / (2 s). The program checks this bound on the sample, and
compares the spread of the share for small and for large sums.
"""

import numpy as np

from mhb.figlib import FULL, figure

RNG = np.random.default_rng(11)
E, U = RNG.exponential(1.0, (400, 2)), RNG.uniform(0, 1, (400, 2))


def pair(x):
    s = x.sum(axis=1)
    return s, x[:, 0] / s


SE, VE = pair(E)
SU, VU = pair(U)
big = SU > 1
assert np.all(np.abs(VU[big] - 0.5) <= (2 - SU[big]) / (2 * SU[big]) + 1e-12)
low, high = SE < np.median(SE), SE >= np.median(SE)
assert abs(VE[low].std() - VE[high].std()) < 0.04
assert VU[SU > 1.5].std() < 0.5 * VU[SU < 1].std()
XMAX = 6.0
SHOWN = SE < XMAX
assert SHOWN.sum() >= 385
S = np.linspace(1, 2, 60)

ALT = ("Two clouds of points with the sum on the horizontal axis and the share from 0 to 1 on the vertical axis. (a) At each "
       "sum the shares fill the whole height evenly. (b) For sums up to 1 the shares fill the height. For larger sums the cloud gets narrower, "
       "between two curves that meet at the sum 2 and the share one half.")


@figure("p7-smod-basu", size=(0.9 * FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def basu(a, b):
    a.axes(0, XMAX, 0, 1, xlabel="s", ylabel="", xticks=[2, 4, 6], yticks=[0.5, 1], yticklabels=["\\tfrac12", "1"],
           zero="", over=0.05)
    a.scatter(np.stack([SE[SHOWN], VE[SHOWN]], axis=1), color="accent", r=0.9)
    a.caption = "exponential law"
    b.axes(0, 2, 0, 1, xlabel="s", ylabel="", xticks=[1, 2], yticks=[0.5, 1], yticklabels=["\\tfrac12", "1"],
           zero="", over=0.05)
    b.scatter(np.stack([SU, VU], axis=1), color="accent", r=0.9)
    for sign in (1, -1):
        b.curve([(float(s), float(0.5 + sign * (2 - s) / (2 * s))) for s in S], color="ink", width=0.7)
    b.caption = "uniform law"
