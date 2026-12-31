"""C23, Chapter 1, fig:popu-delay. Solutions of Hutchinson's equation N' = alpha N (1 - N(t - 1)) with K = 1 and
tau = 1, from the start N = 0.5 on [-1, 0], for alpha = r tau = 0.3, 1, 1.4 and 2.

The program integrates the equation as examples/C23/growth does: RK4 with the step 1/100 and cubic Hermite values
at the half steps. It checks the values N(10) of the text, and that each solution stays below the bound e^alpha.
"""

import math

from mhb.figlib import FULL, figure

M = 100


def solve(alpha, tmax):
    h, n = 1 / M, int(tmax * M)
    F = lambda x, xd: alpha * x * (1 - xd)
    x, d = [0.5] * (n + 1), [0.0] * (n + 1)
    at = lambda i: 0.5 if i < 0 else x[i]
    mid = lambda i: 0.5 if i < 0 else (x[i] + x[i + 1]) / 2 + h * (d[i] - d[i + 1]) / 8
    for i in range(n):
        j = i - M
        d[i] = F(x[i], at(j))
        xm = mid(j)
        k2 = F(x[i] + h / 2 * d[i], xm)
        k3 = F(x[i] + h / 2 * k2, xm)
        k4 = F(x[i] + h * k3, at(j + 1))
        x[i + 1] = x[i] + h / 6 * (d[i] + 2 * k2 + 2 * k3 + k4)
    return x


SOL = {a: solve(a, 30) for a in (0.3, 1, 1.4, 2)}
for a, v10 in ((0.3, 0.9851), (1, 0.9830), (1.4, 1.1898), (2, 2.8247)):
    assert abs(SOL[a][10 * M] - v10) < 5e-5, (a, SOL[a][10 * M])
assert all(max(s) < math.exp(a) for a, s in SOL.items())


def pts(a):
    return [(k / M, SOL[a][k]) for k in range(0, 30 * M + 1, 10)]


ALT = ("Two panels with time from 0 to 30 across and x up. Each curve starts at 0.5. On the left, the curve for "
       "alpha = 0.3 rises to 1 without crossing it, and the curve for alpha = 1 rises, passes 1 a little and "
       "settles at 1. On the right, the curve for alpha = 1.4 swings around 1 with slowly shrinking swings, and the "
       "curve for alpha = 2 swings between about 0.07 and 2.9 without settling.")


@figure("c23-popu-delay", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def delay(left, right):
    for c, pair in ((left, (0.3, 1)), (right, (1.4, 2))):
        top = 3.5 if c is right else 1.5
        c.axes(0, 32, 0, top, xlabel="t", ylabel="x", xticks=[10, 20, 30],
               yticks=[1, 2, 3] if c is right else [0.5, 1, 1.5], over=0.15)
        c.helper((0, 1), (30, 1))
        for a, col in zip(pair, ("series1", "series2")):
            c.curve(pts(a), color=col)
    left.label((6, SOL[0.3][6 * M]), "\\alpha = 0.3", pos="below right", size="footnotesize", color="series1")
    left.label((2.6, max(SOL[1][:5 * M])), "\\alpha = 1", pos="above", size="footnotesize", color="series2")
    right.label((6, 3.35), "\\alpha = 2", pos="right", size="footnotesize", color="series2")
    right.label((18, 3.35), "\\alpha = 1.4", pos="right", size="footnotesize", color="series1")
