"""N24, Chapter 6, fig:plem-split. A real density on the unit circle and its two parts.

The density is 0.8 + 0.9 cos s + 0.5 sin 2s + 0.3 cos 3s. The part Phi^+ keeps the terms with n >= 0 of the Fourier series,
and -Phi^- the others. The program computes both with the trapezoidal rule near the circle and compares.
"""

import cmath
import math

from mhb.figlib import FULL, figure

COEFF = {0: 0.8, 1: 0.45, -1: 0.45, 2: -0.25j, -2: 0.25j, 3: 0.15, -3: 0.15}


def part(s, keep):
    return sum(c * cmath.exp(1j * n * s) for n, c in COEFF.items() if keep(n))


def density(s):
    return part(s, lambda n: True).real


def plus(s):
    return part(s, lambda n: n >= 0)


def minus(s):
    return part(s, lambda n: n < 0)


def cauchy(z, n=4000):
    h = 2 * math.pi / n
    return sum(density(i * h) * cmath.exp(1j * i * h) / (cmath.exp(1j * i * h) - z) for i in range(n)) / n


for _s in (0.3, 2.0, 4.4):
    assert abs(density(_s) - (0.8 + 0.9 * math.cos(_s) + 0.5 * math.sin(2 * _s) + 0.3 * math.cos(3 * _s))) < 1e-12
    assert abs(cauchy(0.99 * cmath.exp(1j * _s)) - plus(_s)) < 0.03
    assert abs(-cauchy(1.01 * cmath.exp(1j * _s)) - minus(_s)) < 0.03
    assert abs(plus(_s).real - minus(_s).real - 0.8) < 1e-12 and abs(plus(_s).imag + minus(_s).imag) < 1e-12

ALT = ("Two panels over the angle s from 0 to 2 pi. Left, a wavy curve phi and two other curves whose waves have half the "
       "height, which differ from each other by a constant. At each angle the two values add up to phi. Right, two wavy "
       "curves that are mirror images of each other in the horizontal axis.")


@figure("n24-plem-split", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def split(left, right):
    ticks = dict(xticks=[math.pi, 2 * math.pi], xticklabels=["", r"2\pi"])
    left.axes(0, 7.0, -1.0, 2.3, xlabel="s", ylabel="", yticks=[1, 2], over=0.3, zero="", **ticks)
    left.function(density, 0, 2 * math.pi, n=240, color="ink", width=1.3)
    left.function(lambda s: plus(s).real, 0, 2 * math.pi, n=240, color="series1", width=1.2)
    left.function(lambda s: minus(s).real, 0, 2 * math.pi, n=240, color="series2", width=1.2)
    left.label((math.pi, 0), r"\pi", pos="below left", size="footnotesize", gap=2.6)
    left.label((0.75, density(0.75)), r"\varphi", pos="above right", size="footnotesize", gap=3)
    left.label((2 * math.pi, plus(0).real), r"\operatorname{Re} \Phi^+", pos="right", size="footnotesize", color="series1", gap=4)
    left.label((2 * math.pi, minus(0).real), r"\operatorname{Re} (-\Phi^-)", pos="right", size="footnotesize", color="series2",
               gap=4)
    right.axes(0, 7.0, -1.0, 1.0, xlabel="s", ylabel="", yticks=[-1, 1], over=0.18, zero="", **ticks)
    right.function(lambda s: plus(s).imag, 0, 2 * math.pi, n=240, color="series1", width=1.2)
    right.function(lambda s: minus(s).imag, 0, 2 * math.pi, n=240, color="series2", width=1.2)
    right.label((math.pi, 0), r"\pi", pos="below right", size="footnotesize", gap=2.6)
    right.label((2.3, plus(2.3).imag), r"\operatorname{Im} \Phi^+", pos="above right", size="footnotesize", color="series1", gap=3)
    right.label((2.3, minus(2.3).imag), r"\operatorname{Im} (-\Phi^-)", pos="below right", size="footnotesize", color="series2", gap=3)
