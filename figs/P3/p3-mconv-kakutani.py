"""P3, Chapter 11, fig:mconv-kakutani. The log likelihood ratio of two Gaussian product laws under P.

Under P the X_k are independent standard normal, and log L_n = sum_{k <= n} (a_k X_k - a_k^2 / 2). numpy seed 9
draws twenty paths for n <= 200 with a_k = 1/k, and then twenty with a_k = 1/2. Panel (a) draws the first set,
panel (b) the second with the line -n/8. The program checks that the first set moves by less than 0.5 between
n = 100 and n = 200, and that the mean of the second set at n = 200 is within 8 of -25.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(9)
N = 200
K = np.arange(1, N + 1)


def paths(a):
    z = rng.standard_normal((20, N))
    return np.concatenate([np.zeros((20, 1)), np.cumsum(a * z - a * a / 2, axis=1)], axis=1)


SLOW = paths(1 / K)
FAST = paths(np.full(N, 0.5))
assert np.abs(SLOW[:, 200] - SLOW[:, 100]).max() < 0.5 and abs(FAST[:, -1].mean() + 25) < 8
SLO, SHI = np.floor(SLOW.min()) - 0.5, np.ceil(SLOW.max()) + 0.5
FLO = 10 * np.floor(FAST.min() / 10)

ALT = ("Two panels. (a) Twenty paths that move in the first few steps and then run flat, each at its own level. "
       "(b) Twenty paths that spread out around a straight line falling from 0 to -25.")

SER = ["series1", "series2", "series3", "series4", "series5"]
XT = dict(xticks=[0.5, 1, 1.5, 2], xticklabels=["50", "100", "150", "200"])


@figure("p3-mconv-kakutani", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def kakutani(a, b):
    a.axes(0, 2, float(SLO), float(SHI), xlabel="n", ylabel=r"\log L_n", over=0.1, origin=(0, float(SLO)),
           zero="", **XT)
    a.segment((0, 0), (2, 0), color="light", width=0.4)
    for i in range(20):
        a.curve([(n / 100, float(SLOW[i, n])) for n in range(N + 1)], color=SER[i % 5], width=0.5)
    a.caption = r"$a_k = 1/k$"
    b.axes(0, 2, float(FLO), 5, xlabel="n", ylabel="", over=0.1, origin=(0, float(FLO)), zero="", **XT)
    b.segment((0, 0), (2, 0), color="light", width=0.4)
    for i in range(20):
        b.curve([(n / 100, float(FAST[i, n])) for n in range(N + 1)], color=SER[i % 5], width=0.5)
    b.segment((0, 0), (2, -25), color="ink", width=1.0, dash="dashed")
    b.label((2.02, -25), r"-n/8", pos="right", size="footnotesize")
    b.caption = r"$a_k = \frac12$"
