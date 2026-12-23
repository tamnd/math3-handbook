"""N12, Chapter 11, fig:trid-polya. Polya's bound for the unit disk.

The Dirichlet eigenvalues lambda_k of the unit disk, computed from the zeros of J_m as in n12-trid-karamata.py, for
k <= 200. (a) lambda_k with Polya's bound 4k = 4 pi k/|U| and the bound 2k that follows from the inequality of
Berezin, Li and Yau. (b) The ratio lambda_k/(4k). The program checks that the ratio stays above 1, the value lambda_1/4
at k = 1, the maximum at k = 2, and that the ratio at k = 200 is within 0.15 of 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

KMAX = 200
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
EIG = []
for m in range(0, int(XMAX) + 1):
    EIG += list(zeros(m, XMAX) ** 2) * (1 if m == 0 else 2)
EIG = np.sort(np.array(EIG))
assert EIG[KMAX] < 0.95 * XMAX ** 2
EIG = EIG[:KMAX]
KS = np.arange(1, KMAX + 1)
RATIO = EIG / (4 * KS)
assert np.all(RATIO > 1)
assert RATIO.argmax() == 1 and math.isclose(RATIO[0], 2.404825557695773 ** 2 / 4, rel_tol=1e-10)
assert abs(RATIO[-1] - 1) < 0.15
assert np.all(EIG > 2 * KS)

ALT = ("Two panels. Left: dots for the eigenvalues lambda_k of the unit disk for k up to 200, rising to about 900, "
       "just above the solid line 4k and well above the dashed line 2k. Right: the ratio lambda_k/(4k), which "
       "jumps between 1.4 and 1.85 for small k and then decreases slowly towards 1, always staying above 1.")


@figure("n12-trid-polya", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def polya(a, b):
    a.axes(0, 210, 0, 1000, xlabel="k", ylabel="", xticks=[50, 100, 150, 200], yticks=[250, 500, 750, 1000],
           over=5)
    a.points([(float(k), float(v)) for k, v in zip(KS, EIG)], color="series1", r=0.6)
    a.function(lambda k: 4 * k, 0, 200, color="series2", width=0.6)
    a.function(lambda k: 2 * k, 0, 200, color="series3", dash="dashed", width=0.6)
    b.axes(0, 210, 0.9, 1.9, xlabel="k", ylabel="", xticks=[50, 100, 150, 200], yticks=[1, 1.25, 1.5, 1.75],
           origin=(0, 0.9), over=0.05)
    b.segment((0, 1), (200, 1), color="muted", dash="dotted", width=0.5)
    b.points([(float(k), float(r)) for k, r in zip(KS, RATIO)], color="series1", r=0.6)
    a.caption = r"$\lambda_k$ with $4k$ and $2k$"
    b.caption = r"$\lambda_k / (4k)$"
