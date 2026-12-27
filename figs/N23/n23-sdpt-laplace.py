"""N23, Chapter 6, fig:sdpt-laplace. The function phi(t) = t - ln t and the weights e^(-x (phi(t) - 1)).

The program checks that the minimum is phi(1) = 1, and that the strip |t - 1| <= 2/sqrt(20) has about 95 percent of the
integral for x = 20.
"""

import math

from mhb.figlib import FULL, figure


def phi(t):
    return t - math.log(t)


def w(t, x):
    return math.exp(-x * (phi(t) - 1))


def simpson(g, a, b, m=4000):
    h = (b - a) / m
    return h / 3 * (g(a) + g(b) + 4 * sum(g(a + k * h) for k in range(1, m, 2)) + 2 * sum(g(a + k * h) for k in range(2, m, 2)))


R = 2 / math.sqrt(20)
assert phi(1) == 1 and all(phi(k / 100) > 1 for k in range(1, 400) if k != 100)
_all, _strip = simpson(lambda t: w(t, 20), 1e-9, 5), simpson(lambda t: w(t, 20), 1 - R, 1 + R)
assert 0.94 < _strip / _all < 0.96
assert abs(_all / math.sqrt(2 * math.pi / 20) - 1 - 1 / 240) < 1e-4

ALT = ("Left: a curve that falls from the upper left to a flat lowest point at t = 1 with the value 1 and then rises "
       "slowly. Right: three peaks at t = 1 with the height 1. The widest one is for x = 5, the narrowest one for x = 100. "
       "A light strip from about 0.55 to 1.45 has nearly all of the area under the middle curve.")


@figure("n23-sdpt-laplace", size=(FULL, 2.2), aspect="auto", alt=ALT, panels=2)
def laplace(left, right):
    left.axes(0, 3, 0, 3, xlabel="t", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.12, zero="0")
    left.function(phi, 0.0525, 3, n=300, color="series1", width=1.4)
    left.segment((1, 0), (1, 1), color="muted", width=0.6, dash="dashed")
    left.segment((0, 1), (1, 1), color="muted", width=0.6, dash="dashed")
    left.point((1, 1), color="ink", r=1.8)
    left.label((2.2, phi(2.2)), r"\varphi(t) = t - \ln t", pos="above", size="footnotesize", color="series1", gap=8)
    right.region([(1 - R, 0), (1 + R, 0), (1 + R, 1), (1 - R, 1)], color="muted", k=0.82)
    right.axes(0, 3, 0, 1.05, xlabel="t", ylabel="", xticks=[1, 2, 3], yticks=[1], over=0.12, zero="0")
    for x, col, at in ((5, "series1", 1.75), (20, "series2", 0), (100, "series3", 0)):
        right.function(lambda t, x=x: w(t, x), 0.002, 3, n=500, color=col, width=1.2)
        if at:
            right.label((at, w(at, x)), f"x = {x}", pos="right", size="scriptsize", color=col, gap=4)
    right.segment((1.08, w(1.08, 100)), (1.62, 0.9), color="series3", width=0.5)
    right.label((1.62, 0.9), "x = 100", pos="right", size="scriptsize", color="series3", gap=2)
    right.segment((0.8, w(0.8, 20)), (0.5, 0.9), color="series2", width=0.5)
    right.label((0.5, 0.9), "x = 20", pos="left", size="scriptsize", color="series2", gap=2)
