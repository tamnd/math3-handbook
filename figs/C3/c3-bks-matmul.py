"""C3, Chapter 2, fig:bks-matmul. The componentwise error of a matrix product in single precision.

For n = 8, 16, ..., 256 the program draws A and B with entries uniform on [-1, 1] (numpy, seed n) in single
precision and forms C = AB in single precision by the inner products of the classical algorithm, adding the
products of each entry from left to right, as fpa.MulClassical does. The reference product is formed in double,
whose own error is about 10^-9 times that of single precision. The program computes the largest and the mean of
|c_ij - c-hat_ij| / (|A||B|)_ij, checks that the largest stays below gamma_n with u = 2^-24, as
thm:bks-matmul says, and that the mean stays below sqrt(n) u."""

import math

import numpy as np

from _c3 import logaxes
from mhb.figlib import WIDE, figure

U = 2.0 ** -24
NS = [8, 16, 32, 64, 128, 256]
MAX, MEAN = [], []
for n in NS:
    rng = np.random.default_rng(n)
    A = rng.uniform(-1, 1, (n, n)).astype(np.float32)
    B = rng.uniform(-1, 1, (n, n)).astype(np.float32)
    C = np.zeros((n, n), dtype=np.float32)
    for k in range(n):
        C = C + np.outer(A[:, k], B[k, :]).astype(np.float32)
    exact = A.astype(np.float64) @ B.astype(np.float64)
    absab = np.abs(A.astype(np.float64)) @ np.abs(B.astype(np.float64))
    ratio = np.abs(C.astype(np.float64) - exact) / absab
    MAX.append(float(ratio.max()))
    MEAN.append(float(ratio.mean()))
for n, m, a in zip(NS, MAX, MEAN):
    assert m <= n * U / (1 - n * U), (n, m)
    assert a <= math.sqrt(n) * U, (n, a)

ALT = ("A plot on scales of powers of two and ten of the componentwise error of a matrix product in single precision "
       "divided by |A||B|, against n from 8 to 256. The dashed line gamma_n rises from 5 times 10^-7 to 1.5 times "
       "10^-5. The largest error over the entries (accent dots) stays between u and 4u, below the dashed line, and "
       "the mean error (grey circles) is about u/3 for every n.")


@figure("c3-bks-matmul", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def matmul(c):
    lx = [math.log2(n) for n in NS]
    logaxes(c, 2.7, 8.3, -9, -4, xlabel="n", ylabel="error", xticks=lx, yticks=[-9, -8, -7, -6, -5, -4],
            xticklabels=[str(n) for n in NS])
    c.curve([(x, math.log10(n * U / (1 - n * U))) for x, n in zip(lx, NS)], color="ink", width=0.6, dash="dashed")
    c.curve([(2.7, math.log10(U)), (8.3, math.log10(U))], color="muted", width=0.5, dash="dotted")
    for x, m, a in zip(lx, MAX, MEAN):
        c.point((x, math.log10(m)), r=1.8, color="accent")
        c.point((x, math.log10(a)), r=1.9, color="muted", hollow=True)
    c.label((7.6, math.log10(2 ** 7.6 * U)), r"\gamma_n", pos="above left", size="footnotesize", gap=4)
    c.label((2.75, math.log10(U)), "u", pos="above right", size="footnotesize", color="muted", gap=2)
    c.text((5.0, math.log10(MAX[2]) + 0.2), "largest", pos="above", size="footnotesize", color="accent", gap=3)
    c.text((5.0, math.log10(MEAN[2]) - 0.2), "mean", pos="below", size="footnotesize", color="muted", gap=3)
