"""N7, Chapter 5, fig:omap-kernels. The Dirichlet kernel D_8 and the Fejer kernel K_8 on [-pi, pi].

D_n(t) = 1 + 2 (cos t + ... + cos nt) takes negative values, and the mean of |D_n| over [-pi, pi] is the Lebesgue
constant L_n, which grows like (4/pi^2) log n. K_n = (D_0 + ... + D_n)/(n + 1) = sin^2((n+1)t/2) / ((n+1) sin^2(t/2))
is positive with mean 1, so the Fejer means have norm 1. The program checks the closed form of K_n, its sign and
mean, and that the mean of |D_8| is larger than 1.
"""

import math

from mhb.figlib import FULL, figure

N = 8


def dirichlet(n, t):
    return 1 + 2 * sum(math.cos(k * t) for k in range(1, n + 1))


def fejer(n, t):
    s = math.sin(t / 2)
    if abs(s) < 1e-12:
        return n + 1.0
    return math.sin((n + 1) * t / 2) ** 2 / ((n + 1) * s * s)


M = 20000
GRID = [-math.pi + 2 * math.pi * (i + 0.5) / M for i in range(M)]
for t in GRID[::97]:
    avg = sum(dirichlet(k, t) for k in range(N + 1)) / (N + 1)
    assert abs(avg - fejer(N, t)) < 1e-9
assert min(fejer(N, t) for t in GRID) >= 0
assert abs(sum(fejer(N, t) for t in GRID) / M - 1) < 1e-6
assert abs(sum(dirichlet(N, t) for t in GRID) / M - 1) < 1e-6
L8 = sum(abs(dirichlet(N, t)) for t in GRID) / M
assert 2.0 < L8 < 2.2, L8

ALT = ("Two panels on the interval from minus pi to pi, with the same vertical scale. Left: the Dirichlet kernel D_8, "
       "a tall peak of height 17 at 0 with side waves that go below 0. Right: the Fejer kernel K_8, a peak of height 9 "
       "at 0 with small side bumps that stay above 0.")


@figure("n7-omap-kernels", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def kernels(left, right):
    xt, xl = [-math.pi, math.pi], [r"-\pi", r"\pi"]
    for c in (left, right):
        c.axes(-3.4, 3.4, -4.5, 18, xlabel="t", ylabel="", xticks=xt, xticklabels=xl, yticks=[9, 17], over=0.1,
               zero="", origin=(-3.4, 0))
    left.function(lambda t: dirichlet(N, t), -math.pi, math.pi, n=800, color="series1", width=0.9)
    right.function(lambda t: fejer(N, t), -math.pi, math.pi, n=800, color="series2", width=0.9)
    left.caption = r"$D_8$, with $\frac{1}{2\pi} \int |D_8| = L_8 \approx 2.1$"
    right.caption = r"$K_8 \ge 0$, with $\frac{1}{2\pi} \int K_8 = 1$"
