"""N12, Chapter 11, fig:trid-li-yau. The Berezin-Li-Yau inequality for the square and the disk.

(a) The square of side pi has the Dirichlet eigenvalues j^2 + k^2 with j, k >= 1 and area pi^2, so the bound of
Berezin, Li and Yau is (1/2) 4 pi^2 N^2 / (pi pi^2) = 2 N^2 / pi. (b) The unit disk has the eigenvalues j_{m,k}^2
(multiplicity 2 for m >= 1) and area pi, with the bound 2 N^2. The zeros of J_m are found as in
n12-trid-karamata.py. The program checks the strict inequality for N <= 200 and that the ratio of the sum to the
bound decreases from N = 50 to N = 200 towards 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NMAX = 200
SS = np.linspace(0, 2 * math.pi, 513)[:-1]


def bessel(m, x):
    x = np.atleast_1d(np.asarray(x, float))
    return np.mean(np.cos(m * SS[None, :] - x[:, None] * np.sin(SS)[None, :]), axis=1)


def zeros(m, xmax, h=0.05):
    xs = np.arange(max(m, 0.5), xmax, h)
    v = bessel(m, xs)
    i = np.nonzero(v[:-1] * v[1:] < 0)[0]
    a, b = xs[i], xs[i + 1]
    fa = bessel(m, a)
    for _ in range(50):
        c = (a + b) / 2
        fc = bessel(m, c)
        left = fa * fc <= 0
        b = np.where(left, c, b)
        a = np.where(left, a, c)
        fa = np.where(left, fa, fc)
    return (a + b) / 2


XMAX = 40.0
DISK = []
for m in range(0, int(XMAX) + 1):
    DISK += list(zeros(m, XMAX) ** 2) * (1 if m == 0 else 2)
DISK = np.sort(np.array(DISK))
assert DISK[NMAX] < 0.95 * XMAX ** 2
DISK = DISK[:NMAX]
SQ = np.sort(np.array([j * j + k * k for j in range(1, 40) for k in range(1, 40)], float))
assert SQ[NMAX] < 40 ** 2
SQ = SQ[:NMAX]

NS = np.arange(1, NMAX + 1)
SUM_SQ = np.cumsum(SQ)
SUM_DISK = np.cumsum(DISK)
BOUND_SQ = 2 * NS ** 2 / math.pi
BOUND_DISK = 2.0 * NS ** 2
assert np.all(SUM_SQ > BOUND_SQ) and np.all(SUM_DISK > BOUND_DISK)
for s, bd in ((SUM_SQ, BOUND_SQ), (SUM_DISK, BOUND_DISK)):
    r = s / bd
    assert r[199] < r[49] and 1 < r[199] < 1.3

ALT = ("Two panels, each with a solid increasing curve, the sum of the first N eigenvalues for N up to 200, and a "
       "dashed parabola below it, the lower bound. Left: the square of side pi, with the bound 2 N^2/pi. Right: the "
       "unit disk, with the bound 2 N^2. In both the two curves stay close, the solid one above.")


@figure("n12-trid-li-yau", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def li_yau(a, b):
    for ax, s, bd, ymax, ticks in ((a, SUM_SQ, BOUND_SQ, 32000, [10000, 20000, 30000]),
                                   (b, SUM_DISK, BOUND_DISK, 100000, [25000, 50000, 75000, 100000])):
        ax.axes(0, 210, 0, ymax * 1.05, xlabel="N", ylabel="", xticks=[50, 100, 150, 200], yticks=ticks, over=5)
        ax.curve([(float(n), float(v)) for n, v in zip(NS, s)], color="series1")
        ax.curve([(float(n), float(v)) for n, v in zip(NS, bd)], color="series2", dash="dashed", width=0.6)
    a.caption = r"the square of side $\pi$"
    b.caption = r"the unit disk"
