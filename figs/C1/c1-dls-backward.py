"""C1, Chapter 7, fig:dls-backward. The backward error and the forward error of LU with partial pivoting against
the condition number.

For each kappa = 10^0, 10^1, ..., 10^13 the program builds 5 matrices A = Q1 diag(s) Q2^T of order 20 with random
orthogonal Q1, Q2 (numpy seed 11) and singular values s_i from 1 down to 1/kappa in geometric steps, so that
kappa_2(A) = kappa. It solves Ax = b for a random b with the Python copy of Factor and Solve. The backward error is
||b - A xh||_inf / (||A||_inf ||xh||_inf + ||b||_inf), with the residual from residual2. The reference solution is
xh after 8 steps of refinement with residual2. The program checks that every backward error is below 2u, and that
every forward error lies below 20 kappa u and, for kappa >= 10^4, above kappa u / 10^3."""

import math

import numpy as np

from _c1 import logaxes
from _dls import factor, residual2, solve
from mhb.figlib import WIDE, figure

U = 2.0 ** -53
N = 20
rng = np.random.default_rng(11)
PTS = []
for e in range(14):
    kappa = 10.0 ** e
    for _ in range(5):
        Q1, _r = np.linalg.qr(rng.standard_normal((N, N)))
        Q2, _r = np.linalg.qr(rng.standard_normal((N, N)))
        s = kappa ** (-np.arange(N) / (N - 1))
        A = (Q1 * s) @ Q2.T
        A = A.tolist()
        b = rng.standard_normal(N).tolist()
        f = factor(A)
        xh = solve(f, b)
        r = [residual2(A[i], xh, b[i]) for i in range(N)]
        normA = max(sum(abs(v) for v in row) for row in A)
        eta = max(map(abs, r)) / (normA * max(map(abs, xh)) + max(map(abs, b)))
        x = list(xh)
        for _ in range(8):
            d = solve(f, [residual2(A[i], x, b[i]) for i in range(N)])
            x = [xi + di for xi, di in zip(x, d)]
        fwd = max(abs(a - c) for a, c in zip(xh, x)) / max(map(abs, x))
        assert eta < 2 * U, (e, eta)
        assert fwd < 20 * kappa * U, (e, fwd)
        if e >= 4:
            assert fwd > kappa * U / 1e3, (e, fwd)
        PTS.append((e, eta, fwd))

ALT = ("A plot against the condition number kappa from 1 to 10^13, both axes on scales of powers of ten. The "
       "backward errors (black dots) lie in a flat band near 10^-17, below the unit roundoff. The forward errors "
       "(accent circles) rise from about 10^-16 to about 10^-4 with slope 1, except at kappa = 1 below the dashed "
       "line kappa u.")


def y(v):
    return max(math.log10(v), -19) if v > 0 else -19


@figure("c1-dls-backward", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def backward(c):
    logaxes(c, 0, 13.5, -19, -2, xlabel=r"\kappa", xticks=[0, 4, 8, 12], yticks=[-18, -14, -10, -6, -2],
            over=0.4)
    c.curve([(0, math.log10(U)), (13.5, math.log10(U) + 13.5)], color="ink", width=0.6, dash="dashed")
    c.label((11, math.log10(U) + 11), r"\kappa u", pos="above left", size="footnotesize", gap=3)
    for e, eta, fwd in PTS:
        c.point((e, y(eta)), r=1.1)
        c.point((e, y(fwd)), r=1.5, color="accent", hollow=True)
    c.label((12, -17.0), "backward error", pos="above", math=False, size="footnotesize", gap=6)
    c.label((1.5, -7), "forward error", pos="right", math=False, size="footnotesize", color="accent", gap=3)
