"""A2, Chapter 14, fig:nla-rsvd-error. The error of the randomized range finder against the oversampling.

The matrix A is 200 by 150 with the singular values sigma_j = 0.85^(j-1) and random singular vectors. For the target
rank k = 10 and the oversampling p = 0, ..., 15 the program draws a Gaussian 150 by (k + p) matrix Omega, makes the
columns of A Omega (q = 0) or of A A^T A Omega (q = 1) orthonormal to get Q, and records |A - Q Q^T A|_2. It plots
the mean over 20 draws divided by sigma_{k+1}, on a log scale, with the least possible error sigma_{k+p+1} of any
k + p columns and the bound of Halko, Martinsson and Tropp for q = 0 (dashed, from p = 2). The program checks that
every mean lies between the least error and the bound, and that one power step lowers the error for every p.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

M, N, K = 200, 150, 10
PS = list(range(16))
RNG = np.random.default_rng(2011)
SIG = 0.85 ** np.arange(N)


def orth(m, r):
    q, _ = np.linalg.qr(RNG.standard_normal((m, r)))
    return q


A = (orth(M, N) * SIG) @ orth(N, N).T


def error(p, q):
    errs = []
    for _ in range(20):
        y = A @ RNG.standard_normal((N, K + p))
        for _ in range(q):
            y = A @ (A.T @ y)
        qq, _ = np.linalg.qr(y)
        errs.append(np.linalg.norm(A - qq @ (qq.T @ A), 2))
    return float(np.mean(errs)) / SIG[K]


def bound(p):
    tail = math.sqrt(float((SIG[K:] ** 2).sum())) / SIG[K]
    return 1 + math.sqrt(K / (p - 1)) + math.e * math.sqrt(K + p) / p * tail


E0 = [error(p, 0) for p in PS]
E1 = [error(p, 1) for p in PS]
BEST = [SIG[K + p] / SIG[K] for p in PS]
assert all(b * (1 - 1e-9) <= e for b, e in zip(BEST, E0, strict=True))
assert all(b * (1 - 1e-9) <= e for b, e in zip(BEST, E1, strict=True))
assert all(E0[p] <= bound(p) for p in PS if p >= 2)
assert all(e1 < e0 for e0, e1 in zip(E0, E1, strict=True))

ALT = ("A plot with the oversampling p from 0 to 15 across and the error divided by sigma_{k+1} up, on a log scale "
       "from 0.05 to 20. A dashed curve, the bound, falls from about 13 at p = 2 to about 3.6 at p = 15. Filled dots "
       "for no power step fall from about 2 to about 0.3, and hollow circles for one power step lie below them. A "
       "solid line at the bottom, the least possible error, falls from 1 to about 0.09.")

L = math.log10


@figure("a2-nla-rsvd-error", size=(FULL, 2.2), aspect="auto", alt=ALT)
def rsvd_error(c):
    c.axes(-0.5, 16, -1.35, 1.35, xlabel="p", ylabel="", xticks=[0, 5, 10, 15], yticks=[-1, 0, 1],
           yticklabels=["0.1", "1", "10"], origin=(-0.5, -1.35), zero="", grid=True, over=0.3)
    c.polyline([(p, L(bound(p))) for p in PS if p >= 2], color="muted", width=style.CONSTR, dash="dashed")
    c.polyline([(p, L(b)) for p, b in zip(PS, BEST, strict=True)], color="ink", width=style.CONSTR)
    for p in PS:
        c.point((p, L(E0[p])), color="accent", r=1.6)
        c.point((p, L(E1[p])), color="ink", hollow=True, r=1.5)
    c.text((9, L(bound(9))), "bound", pos="above right", size="footnotesize", color="muted")
    c.text((3, L(E0[3])), "$q = 0$", pos="above right", size="footnotesize", color="accent")
    c.text((7, L(E1[7])), "$q = 1$", pos="above right", size="footnotesize")
    c.text((12.5, L(BEST[12])), r"$\sigma_{k+p+1}$", pos="below", size="footnotesize")
