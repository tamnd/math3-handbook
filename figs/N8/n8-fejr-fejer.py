"""N8, Chapter 2, fig:fejr-fejer. The Dirichlet kernel D_N and the Fejer kernel F_N for N = 5 and N = 10.

F_N(t) = sin^2((N + 1) t/2) / ((N + 1) sin^2(t/2)), with F_N(0) = N + 1, is the mean of D_0, ..., D_N. The program
checks this against the mean of the Dirichlet kernels, the peaks 2N + 1 and N + 1, that F_N >= 0 while D_N takes
negative values, the mean 1 of F_N, and that F_N <= 1/((N + 1) sin^2(1/2)) for 1 <= |t| <= pi.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def D(n, t):
    s = math.sin(t / 2)
    return 2 * n + 1 if abs(s) < 1e-12 else math.sin((n + 0.5) * t) / s


def F(n, t):
    s = math.sin(t / 2)
    return n + 1 if abs(s) < 1e-12 else math.sin((n + 1) * t / 2) ** 2 / ((n + 1) * s * s)


M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]
for n in (5, 10):
    assert D(n, 0) == 2 * n + 1 and F(n, 0) == n + 1
    for t in (0.2, 1.1, -2.5):
        assert abs(F(n, t) - sum(D(k, t) for k in range(n + 1)) / (n + 1)) < 1e-12
    assert min(F(n, t) for t in MID) >= 0 and min(D(n, t) for t in MID) < 0
    assert abs(sum(F(n, t) for t in MID) / M - 1) < 1e-9
    assert all(F(n, t) <= 1 / ((n + 1) * math.sin(0.5) ** 2) for t in MID if abs(t) >= 1)

ALT = ("Two panels, for N = 5 and N = 10. In each, the Dirichlet kernel, a thin curve with a peak 2N + 1 at 0 and "
       "side waves above and below the axis, and the Fejer kernel, a thick curve with a lower peak N + 1 and small "
       "side waves that stay above the axis.")


@figure("n8-fejr-fejer", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def fejer(left, right):
    for c, n in ((left, 5), (right, 10)):
        c.axes(-PI - 0.1, PI + 0.3, -4.5, 2 * n + 2.5, xlabel="t", ylabel="", xticks=[-PI, PI],
               xticklabels=[r"-\pi", r"\pi"], yticks=[n + 1, 2 * n + 1], over=0.6, zero="")
        c.function(lambda t: D(n, t), -PI, PI, n=900, color="series1", width=0.6)
        c.function(lambda t: F(n, t), -PI, PI, n=900, color="series2", width=1.2)
        c.label((0.25, 2 * n + 1), f"D_{{{n}}}", pos="right", size="scriptsize", color="series1", gap=3)
        x = 0.45 if n == 5 else 0.28
        c.label((x, F(n, x)), f"F_{{{n}}}", pos="right", size="scriptsize", color="series2", gap=3)
        c.caption = f"$N = {n}$"
