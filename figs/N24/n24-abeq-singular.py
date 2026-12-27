"""N24, Chapter 4, fig:abeq-singular. The singular values s_n of J^(1/2) and of J^1 for n = 1, ..., 32.

The matrix of J^b in the first 64 Legendre polynomials of (0, 1) is found with the rule of Gauss, as in the program
SingularValues of examples/N24/abel. J^b takes the polynomial of degree c to t^b c!/Gamma(c + 1 + b) times a Jacobi
polynomial. The program checks s_n(J^1) = 2/((2n - 1) pi) and the values of the text for J^(1/2).
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

M, N = 64, 32


def jacobi(m, a, b, x):
    v = [np.ones_like(x), (a + 1) + (a + b + 2) * (x - 1) / 2]
    for n in range(2, m):
        c = 2 * n + a + b
        v.append(((c - 1) * (c * (c - 2) * x + a * a - b * b) * v[-1] - 2 * (n + a - 1) * (n + b - 1) * c * v[-2])
                 / (2 * n * (n + a + b) * (c - 2)))
    return np.array(v)


def singular_values(b):
    x, w = np.polynomial.legendre.leggauss(2 * M + 4)
    v = (x + 1) / 2
    t = v * v
    left = jacobi(M, 0, 0, 2 * t - 1) * np.sqrt(2 * np.arange(M) + 1)[:, None]
    size = [math.exp(math.lgamma(c + 1) - math.lgamma(c + 1 + b)) * math.sqrt(2 * c + 1) for c in range(M)]
    right = jacobi(M, -b, b, 2 * t - 1) * np.array(size)[:, None]
    return np.linalg.svd((left * (w * v * t ** b)) @ right.T, compute_uv=False)[:N]


HALF, ONE = singular_values(0.5), singular_values(1 - 1e-12)
for _n in range(1, N + 1):
    assert abs(ONE[_n - 1] - 2 / ((2 * _n - 1) * math.pi)) < 1e-6
for _n, _s in ((1, 0.82696), (2, 0.45912), (3, 0.35726), (4, 0.30141), (8, 0.20599), (16, 0.14330), (32, 0.10052)):
    assert abs(HALF[_n - 1] - _s) < 6e-6

ALT = ("Two rows of dots that fall from left to right, with logarithmic scales on both axes. The upper row, for the "
       "order one half, falls from about 0.8 to 0.1. The lower one, for the order 1, falls from about 0.6 to 0.01. "
       "Each row comes close to a dashed straight line, and the lower line is twice as steep as the upper one.")


@figure("n24-abeq-singular", size=(FULL * 0.72, 2.6), aspect="auto", alt=ALT)
def singular(c):
    lg = math.log10
    ns, ss = [1, 2, 4, 8, 16, 32], [0.01, 0.1, 1]
    c.axes(0, lg(36), -2.15, 0.12, xlabel="n", ylabel="", xticks=[lg(n) for n in ns], xticklabels=[str(n) for n in ns],
           yticks=[lg(s) for s in ss], yticklabels=["0.01", "0.1", "1"], over=0.05, zero="", origin=(0, -2.15))
    for b, s, col, dash in ((0.5, HALF, "series1", "dashed"), (1.0, ONE, "series2", "dashed")):
        c.segment((0, -b * lg(math.pi)), (lg(34), -b * lg(34 * math.pi)), color=col, width=0.8, dash=dash)
        c.points([(lg(n + 1), lg(float(v))) for n, v in enumerate(s)], color=col, r=1.5)
    c.label((lg(9), lg(HALF[8])), r"s_n(J^{1/2})", pos="above right", size="scriptsize", color="series1", gap=5)
    c.label((lg(7), lg(ONE[6])), r"s_n(V)", pos="below left", size="scriptsize", color="series2", gap=5)
