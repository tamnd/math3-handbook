"""C1, Chapter 7, fig:dls-refinement. Iterative refinement on the Hilbert matrix of order 8.

The matrix has the entries fl(1/(i + j + 1)) and kappa_2 about 1.5e10, and b is the vector of ones. The program
solves with the Python copy of Factor and Solve and runs 5 steps of refinement with the residual in working
precision and with residual2 (about twice the working precision), as the Go function Refine does. The reference
solution is the exact solution of the stored system, by elimination in fractions, rounded. The program checks that
the first error is between 1e-9 and 1e-7, that refinement in working precision stays above 1e-9, and that with
residual2 the error is below 2u after one step and 0 after two."""

import math
from fractions import Fraction

from _c1 import logaxes
from _dls import factor, residual, residual2, solve
from mhb.figlib import WIDE, figure

N = 8
H = [[1 / (i + j + 1) for j in range(N)] for i in range(N)]
B = [1.0] * N


def exact(A, b):
    n = len(A)
    a = [[Fraction(v) for v in A[i]] + [Fraction(b[i])] for i in range(n)]
    for k in range(n):
        for i in range(k + 1, n):
            l = a[i][k] / a[k][k]
            a[i] = [p - l * q for p, q in zip(a[i], a[k])]
    x = [Fraction(0)] * n
    for i in range(n - 1, -1, -1):
        x[i] = (a[i][n] - sum(a[i][j] * x[j] for j in range(i + 1, n))) / a[i][i]
    return [float(v) for v in x]


REF = exact(H, B)
F = factor(H)
X0 = solve(F, B)


def err(x):
    return max(abs(a - b) for a, b in zip(x, REF)) / max(map(abs, REF))


HIST = {}
for name, res in (("plain", residual), ("extra", residual2)):
    x, h = list(X0), [err(X0)]
    for _ in range(5):
        d = solve(F, [res(H[i], x, B[i]) for i in range(N)])
        x = [a + b for a, b in zip(x, d)]
        h.append(err(x))
    HIST[name] = h
U = 2.0 ** -53
assert 1e-9 < HIST["plain"][0] < 1e-7
assert min(HIST["plain"]) > 1e-9
assert HIST["extra"][1] < 2 * U and HIST["extra"][2] == 0

ALT = ("A plot of the relative error against the step of refinement, 0 to 5, on a scale of powers of ten. Both "
       "lines start near 10^-8. The black line, with the residual in working precision, stays between 10^-8 and "
       "10^-7. The accent line, with the residual in twice the precision, drops to about 10^-16 after one step and "
       "to exactly 0, drawn at the bottom, after two.")


def y(v):
    return max(math.log10(v), -17) if v > 0 else -17


@figure("c1-dls-refinement", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def refinement(c):
    logaxes(c, 0, 5, -17, -6, xlabel="k", xticks=list(range(6)), yticks=[-16, -12, -8], xlog=False,
            xticklabels=[str(k) for k in range(6)], over=0.2)
    for name, col in (("plain", "ink"), ("extra", "accent")):
        pts = [(k, y(v)) for k, v in enumerate(HIST[name])]
        c.polyline(pts, color=col, width=0.9)
        for p in pts:
            c.point(p, r=1.6, color=col, hollow=HIST[name][p[0]] == 0)
    c.label((3, y(HIST["plain"][3])), "working precision", pos="above", math=False, size="footnotesize", gap=4)
    c.label((3.5, -15), "twice the precision", pos="above", math=False, size="footnotesize", color="accent", gap=4)
