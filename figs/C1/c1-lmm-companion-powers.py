"""C1, Chapter 11, fig:lmm-companion-powers. The norms max-row-sum ||A^n|| for n = 0, ..., 40 of the companion
matrix A of rho, with ones above the diagonal and the last row -alpha_0, ..., -alpha_{k-1}, for four methods:
Milne-Simpson (roots 1 and -1, bounded), BDF6 (bounded, with a large constant), rho = (zeta - 1)^2 (a double root,
linear growth) and the explicit order 3 method (root -5, growth 5^n). The program checks these four behaviours."""

import math

import numpy as np

from _c1 import logaxes
from _lmm import MILNE, UNSTABLE, bdf, method
from mhb.figlib import WIDE, figure

DOUBLE = method([1, -2, 1], [0, 0, 0])


def companion(m):
    a = [float(x) for x in m[0]]
    k = len(a) - 1
    A = np.zeros((k, k))
    A[:-1, 1:] = np.eye(k - 1)
    A[-1, :] = [-x for x in a[:-1]]
    return A


NS = list(range(41))
NORMS = {}
for name, m in (("Milne-Simpson", MILNE), ("BDF6", bdf(6)), ("double root", DOUBLE), ("order 3", UNSTABLE)):
    A = companion(m)
    NORMS[name] = [np.linalg.norm(np.linalg.matrix_power(A, n), np.inf) for n in NS]
assert max(NORMS["Milne-Simpson"]) == 1
assert max(NORMS["BDF6"]) < 100 and abs(NORMS["BDF6"][40] - NORMS["BDF6"][39]) < 0.1
assert all(abs(v - (2 * n + 1)) < 1e-9 for n, v in enumerate(NORMS["double root"]) if n >= 1)
assert abs(math.log(NORMS["order 3"][40] / NORMS["order 3"][39]) - math.log(5)) < 1e-6

ALT = ("A plot of the norm of A^n against n from 0 to 40, on a scale of powers of ten from 1 to 10^30. "
       "Milne-Simpson stays at 1. BDF6 rises within two steps to 17.4 and then stays between 14 and 17.4. The double root "
       "grows slowly, as 2n + 1, to 81. The order 3 method rises on a straight line of slope log 5 to about 10^28.")


@figure("c1-lmm-companion-powers", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 0, 40, 0, 30, xlabel="n", ylabel="\\lVert A^n \\rVert", xticks=[0, 10, 20, 30, 40], xlog=False,
            xticklabels=["0", "10", "20", "30", "40"], yticks=[0, 10, 20, 30], over=0.05)
    for i, (name, v) in enumerate(NORMS.items()):
        pts = [(n, math.log10(x)) for n, x in zip(NS, v)]
        col = f"series{i + 1}"
        c.polyline(pts, color=col, width=1.0)
        c.label((2, 27 - 3 * i), f"\\text{{{name}}}", pos="right", size="footnotesize", color=col, gap=0)
