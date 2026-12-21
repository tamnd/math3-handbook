"""N8, Chapter 1, fig:fser-modulation. A translate and a modulation, seen through the Fourier coefficients.

The function is the Poisson kernel f = P_r with r = 0.6, so f(theta) = 0.64/(1.36 - 1.2 cos(theta)), with peak 4 at 0 and
coefficients 0.6^|n|. Its translate f(theta - a) with a = pi/2 has the coefficients e^{-i n a} 0.6^|n|, of the same size.
Its modulation e^{4 i theta} f(theta) has the coefficients 0.6^|n - 4|: the sizes move 4 places to the right. The
program computes the coefficients of the translate and of the modulation by the trapezoid rule with 1024 points and
checks both rules.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
R, A, K = 0.6, PI / 2, 4


def f(t):
    return (1 - R * R) / (1 - 2 * R * math.cos(t) + R * R)


M = 1024
GRID = [2 * PI * j / M for j in range(M)]


def coeff(g, n):
    return sum(g(t) * cmath.exp(-1j * n * t) for t in GRID) / M


assert abs(f(0) - 4) < 1e-12
for n in range(-8, 9):
    assert abs(coeff(lambda t: f(t - A), n) - cmath.exp(-1j * n * A) * R ** abs(n)) < 1e-12
    assert abs(coeff(lambda t: cmath.exp(1j * K * t) * f(t), n) - R ** abs(n - K)) < 1e-12

ALT = ("Two panels. Left: on the interval from -pi to pi, a bump f with its peak 4 at 0, and its translate, the same "
       "bump moved right by pi/2. Right: the sizes of the Fourier coefficients for n from -8 to 8. The function and "
       "its translate share one tent of dots, peaked at n = 0; the modulation by e^(4 i theta) has the same tent moved "
       "4 places to the right, peaked at n = 4.")


@figure("n8-fser-modulation", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def modulation(left, right):
    left.axes(-PI - 0.1, PI + 0.4, 0, 4.4, xlabel=r"\theta", ylabel="", xticks=[-PI, PI / 2, PI],
              xticklabels=[r"-\pi", r"\tfrac{\pi}{2}", r"\pi"], yticks=[4], over=0.3, zero="")
    left.function(f, -PI, PI, n=500, color="series1", width=1.0)
    left.function(lambda t: f(t - A), -PI, PI, n=500, color="series2", width=1.0, dash="dashed")
    left.label((-0.45, f(-0.45)), "f", pos="left", size="scriptsize", color="series1", gap=3)
    left.label((A + 0.45, f(0.45)), r"f(\theta - \tfrac{\pi}{2})", pos="right", size="scriptsize", color="series2",
               gap=3)
    left.caption = "$f$ and a translate"
    right.axes(-8.6, 8.6, 0, 1.1, xlabel="n", ylabel="", xticks=[-8, -4, 0, 4, 8], yticks=[1], over=0.6, zero="")
    right.polyline([(n, R ** abs(n)) for n in range(-8, 9)], color="series1", width=0.5)
    right.polyline([(n, R ** abs(n - K)) for n in range(-8, 9)], color="series3", width=0.5, dash="dashed")
    for n in range(-8, 9):
        right.point((n, R ** abs(n)), r=1.2, color="series1")
        right.point((n, R ** abs(n - K)), r=1.2, color="series3", hollow=True)
    right.label((-1, R), r"f,\ f(\theta - \tfrac{\pi}{2})", pos="above left", size="scriptsize", color="series1", gap=3)
    right.label((5, R), r"e^{4i\theta} f", pos="above right", size="scriptsize", color="series3", gap=3)
    right.caption = "sizes of the coefficients"
