"""N8, Chapter 12, fig:fpde-wave. The two parts of d'Alembert's formula at t = 0, 1 and 2.5.

Left: f = e^(-pi x^2) and g = 0, u = (f(x + t) + f(x - t))/2. Right: f = 0 and g = e^(-pi x^2),
u = (erf(sqrt(pi) (x + t)) - erf(sqrt(pi) (x - t)))/4. The program checks that the two bumps have the height 1/2,
that the plateau at t = 2.5 has the height 1/2, and the wave equation by second differences.
"""

import math

from mhb.figlib import FULL, figure

R = math.sqrt(math.pi)
TS = ((1.0, "series1", "dashed"), (2.5, "series2", "solid"))


def f(x):
    return math.exp(-math.pi * x * x)


def left_u(x, t):
    return (f(x + t) + f(x - t)) / 2


def right_u(x, t):
    return (math.erf(R * (x + t)) - math.erf(R * (x - t))) / 4


h = 1e-3
for u in (left_u, right_u):
    for x, t in ((0.3, 1.0), (1.2, 1.0), (2.0, 2.5)):
        assert abs((u(x, t + h) + u(x, t - h) - u(x + h, t) - u(x - h, t)) / h ** 2) < 1e-4
assert abs(left_u(1, 1) - 0.5) < 1e-5 and abs(left_u(2.5, 2.5) - 0.5) < 1e-12
assert abs(right_u(0, 2.5) - 0.5) < 1e-9 and abs(right_u(1, 2.5) - 0.5) < 1e-3 and right_u(0, 1) > 0.49

ALT = ("Two panels over x from -4 to 4. Left: a bump of height 1 at 0 in a thin line, two bumps of height 1/2 at -1 "
       "and 1 for t = 1, and two such bumps at -2.5 and 2.5 for t = 2.5. Right: a hill of height nearly 1/2 between "
       "-1 and 1 for t = 1, and a plateau of height 1/2 between -2.5 and 2.5 for t = 2.5.")


@figure("n8-fpde-wave", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def wave(left, right):
    for c, u in ((left, left_u), (right, right_u)):
        c.axes(-4, 4, 0, 1.1, xlabel="x", ylabel="", xticks=[-2.5, -1, 1, 2.5], yticks=[0.5, 1], over=0.1, zero="",
               origin=(-4, 0))
        c.function(lambda x: u(x, 0), -4, 4, n=500, color="muted", width=0.6)
        for t, col, dash in TS:
            c.function(lambda x: u(x, t), -4, 4, n=500, color=col, width=0.9, dash=dash)
    left.label((-1.1, 0.5), "t = 1", pos="above", size="scriptsize", color="series1", gap=2)
    left.label((2.5, 0.5), "t = 2.5", pos="above", size="scriptsize", color="series2", gap=2)
    right.label((0, 0.36), "t = 1", pos="center", size="scriptsize", color="series1", gap=2)
    right.label((1.7, 0.5), "t = 2.5", pos="above", size="scriptsize", color="series2", gap=2)
    left.caption = r"$g = 0$"
    right.caption = r"$f = 0$"
