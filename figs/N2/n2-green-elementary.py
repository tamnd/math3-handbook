"""N2, Chapter 13, fig:green-elementary.

The region D between y = x^2 and y = x for 0 <= x <= 1, seen in two ways. (a) Between the graphs of phi_1(x) = x^2
and phi_2(x) = x, cut by vertical strips. (b) Between the graphs of psi_1(y) = y and psi_2(y) = sqrt(y) over the
y-axis, cut by horizontal strips. In both panels the arrows show the counterclockwise boundary.

The method: the program checks that both descriptions give the same set at sample points and the same area 1/6 by
the midpoint rule, and that the boundary, run as drawn, has positive signed area.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

for x in np.linspace(0.01, 0.99, 30):
    for y in np.linspace(0.01, 0.99, 30):
        assert (x * x <= y <= x) == (y <= x <= math.sqrt(y))
N = 4000
A1 = sum((u - u * u) for u in (np.arange(N) + 0.5) / N) / N
A2 = sum((math.sqrt(v) - v) for v in (np.arange(N) + 0.5) / N) / N
assert abs(A1 - 1 / 6) < 1e-6 and abs(A2 - 1 / 6) < 1e-4
T = np.linspace(0, 1, 61)
BOUNDARY = [(t, t * t) for t in T] + [(t, t) for t in T[::-1][1:-1]]
SIGNED = sum(BOUNDARY[k][0] * BOUNDARY[(k + 1) % len(BOUNDARY)][1]
             - BOUNDARY[(k + 1) % len(BOUNDARY)][0] * BOUNDARY[k][1] for k in range(len(BOUNDARY))) / 2
assert SIGNED > 0 and abs(SIGNED - 1 / 6) < 1e-3
ALT = ("Two panels with the same region D between the parabola y = x^2 below and the line y = x above, for x from "
       "0 to 1. On the left, thin vertical segments cut the region, each from the parabola up to the line, and the "
       "curves are labelled phi_1(x) = x^2 and phi_2(x) = x. On the right, thin horizontal segments cut the region, "
       "each from the line on the left to the parabola on the right, and the curves are labelled psi_1(y) = y and "
       "psi_2(y) = square root of y. In both panels arrows show the boundary going right along the parabola and back "
       "down along the line.")


def frame(c):
    c.axes(-0.05, 1.2, -0.05, 1.2, xlabel="x", ylabel="y", xticks=(1,), yticks=(1,))
    c.region(BOUNDARY, color="accent", k=0.9)
    c.curve([(t, t * t) for t in T])
    c.curve([(t, t) for t in T])
    c.arrow((0.55, 0.3025), (0.62, 0.3844), color="accent", width=1.2)
    c.arrow((0.45, 0.45), (0.38, 0.38), color="accent", width=1.2)


@figure("n2-green-elementary", size=(FULL, 2.4), panels=2, alt=ALT)
def elementary(a, b):
    frame(a)
    for x in np.linspace(0.1, 0.9, 9):
        a.segment((x, x * x), (x, x), color="ink", width=0.5)
    a.label((0.28, 0.28), r"\varphi_2(x) = x", pos="above left", size="small")
    a.label((0.75, 0.5625), r"\varphi_1(x) = x^2", pos="below right", size="small")
    a.caption = "vertical strips"
    frame(b)
    for y in np.linspace(0.1, 0.9, 9):
        b.segment((y, y), (math.sqrt(y), y), color="ink", width=0.5)
    b.label((0.28, 0.28), r"\psi_1(y) = y", pos="above left", size="small")
    b.label((0.75, 0.5625), r"\psi_2(y) = \sqrt{y}", pos="below right", size="small")
    b.caption = "horizontal strips"
