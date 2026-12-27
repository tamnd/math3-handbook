"""N23, Chapter 6, fig:sdpt-uniform. The integral of g(t) e^(-x t^2) from a to infinity for g(t) = 1/(1 + t) and x = 20.

All values are multiplied by e^(x a^2). The program checks the table of Section 6.8 and the bound of thm:sdpt-uniform-erfc with M = 2.
"""

import math

from mhb.figlib import FULL, figure

X = 20.0


def exact(a, m=1200, top=1.6):
    h = top / m
    v = [math.exp(-X * (s * s + 2 * a * s)) / (1 + a + s) for s in (k * h for k in range(m + 1))]
    return h / 3 * (v[0] + v[-1] + 4 * sum(v[1:-1:2]) + 2 * sum(v[2:-1:2]))


def uniform(a):
    r = a * math.sqrt(X)
    return 0.5 * math.sqrt(math.pi / X) * math.exp(r * r) * math.erfc(r) - 1 / (1 + a) / (2 * X)


def simple(a):
    return 1 / (1 + a) / (2 * a * X)


for _a, _i, _u in ((0, 0.17715, 0.17317), (0.05, 0.12915, 0.12634), (0.2, 0.032074, 0.031442), (1, 2.4870e-11, 2.4562e-11)):
    _e = math.exp(-X * _a * _a)
    assert abs(exact(_a) * _e / _i - 1) < 5e-5 and abs(uniform(_a) * _e / _u - 1) < 5e-5
assert all(abs(exact(k / 50) - uniform(k / 50)) <= math.sqrt(math.pi) / 4 * X**-1.5 for k in range(51))
assert abs(simple(0.05) * math.exp(-0.05) - 0.45297) < 1e-5

ALT = ("Three falling curves on the interval from 0 to 1. A solid curve begins at about 0.177 and falls to about 0.012. A "
       "dashed curve is close to it, a little lower. A dotted curve comes from far above at the left edge and meets them only "
       "near a = 0.6.")


@figure("n23-sdpt-uniform", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def uniform_figure(c):
    c.axes(0, 1, 0, 0.21, xlabel="a", ylabel="", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0.05, 0.1, 0.15, 0.2], over=0.04, zero="")
    lo = next(k / 10000 for k in range(1, 10000) if simple(k / 10000) <= 0.21)
    c.function(simple, lo, 1, n=300, color="series3", width=1.4, dash="dotted")
    c.function(exact, 0, 1, n=100, color="series1", width=1.5)
    c.function(uniform, 0, 1, n=100, color="series2", width=1.1, dash="dashed")
