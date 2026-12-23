"""P8, Chapter 2, fig:rvd-opening. The lengths of standard Gaussian vectors in dimension 2, 20 and 1000.

For each n the program draws 150 standard Gaussian vectors with a fixed seed. Panel (a) has one column of points for
each n with the lengths, and a short line at the mean sqrt(2) Gamma((n + 1)/2) / Gamma(n/2) of the law. Panel (b) has
the same lengths divided by sqrt(n). The program checks the three means of the caption and that every scaled length
for n = 1000 is between 0.9 and 1.1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DIMS = (2, 20, 1000)
SIZE = 150
rng = np.random.default_rng(4)
LEN = {n: np.linalg.norm(rng.standard_normal((SIZE, n)), axis=1) for n in DIMS}
JIT = rng.uniform(-0.28, 0.28, SIZE)


def mean(n):
    return math.sqrt(2) * math.exp(math.lgamma((n + 1) / 2) - math.lgamma(n / 2))


for n, m, tol in ((2, 1.25, 0.005), (20, 4.42, 0.005), (1000, 31.6, 0.05)):
    assert math.isclose(mean(n), m, abs_tol=tol)
assert max(LEN[n].max() / math.sqrt(n) for n in DIMS) < 2.5
assert np.all(np.abs(LEN[1000] / math.sqrt(1000) - 1) < 0.1)

ALT = ("Two panels with three columns of 150 points each, for the dimensions 2, 20 and 1000. (a) The lengths: the "
       "columns are near 1.25, 4.4 and 31.6, and each column is only a few units high. (b) The lengths divided by the "
       "root of n: the column for n = 2 goes from near 0 to 2.35, the one for 20 from 0.5 to 1.4, and the one for "
       "1000 is a short bar at 1.")


@figure("p8-rvd-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    names = ["2", "20", r"1{,}000"]
    a.axes(0.4, 3.6, 0, 37, xlabel="n", ylabel=r"\lvert g \rvert", xticks=[1, 2, 3], xticklabels=names,
           yticks=[10, 20, 30], origin=(0.4, 0), over=0.04)
    b.axes(0.4, 3.6, 0, 2.5, xlabel="n", ylabel=r"\lvert g \rvert / \sqrt{n}", xticks=[1, 2, 3], xticklabels=names,
           yticks=[1, 2], origin=(0.4, 0), over=0.04)
    for k, n in enumerate(DIMS, start=1):
        for j, r in zip(JIT, LEN[n]):
            a.point((k + j, r), color="accent", r=0.55)
            b.point((k + j, r / math.sqrt(n)), color="accent", r=0.55)
        a.segment((k - 0.38, mean(n)), (k + 0.38, mean(n)), color="ink", width=0.7)
        b.segment((k - 0.38, mean(n) / math.sqrt(n)), (k + 0.38, mean(n) / math.sqrt(n)), color="ink", width=0.7)
    a.caption = "the length"
    b.caption = r"the length divided by $\sqrt{n}$"
