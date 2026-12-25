"""C3, Chapter 12, fig:cgm-lsqr. A least squares problem min ||b - A x|| with A = U S V^T of size 100 by 50, where U
and V have orthonormal columns from the QR factorizations of matrices from the generator and S has the singular
values 10^(-3 j/49), j = 0, ..., 49, so kappa(A) = 1000; b is from the generator. The curves are ||x_k - x_LS||/||x_LS||
for CGLS, for LSQR, and for CG on the normal equations with A^T A formed. The program checks that the three agree within
6 percent up to step 60, that the error falls below 1e-6 at step 259 for LSQR, 300 for CGLS and 314 with A^T A
formed, and that at step 400 it is 8.6e-14, 2.7e-12 and 1.8e-11."""

import math

import numpy as np

from _arn import lcg, ylog_axes
from _cgm import cgls, lsqr
from mhb.figlib import WIDE, figure

MR, N, K = 100, 50, 400


def orth(m, n, seed):
    return np.linalg.qr(lcg(m * n, seed).reshape(m, n))[0]


U, V = orth(MR, N, 1), orth(N, N, 2)
S = 10.0 ** (-np.linspace(0, 3, N))
A = U @ np.diag(S) @ V.T
B = lcg(MR, 3)
XLS = V @ ((U.T @ B) / S)


def normal_cg(k):
    G, g = A.T @ A, A.T @ B
    x, r = np.zeros(N), g.copy()
    p, rr, xs = r.copy(), r @ r, []
    for _ in range(k):
        q = G @ p
        a = rr / (p @ q)
        x, r = x + a * p, r - a * q
        p, rr = r + (r @ r) / rr * p, r @ r
        xs.append(x.copy())
    return xs


def rel(xs):
    return [1.0] + [float(np.linalg.norm(x - XLS) / np.linalg.norm(XLS)) for x in xs]


RUNS = {"LSQR": rel(lsqr(A, B, K)), "CGLS": rel(cgls(A, B, K)), "normal": rel(normal_cg(K))}
assert all(abs(RUNS[n][k] / RUNS["LSQR"][k] - 1) < 0.06 for n in RUNS for k in range(61))
assert [next(k for k, v in enumerate(h) if v < 1e-6) for h in RUNS.values()] == [259, 300, 314]
assert [f"{h[K]:.1e}" for h in RUNS.values()] == ["8.6e-14", "2.7e-12", "1.8e-11"]

ALT = ("A plot on a log scale of the relative error of three methods for a least squares problem with kappa(A) = "
       "1000 against the step k from 0 to 400. The three curves fall together and slowly up to about step 170, far "
       "past the 50 steps of exact arithmetic. Then LSQR pulls ahead, reaching 10^{-6} at step 259 and about "
       "10^{-13} at the end; CGLS and CG with A^T A formed follow, ending near 10^{-12} and 10^{-11}.")


@figure("c3-cgm-lsqr", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def lsqr_fig(c):
    ylog_axes(c, 0, 402, -14, 0.3, "k", "", [0, 50, 100, 200, 300, 400], [-14, -12, -9, -6, -3, 0], over=0.3)
    style = {"LSQR": ("accent", "solid"), "CGLS": ("ink", "dashed"), "normal": ("muted", "solid")}
    for name, h in RUNS.items():
        col, dash = style[name]
        c.polyline([(k, math.log10(v)) for k, v in enumerate(h)], color=col, width=1.0, dash=dash)
    c.label((262, math.log10(RUNS["LSQR"][262])), "LSQR", pos="below left", size="footnotesize", color="accent",
            math=False)
    c.label((330, math.log10(RUNS["CGLS"][330])), "CGLS", pos="above right", size="footnotesize", math=False)
    c.label((200, math.log10(RUNS["normal"][200])), r"A^{\mathsf T} A \text{ formed}", pos="above right",
            size="footnotesize", color="muted")
