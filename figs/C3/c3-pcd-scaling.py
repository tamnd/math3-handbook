"""C3, Chapter 13, fig:pcd-scaling. The condition number of S T S for T = tridiag(-1, 2.5, -1) of order 50 and
S = diag(10^(s i/49)), i = 0, ..., 49, against s, before and after the Jacobi scaling D^-1/2 (S T S) D^-1/2. The
program checks the values 8.92, 457.0, 3.42e4, 2.81e6 and 2.42e8 for s = 0, ..., 4, that the scaled matrix always has
kappa = 8.9247, and the 2 by 2 example [[100, 1], [1, 1]] with kappa 101.03 and 1.2222 after scaling."""

import math

import numpy as np

from _spm import pow10
from mhb.figlib import WIDE, figure

N = 50
T = 2.5 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)


def scaled(B):
    d = np.sqrt(np.diag(B))
    return B / np.outer(d, d)


SS = (0, 1, 2, 3, 4)
RAW, JAC = [], []
for s in SS:
    S = np.diag(10 ** (s * np.arange(N) / (N - 1)))
    RAW.append(np.linalg.cond(S @ T @ S))
    JAC.append(np.linalg.cond(scaled(S @ T @ S)))
assert [float(f"{v:.3g}") for v in RAW] == [8.92, 457.0, 3.42e4, 2.81e6, 2.42e8]
assert all(round(v, 4) == 8.9247 for v in JAC)
B2 = np.array([[100.0, 1.0], [1.0, 1.0]])
assert [round(np.linalg.cond(B2), 2), round(np.linalg.cond(scaled(B2)), 4)] == [101.03, 1.2222]

ALT = ("A plot on a log scale of the condition number against the grading s from 0 to 4. Without scaling it rises "
       "from 8.9 to 2.4 times 10^8. After the Jacobi scaling it stays at 8.92 for every s.")


@figure("c3-pcd-scaling", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def scaling(c):
    c.axes(0, 4.3, 0, 9, xlabel="s", ylabel=r"\kappa", xticks=[0, 1, 2, 3, 4], yticks=[0, 2, 4, 6, 8],
           yticklabels=[pow10(k) for k in (0, 2, 4, 6, 8)], zero="", grid=True, over=0.25)
    raw = [(s, math.log10(v)) for s, v in zip(SS, RAW)]
    jac = [(s, math.log10(v)) for s, v in zip(SS, JAC)]
    c.polyline(raw, color="ink", width=1.0)
    c.polyline(jac, color="accent", width=1.0)
    for p, q in zip(raw, jac):
        c.point(p, color="ink", r=1.4)
        c.point(q, color="accent", r=1.4)
    c.label(raw[3], r"S T S", pos="above left", size="footnotesize")
    c.label(jac[3], r"D^{-1/2} S T S D^{-1/2}", pos="above", size="footnotesize", color="accent")
