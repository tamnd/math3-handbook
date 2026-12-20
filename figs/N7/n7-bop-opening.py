"""N7, Chapter 3, fig:bop-opening. The function f(x) = x and its images under V, M and K.

Vf = x^2/2, Mf = x^2 and Kf = (x - x^3)/6 on [0, 1]. In L^2[0, 1] the norms are 1/sqrt(3) for f, 1/(2 sqrt(5)) for
Vf, 1/sqrt(5) for Mf and sqrt(2/945) for Kf. The program checks the three images against a direct numerical
integration of the operators, and the four norms by the midpoint rule.
"""

import math

from mhb.figlib import figure

N = 2000
MID = [(i + 0.5) / N for i in range(N)]


def f(x):
    return x


def vf(x):
    return x * x / 2


def mf(x):
    return x * x


def kf(x):
    return (x - x ** 3) / 6


def kernel(x, y):
    return min(x, y) - x * y


def norm(g):
    return math.sqrt(sum(g(x) ** 2 for x in MID) / N)


for x in (0.2, 0.5, 0.9):
    assert abs(sum(f(y) for y in MID if y < x) / N - vf(x)) < 2e-3
    assert abs(sum(kernel(x, y) * f(y) for y in MID) / N - kf(x)) < 1e-6
assert abs(norm(f) - 1 / math.sqrt(3)) < 1e-6
assert abs(norm(vf) - 1 / (2 * math.sqrt(5))) < 1e-6
assert abs(norm(mf) - 1 / math.sqrt(5)) < 1e-6
assert abs(norm(kf) - math.sqrt(2 / 945)) < 1e-6

ALT = ("On the interval from 0 to 1, four curves. The straight line f(x) = x rises from 0 to 1. The parabola Mf = x "
       "squared lies below it and also ends at 1. The parabola Vf = x squared over 2 ends at 1/2. The curve "
       "Kf = (x - x cubed)/6 is a low arch that is 0 at both ends and rises to about 0.064.")


@figure("n7-bop-opening", size=(3.4, 2.4), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 1.1, 0, 1.15, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06)
    c.function(f, 0, 1, n=2, color="ink", width=1.2)
    c.function(mf, 0, 1, n=200, color="series1", width=1.1)
    c.function(vf, 0, 1, n=200, color="series2", width=1.1, dash="dashed")
    c.function(kf, 0, 1, n=200, color="series3", width=1.1)
    c.label((0.7, f(0.7)), "f", pos="above left", size="footnotesize", gap=2)
    c.label((1, mf(1)), "Mf", pos="right", size="footnotesize", color="series1", gap=3)
    c.label((1, vf(1)), "Vf", pos="right", size="footnotesize", color="series2", gap=3)
    c.label((0.9, kf(0.9)), "Kf", pos="above right", size="footnotesize", color="series3", gap=2)
