"""N24, Chapter 9, fig:whop-flux. The flux and the boundary value of the mixed problem.

The solution is u = exp(-x) erfc(sqrt(r - x)). The program compares the flux -u_y(x, 0) with a difference quotient of u, and
the boundary value for x < 0 with u.
"""

import math

from mhb.figlib import FULL, figure


def u(x, y):
    r = math.hypot(x, y)
    return math.exp(-x) * math.erfc(math.sqrt(y * y / (r + x) if x > 0 else r - x))


def flux(x):
    return math.sqrt(2 / (math.pi * x)) * math.exp(-x)


def edge(x):
    return math.exp(-x) if x >= 0 else math.exp(-x) * math.erfc(math.sqrt(-2 * x))


for _x in (0.1, 0.7, 2.0):
    assert abs((u(_x, 0) - u(_x, 1e-5)) / 1e-5 - flux(_x)) < 1e-3 and abs(u(-_x, 0) - edge(-_x)) < 1e-12
    assert abs(u(-_x, 1e-5) - u(-_x, 0)) / 1e-5 < 1e-3
assert (edge(0) - edge(-1e-8)) / 1e-8 > 1e3

ALT = ("Two panels over x from minus 3 to 3. Left, the flux is 0 for negative x, is very large just to the right of 0, and "
       "decreases to 0. Right, the boundary value rises from about 0.01 at x = minus 3 more and more steeply to the value 1 at "
       "x = 0, where it has a corner, and then it decreases to 0.05 at x = 3.")
assert abs(edge(-3) - 0.01) < 0.001 and abs(edge(3) - 0.05) < 0.005


@figure("n24-whop-flux", size=(FULL * 0.85, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def panels(left, right):
    left.axes(-3, 3, 0, 3, xlabel="x", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[1, 2, 3], over=0.35)
    a, b = 0.04, 3.0
    while flux(a) > 3:
        a += 1e-4
    left.curve([(a + (b - a) * (i / 120) ** 2, flux(a + (b - a) * (i / 120) ** 2)) for i in range(121)], color="series1")
    left.segment((-3, 0), (0, 0), color="series1", width=1.8)
    left.caption = "the flux"
    right.axes(-3, 3.25, 0, 1.2, xlabel="x", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[0.5, 1], over=0.1)
    right.curve([(-3 * (i / 160) ** 3, edge(-3 * (i / 160) ** 3)) for i in range(160, -1, -1)], color="series1")
    right.curve([(3 * i / 80, edge(3 * i / 80)) for i in range(81)], color="series2")
    right.point((0, 1), color="ink", r=1.8)
    right.caption = "the boundary value"
