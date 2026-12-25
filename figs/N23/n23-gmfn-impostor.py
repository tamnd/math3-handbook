"""N23, Chapter 1, fig:gmfn-impostor. The gamma function and a second function with the same recursion.

G(x) = Gamma(x) (1 + 0.1 sin(2 pi x)) satisfies G(1) = 1 and G(x + 1) = x G(x), since the factor has the period 1. Left:
both functions on 0.15 <= x <= 4.4, with the common values 0!, 1!, 2!, 3! at x = 1, 2, 3, 4. Right: the logarithms on
0.2 <= x <= 5. The program checks the recursion and the four values for both functions. It also checks that the second
differences of ln Gamma are positive on the interval, and that some second differences of ln G are negative.
"""

import math

from mhb.figlib import FULL, figure


def factor(x):
    return 1 + 0.1 * math.sin(2 * math.pi * x)


def g(x):
    return math.gamma(x) * factor(x)


def lng(x):
    return math.lgamma(x) + math.log(factor(x))


for _i in range(1, 40):
    _x = 0.1 * _i
    assert abs(g(_x + 1) - _x * g(_x)) < 1e-9 * g(_x + 1)
for _n in range(1, 5):
    assert abs(math.gamma(_n) - math.factorial(_n - 1)) < 1e-12
    assert abs(g(_n) - math.factorial(_n - 1)) < 1e-12
GRID = [0.25 + 0.05 * _i for _i in range(95)]


def second(f, x, h=0.05):
    return f(x - h) - 2 * f(x) + f(x + h)


assert min(second(math.lgamma, _x) for _x in GRID) > 0
assert min(second(lng, _x) for _x in GRID) < -0.005

ALT = ("Two panels. Left: the graph of the gamma function between 0.15 and 4.4, and a dashed curve that goes above and "
       "below it like a wave. Both curves go through four dots with the heights 1, 1, 2 and 6 at x = 1, 2, 3, 4. "
       "Right: the logarithms of the two functions between 0.2 and 5. The solid curve bends upward everywhere. The "
       "dashed curve has waves and is not convex.")


@figure("n23-gmfn-impostor", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def impostor(left, right):
    left.axes(0, 4.6, 0, 11, ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 6, 10], over=0.25)
    left.function(math.gamma, 0.15, 4.4, n=300, color="series1", width=1.2)
    left.function(g, 0.15, 4.4, n=300, color="series2", width=1.0, dash="dashed")
    left.points([(n, math.factorial(n - 1)) for n in range(1, 5)], color="ink")
    left.label((3.55, math.gamma(3.55)), r"\Gamma", pos="above left", size="scriptsize", color="series1", gap=4)
    left.label((4.25, g(4.25)), "G", pos="above left", size="scriptsize", color="series2", gap=4)
    left.caption = r"$\Gamma(x)$ and $G(x)$"
    right.axes(0, 5.1, -0.6, 3.3, ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3], over=0.25, zero="")
    right.function(math.lgamma, 0.2, 5, n=300, color="series1", width=1.2)
    right.function(lng, 0.2, 5, n=300, color="series2", width=1.0, dash="dashed")
    right.label((4.2, math.lgamma(4.2)), r"\ln \Gamma", pos="below right", size="scriptsize", color="series1", gap=4)
    right.label((4.3, lng(4.3)), r"\ln G", pos="above left", size="scriptsize", color="series2", gap=4)
    right.caption = r"$\ln \Gamma(x)$ and $\ln G(x)$"
