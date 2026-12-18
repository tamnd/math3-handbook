"""N6, Chapter 6, fig:mct-parameter. An integral with a parameter.

Left: x -> e^(-tx) sin(x)/x for t = 0.2, 0.5, 1 on (0, 12], in the series colours. Right: the integral
F(t) = pi/2 - arctan t for 0 < t <= 4, with the limit pi/2 at t = 0 marked by a hollow dot.

The program checks F(t) against a midpoint sum at t = 0.5, 1 and 2.
"""

import math

from mhb.figlib import FULL, figure


def h(t, x):
    return math.exp(-t * x) * math.sin(x) / x


def F(t):
    return math.pi / 2 - math.atan(t)


for t in (0.5, 1.0, 2.0):
    cut, m = 80.0 / t, 200000
    step = cut / m
    s = sum(h(t, (i + 0.5) * step) for i in range(m)) * step
    assert abs(s - F(t)) < 1e-6

COLOURS = ["series1", "series2", "series3"]
TS = (0.2, 0.5, 1.0)

ALT = ("Two panels. Left: three damped waves that start at height 1 at x = 0 and oscillate about 0 on the interval "
       "from 0 to 12; the wave for t = 0.2 has the largest swings and the wave for t = 1 dies out fastest. Right: a "
       "decreasing curve from a hollow dot at height pi over 2 at t = 0 down to about 0.24 at t = 4.")


@figure("n6-mct-parameter", size=(FULL * 0.95, 2.0), panels=2, aspect="auto", alt=ALT)
def parameter(left, right):
    left.axes(0, 14, -0.3, 1.1, xlabel="x", ylabel="", xticks=[3, 6, 9, 12], yticks=[0.5, 1], over=0.3)
    for i, t in enumerate(TS):
        left.function(lambda x, t=t: h(t, x), 1e-6, 12, n=300, color=COLOURS[i], width=1.1)
    left.label((1.6, 0.9), "t = 0.2, 0.5, 1", pos="right", size="footnotesize", math=False)
    left.caption = r"$e^{-tx} \sin x / x$"
    right.axes(0, 4.2, 0, 1.75, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1, 1.5], over=0.2)
    right.function(F, 0.01, 4, n=200, color="ink", width=1.2)
    right.point((0, math.pi / 2), hollow=True)
    right.label((0, math.pi / 2), r"\tfrac{\pi}{2}", pos="right", size="footnotesize")
    right.caption = r"$F(t) = \frac{\pi}{2} - \arctan t$"
