"""N8, Chapter 1, fig:fser-opening. The square wave and the sawtooth with partial sums of their Fourier series.

The square wave is sign(theta) on (-pi, pi), with value 0 at 0 and at pi. Its coefficients are 2/(pi i n) for odd n and
0 for even n, so S_N(theta) = (4/pi) sum_{k odd <= N} sin(k theta)/k; the left panel shows S_1, S_3 and S_5. The
sawtooth is theta on (-pi, pi), with coefficients (-1)^n i/n, so S_N(theta) = 2 sum_{n <= N} (-1)^(n+1) sin(n theta)/n;
the right panel shows S_5. The program checks both sets of coefficients by a midpoint rule with 20000 points, and that
every partial sum is 0 at 0 and at pi, where the waves jump (or pass through 0).
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi


def square(t):
    return 0.0 if t in (0.0, -PI, PI) else math.copysign(1.0, t)


def S_square(N):
    return lambda t: 4 / PI * sum(math.sin(k * t) / k for k in range(1, N + 1, 2))


def S_saw(N):
    return lambda t: 2 * sum((-1) ** (n + 1) * math.sin(n * t) / n for n in range(1, N + 1))


M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]


def coeff(f, n):
    return sum(f(t) * cmath.exp(-1j * n * t) for t in MID) / M


for n in range(1, 8):
    want_sq = 2 / (PI * 1j * n) if n % 2 else 0
    assert abs(coeff(square, n) - want_sq) < 1e-6
    assert abs(coeff(lambda t: t, n) - (-1) ** n * 1j / n) < 1e-6
for N in (1, 3, 5):
    assert abs(S_square(N)(0)) < 1e-12 and abs(S_square(N)(PI)) < 1e-12
assert abs(S_saw(5)(PI)) < 1e-12 and abs(S_saw(5)(0)) < 1e-12

ALT = ("Two panels on the interval from -pi to pi. Left: the square wave, -1 on the left half and 1 on the right half, "
       "with the partial sums S_1, S_3 and S_5 of its Fourier series: smooth waves that come closer to the steps as N "
       "grows and pass through 0 at the jump. Right: the sawtooth y = theta with the partial sum S_5, a wavy curve "
       "that follows the line and drops back to 0 at both ends.")


@figure("n8-fser-opening", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(-PI - 0.1, PI + 0.5, -1.6, 1.6, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
              xticklabels=["", r"\pi"], yticks=[-1, 1], over=0.3, zero="", halo=("y-1", "y1"))
    left.label((-PI, 0), r"-\pi", pos="above left", size="footnotesize", gap=2.6)
    left.path([(-PI, -1), (0, -1)], color="ink", width=1.2)
    left.path([(0, 1), (PI, 1)], color="ink", width=1.2)
    for N, col, dash in ((1, "series1", "dashed"), (3, "series2", "dotted"), (5, "series3", "solid")):
        left.function(S_square(N), -PI, PI, n=500, color=col, width=0.8, dash=dash)
    left.label((PI / 2, S_square(1)(PI / 2)), "S_1", pos="above", size="scriptsize", color="series1", gap=2)
    left.label((2.75, S_square(3)(2.75)), "S_3", pos="above right", size="scriptsize", color="series2", gap=3)
    left.label((0.5, S_square(5)(0.5)), "S_5", pos="above left", size="scriptsize", color="series3", gap=3)
    left.caption = r"the square wave and $S_1$, $S_3$, $S_5$"
    right.axes(-PI - 0.1, PI + 0.5, -3.9, 3.9, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
               xticklabels=["", r"\pi"], yticks=[-3, 3], over=0.3, zero="")
    right.label((-PI, 0), r"-\pi", pos="above left", size="footnotesize", gap=2.6)
    right.function(lambda t: t, -PI, PI, n=2, color="ink", width=1.2)
    right.function(S_saw(5), -PI, PI, n=500, color="series3", width=0.8)
    right.label((1.0, S_saw(5)(1.0)), "S_5", pos="below right", size="scriptsize", color="series3", gap=3)
    right.caption = r"the sawtooth and $S_5$"
