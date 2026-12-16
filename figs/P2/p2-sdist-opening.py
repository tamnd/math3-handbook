"""P2, Chapter 2, fig:sdist-opening (index.md). The mean and the variance of small samples.

The method: 1000 samples of size 5 from N(1, 1) and 1000 from the exponential law with the mean 1, with the seed 1
(the normal draws first, then a fresh generator with the same seed for the exponential draws). For each sample the
program plots (mean, S^2), with S^2 the sample variance with the divisor 4, and checks the correlations 0.00 and 0.70
of the caption.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, M = 5, 1000
NORM = np.random.default_rng(1).normal(1, 1, (M, N))
EXPO = np.random.default_rng(1).exponential(1, (M, N))


def pairs(x):
    return x.mean(1), x.var(1, ddof=1)


R_NORM = np.corrcoef(*pairs(NORM))[0, 1]
R_EXPO = np.corrcoef(*pairs(EXPO))[0, 1]
assert round(R_NORM, 2) == 0.00 and round(R_EXPO, 2) == 0.70
assert pairs(NORM)[1].max() < 5 and pairs(EXPO)[1].max() < 16 and pairs(NORM)[0].min() > -0.5

ALT = ("Two scatter plots of 1000 points each, the sample mean across and the sample variance up. Left, for normal "
       "samples: a cloud with no tilt, centred near mean 1 and variance 1. Right, for exponential samples: a cloud "
       "that fans out upward to the right, so samples with a large mean also have a large variance.")


@figure("p2-sdist-opening", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    m, s = pairs(NORM)
    a.axes(-0.5, 3, 0, 5, xlabel=r"\overline{X}", ylabel=r"S^2", xticks=[0, 1, 2, 3], yticks=[1, 2, 3, 4, 5],
           origin=(-0.5, 0), zero="")
    for x, y in zip(m, s):
        a.point((x, y), color="series1", r=0.5)
    a.caption = r"$\mathcal{N}(1, 1)$, $r = 0.00$"
    m, s = pairs(EXPO)
    b.axes(0, 3.5, 0, 16, xlabel=r"\overline{X}", ylabel=r"S^2", xticks=[1, 2, 3], yticks=[4, 8, 12, 16],
           origin=(0, 0), zero="")
    for x, y in zip(m, s):
        b.point((x, y), color="series2", r=0.5)
    b.caption = r"exponential, $r = 0.70$"
