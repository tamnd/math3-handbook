"""N8, Chapter 3, fig:ltwo-sobolev. Three functions and the decay of their coefficients, which places them in H^s.

The square wave sign(theta) has |f^(n)| = 2/(pi n) for odd n (slope -1 on log scales, in H^s for s < 1/2). The
triangle wave |theta| has |f^(n)| = 2/(pi n^2) for odd n (slope -2, in H^s for s < 3/2). The Poisson kernel
P_{1/2}(theta) = (3/4)/(5/4 - cos theta) has coefficients 2^(-|n|), with P_{1/2}(0) = 3 and P_{1/2}(pi) = 1/3. The
right panel shows (log10 n, log10 |f^(n)|) for n = 1, ..., 41, cut at 10^-4. The program checks the three sets of
coefficients by a midpoint rule with 20000 points, the two slopes, and the values of P_{1/2}.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]


def P(t):
    return 0.75 / (1.25 - math.cos(t))


def coeff(f, n):
    return sum(f(t) * cmath.exp(-1j * n * t) for t in MID) / M


for n in (1, 2, 3, 5, 9):
    assert abs(abs(coeff(lambda t: math.copysign(1.0, t), n)) - (2 / (PI * n) if n % 2 else 0)) < 1e-6
    assert abs(abs(coeff(abs, n)) - (2 / (PI * n * n) if n % 2 else 0)) < 1e-6
    assert abs(coeff(P, n) - 2.0 ** -n) < 1e-12
assert abs(P(0) - 3) < 1e-12 and abs(P(PI) - 1 / 3) < 1e-12
L = math.log10
ODD = range(1, 42, 2)
assert abs((L(2 / (PI * 41)) - L(2 / PI)) / L(41) + 1) < 1e-12
assert abs((L(2 / (PI * 41 ** 2)) - L(2 / PI)) / L(41) + 2) < 1e-12
POIS = [n for n in range(1, 42) if 2.0 ** -n >= 1e-4]
assert POIS[-1] == 13

ALT = ("Two panels. Left: on the interval from -pi to pi, the square wave (-1 then 1), the triangle wave |theta| "
       "(a V from pi down to 0 and back) and the Poisson kernel P_1/2, a bump of height 3 at 0 that falls to 1/3 at "
       "the ends. Right: both axes logarithmic, n from 1 to 41; the coefficients of the square wave lie on a line of "
       "slope -1, those of the triangle wave on a line of slope -2, and those of P_1/2, 2^-n, plunge below both and "
       "leave the picture after n = 13.")


@figure("n8-ltwo-sobolev", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def sobolev(left, right):
    left.axes(-PI - 0.1, PI + 0.5, -1.3, 3.4, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
              xticklabels=["", r"\pi"], yticks=[-1, 1, 3], over=0.3, zero="", halo=("y-1",))
    left.label((-PI, 0), r"-\pi", pos="above left", size="footnotesize", gap=2.6)
    left.path([(-PI, -1), (0, -1)], color="series1", width=0.9)
    left.path([(0, 1), (PI, 1)], color="series1", width=0.9)
    left.path([(-PI, PI), (0, 0), (PI, PI)], color="series2", width=0.9, dash="dashed")
    left.function(P, -PI, PI, n=400, color="series3", width=0.9, dash="dotted")
    left.label((-2.2, -1), r"\operatorname{sgn}\theta", pos="below", size="scriptsize", color="series1", gap=2)
    left.label((-2.6, 2.6), r"|\theta|", pos="above right", size="scriptsize", color="series2", gap=2)
    left.label((0.35, P(0.35)), "P_{1/2}", pos="right", size="scriptsize", color="series3", gap=3)
    left.caption = r"$\operatorname{sgn}\theta$, $|\theta|$, $P_{1/2}$"
    right.axes(0, 1.68, -4.0, 0.2, xlabel="n", ylabel="", xticks=[0, 1, L(41)], xticklabels=["1", "10", "41"],
               yticks=[-4, -3, -2, -1, 0], yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"],
               over=0.08, zero="", origin=(0, -4.0))
    for n in ODD:
        right.point((L(n), L(2 / (PI * n))), r=1.1, color="series1")
        right.point((L(n), L(2 / (PI * n * n))), r=1.1, color="series2", hollow=True)
    for n in POIS:
        right.point((L(n), L(2.0 ** -n)), r=1.1, color="series3")
    right.label((L(41), L(2 / (PI * 41))), r"\tfrac{2}{\pi n}", pos="above", size="scriptsize", color="series1",
                gap=3)
    right.label((L(41), L(2 / (PI * 41 ** 2))), r"\tfrac{2}{\pi n^2}", pos="above", size="scriptsize",
                color="series2", gap=5)
    right.label((L(9), L(2.0 ** -9)), r"2^{-n}", pos="left", size="scriptsize", color="series3", gap=4)
    right.caption = r"$|\hat f(n)|$"
