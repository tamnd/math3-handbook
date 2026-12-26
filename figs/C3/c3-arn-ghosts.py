"""C3, Chapter 10, fig:arn-ghosts. The Ritz values above 60 of plain Lanczos in floating point for k = 1, ..., 80
on the diagonal matrix of Strakos with n = 30, lambda_i = 0.1 + (i - 1)/29 (100 - 0.1) 0.9^(30 - i), from the vector
of ones. Its four largest eigenvalues are 65.39, 75.44, 86.91 and 100.

In exact arithmetic Lanczos stops at k = 30 with the 30 eigenvalues. In floating point the program finds two Ritz
values within 1e-8 of 100 at k = 30, three at k = 50, four at k = 60 and five at k = 80: copies of an eigenvalue
that has already converged. At k = 80 the four largest eigenvalues have 4, 4, 5 and 5 copies, written at the right.

The copies are an effect of rounding, so a dot product of BLAS, which rounds in another order on another machine,
changes their number. Here each operation has one result on every machine: single products, sums and quotients, the
powers of 0.9 rounded once from an exact fraction, and dot products as the rounded sum math.fsum of the products."""

import math
from fractions import Fraction

import numpy as np

from _arn import ritz
from mhb.figlib import WIDE, figure

N, KMAX = 30, 80
LAM = [0.1 + i / (N - 1) * (100 - 0.1) * float(Fraction(0.9) ** (N - 1 - i)) for i in range(N)]
assert [round(x, 2) for x in LAM[-4:]] == [65.39, 75.44, 86.91, 100.0]


def dot(a, b):
    return math.fsum(x * y for x, y in zip(a, b))


def lanczos(d, k):
    """k steps of plain Lanczos for the diagonal matrix d from the vector of ones."""
    v, old, alpha, beta = [1 / math.sqrt(len(d))] * len(d), [0.0] * len(d), [], [0.0]
    for _ in range(k):
        w = [x * y - beta[-1] * z for x, y, z in zip(d, v, old)]
        alpha.append(dot(v, w))
        w = [x - alpha[-1] * y for x, y in zip(w, v)]
        beta.append(math.sqrt(dot(w, w)))
        old, v = v, [x / beta[-1] for x in w]
    return np.array(alpha), np.array(beta[1:])


ALPHA, BETA = lanczos(LAM, KMAX)
RITZ = {k: ritz(ALPHA, BETA, k) for k in range(1, KMAX + 1)}
COPIES = {k: int(np.sum(np.abs(RITZ[k] - 100) < 1e-8)) for k in (30, 50, 60, 80)}
assert COPIES == {30: 2, 50: 3, 60: 4, 80: 5}, COPIES
AT80 = [int(np.sum(np.abs(RITZ[KMAX] - lam) < 1e-8)) for lam in LAM[-4:]]
assert AT80 == [4, 4, 5, 5]

ALT = ("Ritz values above 60 as dots against k from 1 to 80, with the eigenvalues 65.39, 75.44, 86.91 and 100 as "
       "light horizontal lines. The top dot reaches 100 by about step 8. Later more dots climb up to 100 one after "
       "another and stay there, and the same happens at 86.91 and 75.44, so that for large k several dots sit on "
       "each line.")


@figure("c3-arn-ghosts", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def ghosts(c):
    c.axes(0, 81, 60, 102, xlabel="k", ylabel=r"\theta", xticks=[1, 20, 30, 40, 60, 80],
           yticks=[65.39, 75.44, 86.91, 100], yticklabels=["65.39", "75.44", "86.91", "100"], origin=(0, 60),
           zero="", grid=False, over=0.6)
    for lam in LAM[-4:]:
        c.segment((0, lam), (81, lam), color="light", width=0.5)
    c.segment((30, 60), (30, 102), color="muted", width=0.4, dash="dashed")
    for k, th in RITZ.items():
        for t in th:
            if t >= 60:
                c.point((k, t), r=0.9, color="accent")
    for lam, cnt in zip(LAM[-4:], AT80):
        c.label((81, lam), rf"\times {cnt}", pos="right", size="footnotesize", gap=4)
    c.label((30, 62.5), "k = n", pos="right", size="footnotesize", color="muted", gap=3)
