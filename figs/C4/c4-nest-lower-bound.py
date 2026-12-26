"""C4, Chapter 7, fig:nest-lower-bound. The iterates on the worst function fill one coordinate per step.

The worst function of Section 7.2 with n = 20 and L = 1 is f(x) = (1/4)((1/2) x^T A x - x_1), with A the tridiagonal
matrix with 2 on the diagonal and -1 beside it. Its minimizer is x*_i = 1 - i/21. The program runs Nesterov's
method of Section 7.3 from x_0 = 0 and plots the entries x_k(i) against i for k = 2, 5 and 10, with x*. The entries
past coordinate k are exactly zero (prop:nest-krylov-zeros), so x_k cannot be close to x*, whose entries fall
linearly from 20/21 to 1/21. The program checks the minimizer, the zeros, the entries x_2 = (0.375, 0.0625, 0, ...),
x_5(1) = 0.615 and x_10(1) = 0.780, and the gaps f(x_k) - f* = 0.0556, 0.0304 and 0.0154, each above the lower bound
f*_k - f*_n of the proof of thm:nest-lower-convex."""

import math

from mhb.figlib import WIDE, figure

N, L = 20, 1.0


def grad(x):
    g = []
    for i in range(N):
        left = x[i - 1] if i > 0 else 0.0
        right = x[i + 1] if i + 1 < N else 0.0
        g.append(L / 4 * (2 * x[i] - left - right) - (L / 4 if i == 0 else 0.0))
    return g


def f(x):
    s = x[0] ** 2 + x[-1] ** 2 + sum((x[i] - x[i + 1]) ** 2 for i in range(N - 1))
    return L / 4 * (s / 2 - x[0])


XS = [1 - (i + 1) / (N + 1) for i in range(N)]
FS = L / 8 * (1 / (N + 1) - 1)
assert max(abs(g) for g in grad(XS)) < 1e-15 and abs(f(XS) - FS) < 1e-15


def nesterov(k):
    x = [0.0] * N
    y = x[:]
    t = 1.0
    for _ in range(k):
        g = grad(y)
        xn = [y[i] - g[i] / L for i in range(N)]
        tn = (1 + math.sqrt(1 + 4 * t * t)) / 2
        y = [xn[i] + (t - 1) / tn * (xn[i] - x[i]) for i in range(N)]
        x, t = xn, tn
    return x


KS = (2, 5, 10)
RUNS = {k: nesterov(k) for k in KS}
for k, x in RUNS.items():
    assert all(v == 0 for v in x[k:]) and x[k - 1] > 0
    fk = L / 8 * (1 / (k + 1) - 1)
    assert f(x) >= fk - 1e-15
assert [round(v, 4) for v in RUNS[2][:3]] == [0.375, 0.0625, 0.0]
assert round(RUNS[5][0], 3) == 0.615 and round(RUNS[10][0], 3) == 0.780
assert [round(f(RUNS[k]) - FS, 4) for k in KS] == [0.0556, 0.0304, 0.0154]

ALT = ("A plot of the entries of a vector against the index i from 1 to 20, with values from 0 to 1. The minimizer "
       "x* is a straight line of dots falling from 20/21 at i = 1 to 1/21 at i = 20. Three broken lines show x_2, "
       "x_5 and x_10. Each starts lower than x* at i = 1, falls to zero by i = 3, 6 and 11 in turn, and stays at "
       "zero after that, far below x*.")


@figure("c4-nest-lower-bound", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def lower_bound(c):
    c.view(-1.5, 23.5, -0.2, 1.15)
    c.axes(0, 21.2, 0, 1.0, xlabel="i", ylabel="", xticks=[1, 5, 10, 15, 20], yticks=[0, 0.5, 1],
           yticklabels=["", "0.5", "1"], over=1.0)
    c.polyline([(i + 1, v) for i, v in enumerate(XS)], color="ink", width=0.6, dash="dotted")
    for i, v in enumerate(XS):
        c.point((i + 1, v), color="ink", r=1.3)
    for j, k in enumerate(KS):
        c.polyline([(i + 1, v) for i, v in enumerate(RUNS[k])], color=f"series{j + 1}", width=1.0,
                   dash=("solid", "dashed", "solid")[j])
    c.label((6, XS[5]), "x^*", pos="above right", size="footnotesize")
    c.label((2, RUNS[2][1]), "x_2", pos="above right", color="series1", size="footnotesize")
    c.label((4, RUNS[5][3]), "x_5", pos="above right", color="series2", size="footnotesize")
    c.label((8, RUNS[10][7]), "x_{10}", pos="above right", color="series3", size="footnotesize")
