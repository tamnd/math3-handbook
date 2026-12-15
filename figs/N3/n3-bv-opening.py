"""N3, Chapter 12, fig:bv-opening.

The function f(x) = sin(pi x) + x/2 on [0, 3]. It rises on [0, x1] by 1.26 and on [x2, x3] by 2.53, and it falls on
[x1, x2] by 1.53 and on [x3, 3] by 0.76, where x1, x2, x3 are the roots of pi cos(pi x) + 1/2 = 0. The bar on the
right stacks the two rises (3.79) and the two falls (2.29). The total is the variation 6.08, and the rises minus
the falls give f(3) - f(0) = 1.5.

The method: the program finds the turning points from the arccosine, checks the caption values, and checks that the
sum over a fine partition agrees with the total.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return math.sin(math.pi * x) + x / 2


T0 = math.acos(-1 / (2 * math.pi)) / math.pi
X = [0.0, T0, 2 - T0, 2 + T0, 3.0]
STEPS = [f(X[i + 1]) - f(X[i]) for i in range(4)]
RISE = STEPS[0] + STEPS[2]
FALL = -(STEPS[1] + STEPS[3])
assert [round(abs(s), 2) for s in STEPS] == [1.26, 1.53, 2.53, 0.76]
assert round(RISE, 2) == 3.79 and round(FALL, 2) == 2.29 and round(RISE + FALL, 2) == 6.08
assert abs(RISE - FALL - 1.5) < 1e-12
GRID = [3 * i / 30000 for i in range(30001)]
assert abs(sum(abs(f(GRID[i + 1]) - f(GRID[i])) for i in range(30000)) - (RISE + FALL)) < 1e-6
ALT = ("Two panels. Left: a wave that starts at 0, rises to about 1.3, falls to about -0.3, rises to about 2.3 and "
       "falls to 1.5 at x = 3; the rising parts and the falling parts have two different colours. Right: one bar "
       "built from four blocks: two rises of 1.26 and 2.53 and two falls of 1.53 and 0.76, with the total 6.08.")


@figure("n3-bv-opening", size=(FULL * 0.85, 2.3), panels=2, share=False, ratios=(3.2, 1), aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 3.1, -0.5, 2.5, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2])
    for i in range(4):
        col = "series1" if i % 2 == 0 else "series2"
        a.function(f, X[i], X[i + 1], n=120, color=col, width=1.2)
    for x in X[1:4]:
        a.point((x, f(x)), r=1.3)
    a.label((T0 / 2, f(T0 / 2)), r"+1.26", pos="right", size="scriptsize", color="series1")
    a.label((1.0, f(1.0)), r"-1.53", pos="right", size="scriptsize", color="series2")
    a.label((2.0, f(2.0)), r"+2.53", pos="right", size="scriptsize", color="series1")
    a.label((2.78, f(2.78)), r"-0.76", pos="above right", size="scriptsize", color="series2")
    b.view(-0.6, 1.9, -0.3, 6.6)
    y = 0.0
    for s, col in [(STEPS[0], "series1"), (STEPS[2], "series1"), (-STEPS[1], "series2"), (-STEPS[3], "series2")]:
        b.region([(0, y), (0.8, y), (0.8, y + s), (0, y + s)], color=col, edge="ink", width=0.4)
        b.label((0.8, y + s / 2), f"{s:.2f}", pos="right", size="scriptsize")
        y += s
    b.label((0.4, y), r"V = 6.08", pos="above", size="scriptsize")
