"""C3, Chapter 2, fig:bks-strassen. The error of Strassen's method in single precision against its depth.

The program draws A and B of order n = 256 with entries uniform on [-1, 1] (numpy, seed 1) in single precision.
It forms AB in single precision by Strassen's method with l levels of recursion, l = 0, ..., 6, and blocks of
order n0 = n / 2^l multiplied by the classical algorithm, as fpa.MulStrassen does; the depth 0 is the classical
algorithm. Each sum of blocks is rounded to single precision. For each l it computes the error
||C - C-hat||_max / (u ||A||_max ||B||_max) with u = 2^-24 against the product in double, and the factor
(n/n0)^(log2 12) (n0^2 + 5 n0) - 5n of prop:bks-strassen. It checks that every error is below the factor, and
that the error at depth 6 is more than 4 times the error at depth 0."""

import math

import numpy as np

from _c3 import logaxes
from mhb.figlib import WIDE, figure

U = 2.0 ** -24
N = 256
F = np.float32


def classical(A, B):
    n = A.shape[0]
    C = np.zeros((n, n), dtype=F)
    for k in range(n):
        C = C + np.outer(A[:, k], B[k, :]).astype(F)
    return C


def strassen(A, B, levels):
    n = A.shape[0]
    if levels == 0 or n == 1:
        return classical(A, B)
    h = n // 2
    a11, a12, a21, a22 = A[:h, :h], A[:h, h:], A[h:, :h], A[h:, h:]
    b11, b12, b21, b22 = B[:h, :h], B[:h, h:], B[h:, :h], B[h:, h:]
    m1 = strassen(a11 + a22, b11 + b22, levels - 1)
    m2 = strassen(a21 + a22, b11, levels - 1)
    m3 = strassen(a11, b12 - b22, levels - 1)
    m4 = strassen(a22, b21 - b11, levels - 1)
    m5 = strassen(a11 + a12, b22, levels - 1)
    m6 = strassen(a21 - a11, b11 + b12, levels - 1)
    m7 = strassen(a12 - a22, b21 + b22, levels - 1)
    C = np.empty((n, n), dtype=F)
    C[:h, :h] = m1 + m4 - m5 + m7
    C[:h, h:] = m3 + m5
    C[h:, :h] = m2 + m4
    C[h:, h:] = m1 - m2 + m3 + m6
    return C


rng = np.random.default_rng(1)
A = rng.uniform(-1, 1, (N, N)).astype(F)
B = rng.uniform(-1, 1, (N, N)).astype(F)
EXACT = A.astype(np.float64) @ B.astype(np.float64)
SCALE = U * float(np.abs(A).max()) * float(np.abs(B).max())
LEVELS = list(range(7))
ERR, BOUND = [], []
for lv in LEVELS:
    C = strassen(A, B, lv)
    assert C.dtype == F
    ERR.append(float(np.abs(C.astype(np.float64) - EXACT).max()) / SCALE)
    n0 = N // 2 ** lv
    BOUND.append((N / n0) ** math.log2(12) * (n0 * n0 + 5 * n0) - 5 * N)
assert all(e < b for e, b in zip(ERR, BOUND)) and ERR[6] > 4 * ERR[0], (ERR, BOUND)

ALT = ("A plot of the error of Strassen's method on matrices of order 256 in single precision, divided by u times "
       "the largest entries of A and B, against the number of levels of recursion from 0 to 6, on a scale of powers "
       "of ten. The bound of the proposition (dashed) rises from about 6.6 times 10^4 to about 10^8. The observed "
       "errors (accent dots) rise from about 200 at depth 0 to about 4000 at depth 6, far below the bound.")


@figure("c3-bks-strassen", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def strassen_fig(c):
    logaxes(c, -0.3, 6.3, 2, 8.5, xlabel="levels", ylabel="error", xticks=LEVELS, yticks=[2, 4, 6, 8], xlog=False,
            xticklabels=[str(v) for v in LEVELS])
    c.curve([(lv, math.log10(b)) for lv, b in zip(LEVELS, BOUND)], color="ink", width=0.6, dash="dashed")
    c.curve([(lv, math.log10(e)) for lv, e in zip(LEVELS, ERR)], color="accent", width=0.6)
    for lv, e in zip(LEVELS, ERR):
        c.point((lv, math.log10(e)), r=1.8, color="accent")
    c.text((3.0, math.log10(BOUND[3])), "bound", pos="above left", size="footnotesize", gap=4)
    c.text((3.0, math.log10(ERR[3])), "observed", pos="below right", size="footnotesize", color="accent", gap=4)
