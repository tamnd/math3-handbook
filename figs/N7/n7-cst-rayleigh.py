"""N7, Chapter 10, fig:cst-rayleigh. The test function x(1 - x) and the first eigenfunction of K.

The test function f(x) = x(1 - x) gives the Rayleigh quotient R_K(f) = 17/168 against mu_1 = 1/pi^2. The figure
scales f to 4x(1 - x), so that it agrees with sin(pi x) at x = 1/2. The program checks that 4x(1 - x) >= sin(pi x)
on [0, 1], that the gap is at most 0.06, and the value 17/168 by the trapezoid rule.
"""

import math

from mhb.figlib import figure

N = 20000
XS = [i / N for i in range(N + 1)]
GAP = [4 * x * (1 - x) - math.sin(math.pi * x) for x in XS]
assert min(GAP) > -1e-12 and max(GAP) < 0.06


def kf(x):
    return (x - 2 * x ** 3 + x ** 4) / 12


def trap(g):
    return sum((g(XS[i]) + g(XS[i + 1])) / 2 for i in range(N)) / N


num = trap(lambda x: x * (1 - x) * kf(x))
den = trap(lambda x: (x * (1 - x)) ** 2)
assert abs(num / den - 17 / 168) < 1e-8 and 17 / 168 < 1 / math.pi ** 2

ALT = ("On the interval from 0 to 1, two arches that start and end at 0 and both reach 1 at x = 1/2. The solid "
       "parabola 4x(1 - x) lies slightly above the dashed sine arch sin(pi x) on each side of the middle, and the "
       "two curves are hard to tell apart.")


@figure("n7-cst-rayleigh", size=(3.0, 1.9), aspect="auto", alt=ALT)
def rayleigh(c):
    c.axes(0, 1.08, 0, 1.12, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1], over=0.06)
    c.function(lambda x: 4 * x * (1 - x), 0, 1, n=200, color="accent", width=1.1)
    c.function(lambda x: math.sin(math.pi * x), 0, 1, n=200, color="ink", width=0.8, dash="dashed")
    c.label((0.17, 4 * 0.17 * 0.83), "4x(1 - x)", pos="above left", size="scriptsize", color="accent", gap=2)
    c.label((0.8, math.sin(0.8 * math.pi)), r"\sin(\pi x)", pos="below left", size="scriptsize", gap=3)
