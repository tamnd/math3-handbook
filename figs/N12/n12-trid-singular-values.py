"""N12, Chapter 11, fig:trid-singular-values. Singular values of the Volterra operator and of min(x, y) - xy.

The Volterra operator J f(x) = int_0^x f on L^2[0, 1] has s_k = 2/((2k - 1) pi), and the operator with the kernel
min(x, y) - xy has the eigenvalues 1/(k^2 pi^2). Both are discretized with N = 400 midpoints x_i = (i - 1/2)/N and
the weight h = 1/N: J by h times the lower triangular matrix with 1/2 on the diagonal, the kernel by h k(x_i, x_j).
On log-log axes the exact values are lines of slope -1 and -2, and the matrix values are dots for k <= 100. The
program checks the matrix values against the exact ones to 1 percent for k <= 20, and the two Hilbert-Schmidt norms
1/2 and 1/90 from the sums of squares.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 400
H = 1.0 / N
X = (np.arange(N) + 0.5) * H
JM = H * (np.tril(np.ones((N, N)), -1) + 0.5 * np.eye(N))
SJ = np.linalg.svd(JM, compute_uv=False)
KM = H * (np.minimum.outer(X, X) - np.outer(X, X))
SK = np.sort(np.abs(np.linalg.eigvalsh(KM)))[::-1]
KS = np.arange(1, 101)
EJ = 2 / ((2 * KS - 1) * math.pi)
EK = 1 / (KS ** 2 * math.pi ** 2)
assert np.allclose(SJ[:20], EJ[:20], rtol=1e-2, atol=0)
assert np.allclose(SK[:20], EK[:20], rtol=1e-2, atol=0)
assert math.isclose(float(np.sum(SJ ** 2)), 0.5, rel_tol=2e-3)
assert math.isclose(float(np.sum(SK ** 2)), 1 / 90, rel_tol=1e-3)

ALT = ("Two log-log panels of singular values against k from 1 to 100. Left: the Volterra operator, a curve "
       "from about 0.64 down to about 0.003 whose slope is soon close to -1, with dots on it. Right: the kernel "
       "min(x, y) - xy, a line of slope -2 from about 0.1 down to about 0.00001, with dots on it.")


@figure("n12-trid-singular-values", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def singular(a, b):
    lk = np.log10(KS)
    for p, ex, num, y0, yt in ((a, EJ, SJ, -3, [-3, -2, -1, 0]), (b, EK, SK, -6, [-6, -4, -2, 0])):
        p.axes(0, 2.05, y0, 0.2, xlabel="\\log_{10} k", ylabel="\\log_{10} s_k", xticks=[0, 1, 2], yticks=yt,
               origin=(0, y0), over=0.05)
        p.curve(list(zip(lk, np.log10(ex))), color="series2")
        for k in (1, 2, 3, 4, 5, 7, 10, 14, 20, 30, 45, 70, 100):
            p.point((math.log10(k), math.log10(num[k - 1])), color="series1", r=1.0)
    a.caption = r"$J$, slope $-1$"
    b.caption = r"$\min(x, y) - xy$, slope $-2$"
