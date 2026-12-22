"""N9, Chapter 3, fig:plp-harnack. Bounds for a positive harmonic function on a ball in R^3 with u(0) = 1.

With t = rho/R the best bounds are (1 - t)/(1 + t)^2 and (1 + t)/(1 - t)^2, and the simple bound is 1/(1 - t)^3. The
program checks the values 2/9, 6 and 8 at t = 1/2. It checks that p(x) = (1 - |x|^2)/|x - e|^3 (R = 1) is harmonic by
differences, that p(0) = 1, and that it attains the two best bounds at -t e and t e and stays between them elsewhere.
"""

import math

from mhb.figlib import WIDE, figure


def low(t):
    return (1 - t) / (1 + t) ** 2


def high(t):
    return (1 + t) / (1 - t) ** 2


def simple(t):
    return 1 / (1 - t) ** 3


def p(x, y, z):
    return (1 - x * x - y * y - z * z) / math.dist((x, y, z), (0, 0, 1)) ** 3


assert abs(low(0.5) - 2 / 9) < 1e-15 and high(0.5) == 6 and simple(0.5) == 8 and p(0, 0, 0) == 1
for t in (0.2, 0.5, 0.8):
    assert abs(p(0, 0, t) - high(t)) < 1e-9 and abs(p(0, 0, -t) - low(t)) < 1e-12 and high(t) < simple(t)
    for k in range(1, 20):
        a = math.pi * k / 20
        assert low(t) < p(t * math.sin(a), 0, t * math.cos(a)) < high(t)
Q, D = (0.2, -0.3, 0.4), 1e-3
LAP = sum(p(*[Q[i] + D * (i == j) for i in range(3)]) + p(*[Q[i] - D * (i == j) for i in range(3)]) - 2 * p(*Q)
          for j in range(3)) / D ** 2
assert abs(LAP) < 1e-3

TOP = 10.0
ALT = ("Three graphs against rho/R from 0 to 1. All start at 1. The lower solid curve falls to 0 and has a dot at the "
       "height 2/9 for rho/R = 1/2. The upper solid curve rises without bound and has a dot at the height 6. The "
       "dashed curve lies above it and has a dot at the height 8.")


@figure("n9-plp-harnack", size=(WIDE * 0.85, 2.3), aspect="auto", alt=ALT)
def harnack(c):
    c.axes(0, 1, 0, TOP, xlabel=r"\rho/R", ylabel="", xticks=[0.5, 1], xticklabels=[r"\frac12", "1"],
           yticks=[1, 6, 8], over=0.06)
    c.helper((0.5, 0), (0.5, 8))
    c.helper((0, 8), (0.5, 8))
    c.helper((0, 6), (0.5, 6))
    c.function(simple, 0, 1 - TOP ** (-1 / 3), n=200, color="muted", width=0.9, dash="dashed")
    c.function(high, 0, 0.5949, n=200, color="series2", width=1.1)
    c.function(low, 0, 1, n=200, color="series1", width=1.1)
    c.point((0.5, 8), color="muted")
    c.point((0.5, 6), color="series2")
    c.point((0.5, 2 / 9), label=r"\frac29", pos="above right", color="series1", size="scriptsize")
    c.label((0.565, high(0.565)), r"\frac{R(R + \rho)}{(R - \rho)^2}", pos="right", size="scriptsize",
            color="series2", gap=6)
    c.label((0.76, low(0.76)), r"\frac{R(R - \rho)}{(R + \rho)^2}", pos="above", size="scriptsize",
            color="series1", gap=5)
    c.label((0.38, simple(0.38)), r"\Big( \frac{R}{R - \rho} \Big)^{\!3}", pos="above left", size="scriptsize", gap=3)
