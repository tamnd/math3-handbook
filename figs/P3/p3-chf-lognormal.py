"""P3, Chapter 6, fig:chf-lognormal. The lognormal density and a twin with the same moments.

The lognormal density is f(x) = exp(-(log x)^2 / 2) / (x sqrt(2 pi)) for x > 0. Its twin is
g(x) = f(x) (1 + a sin(2 pi log x)) with a = 1/2. Both have the moments E[X^k] = exp(k^2 / 2) for k = 0, 1, 2, ...
Panel (a) draws f and g on (0, 4]. Panel (b) draws the densities of Y = log X under the two laws on [-3, 3]: the
normal density and the same density times 1 + a sin(2 pi y). The program checks the moments k = 0, ..., 3 of g by
the midpoint rule in y on [-30, 30].
"""

import math

from mhb.figlib import FULL, figure

A = 0.5


def f(x):
    return math.exp(-math.log(x) ** 2 / 2) / (x * math.sqrt(2 * math.pi)) if x > 0 else 0.0


def g(x):
    return f(x) * (1 + A * math.sin(2 * math.pi * math.log(x))) if x > 0 else 0.0


def moment(k, m=60000):
    h = 60 / m
    s = 0.0
    for j in range(m):
        y = -30 + h * (j + 0.5)
        s += math.exp(k * y - y * y / 2) * (1 + A * math.sin(2 * math.pi * y))
    return s * h / math.sqrt(2 * math.pi)


assert all(abs(moment(k) / math.exp(k * k / 2) - 1) < 1e-6 for k in range(4))

ALT = ("Two panels. (a) Over x from 0 to 4, a smooth skewed density with its top near x = 0.37, and a wavy twin "
       "that crosses it several times. (b) Over y from -3 to 3, a normal bell and a wavy curve that oscillates "
       "around it with the period 1.")


@figure("p3-chf-lognormal", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def lognormal(a, b):
    a.axes(0, 4, 0, 1.0, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], origin=(0, 0), over=0.15)
    a.function(f, 0.001, 4, n=800, color="series1", width=0.9)
    a.function(g, 0.001, 4, n=800, color="series2", width=0.8, dash="dashed")
    a.caption = r"$f$ and $g$"
    b.axes(-3, 3, 0, 0.62, xlabel="y", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0.2, 0.4, 0.6], origin=(-3, 0),
           over=0.3)
    b.function(lambda y: math.exp(-y * y / 2) / math.sqrt(2 * math.pi), -3, 3, n=401, color="series1", width=0.9)
    b.function(lambda y: math.exp(-y * y / 2) / math.sqrt(2 * math.pi) * (1 + A * math.sin(2 * math.pi * y)), -3, 3,
               n=401, color="series2", width=0.8, dash="dashed")
    b.caption = r"the same laws for $Y = \log X$"
