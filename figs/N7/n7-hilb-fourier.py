"""N7, Chapter 2, fig:hilb-fourier. Fourier sums of x and of x^2 on [-pi, pi].

With <f, g> = (1/2 pi) int conj(f) g, the coefficients of x are c_n = i (-1)^n / n, so its Fourier sum of degree N is
S_N(x) = sum_{n <= N} 2 (-1)^(n+1) sin(nx)/n. The squared error is pi^2/3 - 2 sum_{n <= N} 1/n^2: 1.290, 0.568 and
0.190 for N = 1, 3, 10. The coefficients of x^2 are c_0 = pi^2/3 and c_n = 2(-1)^n/n^2, so its sum of degree N is
pi^2/3 + sum 4 (-1)^n cos(nx)/n^2. The program checks the squared errors by a midpoint rule.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def S(N):
    return lambda x: sum(2 * (-1) ** (n + 1) * math.sin(n * x) / n for n in range(1, N + 1))


def T(N):
    return lambda x: PI ** 2 / 3 + sum(4 * (-1) ** n * math.cos(n * x) / n ** 2 for n in range(1, N + 1))


M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]


def err2(f, g):
    return sum((f(x) - g(x)) ** 2 for x in MID) / M


for N, want in ((1, 1.290), (3, 0.568), (10, 0.190)):
    exact = PI ** 2 / 3 - 2 * sum(1 / n ** 2 for n in range(1, N + 1))
    assert abs(exact - want) < 5e-4 and abs(err2(lambda x: x, S(N)) - exact) < 1e-6
assert err2(lambda x: x * x, T(3)) < 0.07         # the sums of x^2 are close on the whole interval
assert abs(S(10)(PI)) < 1e-12 and max(S(10)(x) for x in MID) > PI   # 0 at pi, and an overshoot near pi

ALT = ("Two panels. Left: on the interval from -pi to pi, the straight line y = x and its Fourier sums S_1, S_3 and "
       "S_10, wavy curves that follow the line and drop to 0 at both ends, overshooting just before the ends. Right: "
       "the parabola y = x squared and its Fourier sums of degree 1 and 3, which stay close to the parabola on the "
       "whole interval.")


@figure("n7-hilb-fourier", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def fourier(left, right):
    left.axes(-PI - 0.1, PI + 0.5, -3.9, 3.9, xlabel="x", ylabel="", xticks=[-PI, PI],
              xticklabels=["", r"\pi"], yticks=[-3, 3], over=0.3, zero="")
    left.label((-PI, 0), r"-\pi", pos="above left", size="footnotesize", gap=2.6)
    left.function(lambda x: x, -PI, PI, n=2, color="ink", width=1.2)
    for N, col, dash in ((1, "series1", "dashed"), (3, "series2", "dotted"), (10, "series3", "solid")):
        left.function(S(N), -PI, PI, n=600, color=col, width=0.8, dash=dash)
    left.label((-PI / 2, S(1)(-PI / 2)), "S_1", pos="below", size="scriptsize", color="series1", gap=2)
    left.label((1.2, S(3)(1.2)), "S_3", pos="below right", size="scriptsize", color="series2", gap=2)
    left.label((2.86, 3.45), "S_{10}", pos="left", size="scriptsize", color="series3", gap=5)
    left.caption = "$x$ and $S_1$, $S_3$, $S_{10}$"
    right.axes(-PI - 0.1, PI + 0.5, -1.0, 10.5, xlabel="x", ylabel="", xticks=[-PI, PI],
               xticklabels=[r"-\pi", r"\pi"], yticks=[5, 10], over=0.6, zero="")
    right.function(lambda x: x * x, -PI, PI, n=300, color="ink", width=1.2)
    right.function(T(1), -PI, PI, n=300, color="series1", width=0.8, dash="dashed")
    right.function(T(3), -PI, PI, n=300, color="series2", width=0.8)
    right.label((0, T(1)(0)), "N = 1", pos="below right", size="scriptsize", color="series1", gap=2)
    right.label((2.2, T(3)(2.2)), "N = 3", pos="right", size="scriptsize", color="series2", gap=4)
    right.caption = "$x^2$ and its sums of degree $1$ and $3$"
