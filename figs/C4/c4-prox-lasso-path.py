"""C4, Chapter 10, fig:prox-lasso-path. The lasso path of a problem with 30 equations and 8 variables.

The problem is RandomLasso(30, 8, 4, 1, 3) of examples/C4/proximal: A has the entries Uniform()/sqrt(30) from the
seed 3, x° = (1, 0, -1, 0, 1, 0, -1, 0) and b = A x° + 0.01 e. Then lambda_max = ||A^T b||_inf = 0.3463747, attained at
the index 6 (counting from 0). The program solves the lasso for the 81 weights lambda = lambda_max 10^(-j/40),
j = 0, ..., 80, each by 3000 steps of FISTA with restart started from the solution for the previous weight
(alg:prox-lasso-path). It checks that x = 0 at lambda_max (prop:prox-lasso-zero) and the order in which the entries
leave zero as lambda falls: x_6 at j = 1, x_0 and x_2 at j = 2, x_4 at j = 9, x_1 at j = 58 and x_5 at j = 65, while
x_3 and x_7 stay zero. At lambda_max/100 the solution is at the distance 0.0533 from x° (TestLassoPath checks that it
is less than 0.1)."""

import numpy as np

from mhb.figlib import WIDE, figure

from _c4prox import fista, random_lasso, squared_norm

A, B, LMAX, XO = random_lasso(30, 8, 4, 1, 3)
L = squared_norm(A)
assert abs(LMAX - 0.3463747) < 1e-7 and int(np.argmax(np.abs(A.T @ B))) == 6
T = [10 ** (-j / 40) for j in range(81)]
PATH, x = [], np.zeros(8)
for t in T:
    x, _, _ = fista(A, B, t * LMAX, x, L, 3000, True)
    PATH.append(x.copy())
assert np.all(PATH[0] == 0)


def entry(i):
    """The first j with x_i nonzero at lambda_max 10^(-j/40)."""
    return next((j for j in range(81) if abs(PATH[j][i]) > 1e-9), None)


E = [entry(i) for i in range(8)]
assert E == [2, 58, 2, None, 9, 65, 1, None]
assert abs(np.linalg.norm(PATH[-1] - XO) - 0.0533) < 1e-4

ALT = ("A plot of the eight entries of the lasso solution against the weight lambda, which falls from lambda_max at "
       "the left to lambda_max/100 at the right on a logarithmic scale. At the left all eight entries are zero. The "
       "entry x_6 leaves zero first and falls toward -1, x_0 and x_2 follow at once toward 1 and -1, and x_4 leaves "
       "zero later and rises toward 1. The other four entries stay at zero until near the right end, where two of "
       "them move a little away from zero.")


@figure("c4-prox-lasso-path", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def path(c):
    c.view(-0.15, 2.35, -1.45, 1.3)
    c.axes(0, 2, -1.15, 1.15, xlabel=r"\lambda", ylabel="", origin=(0, -1.15), zero="", over=0.15,
           xticks=[0, 1, 2], xticklabels=[r"\lambda_{\max}", r"\lambda_{\max}/10", r"\lambda_{\max}/100"],
           yticks=[-1, 0, 1])
    c.segment((0, 0), (2, 0), color="muted", width=0.4, dash="dotted")
    us = [j / 40 for j in range(81)]
    for i in (1, 3, 5, 7):
        c.curve([(u, float(PATH[j][i])) for j, u in enumerate(us)], color="muted", width=0.6)
    for i, col in zip((0, 2, 4, 6), ("series1", "series2", "series3", "series4")):
        c.curve([(u, float(PATH[j][i])) for j, u in enumerate(us)], color=col, width=1.1)
    for i, col, j, pos in ((0, "series1", 20, "above left"), (4, "series3", 32, "below right"),
                           (2, "series2", 40, "below"), (6, "series4", 40, "above")):
        c.label((j / 40, float(PATH[j][i])), f"x_{i}", pos=pos, color=col, size="footnotesize")
