"""N9, Chapter 2, fig:pfo-opening. A profile that moves, and its characteristics.

(a) u(x, t) = g(x - t) with g(x) = e^{-2 x^2} at t = 0, 1, 2 (b = 1). (b) The lines x = xi + t in the (x, t) plane.
The program checks u_t + u_x = 0 by central differences, and that the peak at the time t is at x = t.
"""

import math

from mhb.figlib import FULL, figure


def u(x, t):
    return math.exp(-2 * (x - t) ** 2)


H = 1e-5
for x in (-0.7, 0.4, 1.9):
    for t in (0.3, 1.0, 1.7):
        assert abs((u(x, t + H) - u(x, t - H) + u(x + H, t) - u(x - H, t)) / (2 * H)) < 1e-8
for t in (0, 1, 2):
    assert max(range(-200, 401), key=lambda i: u(i / 100, t)) == 100 * t

ALT = ("Two panels. (a) Three copies of the same bell-shaped profile over the x axis, with peaks at x = 0, 1 and 2, "
       "for the times 0, 1 and 2. (b) The plane with a horizontal x axis and a vertical t axis. Parallel lines "
       "rise to the right with slope 1. The line from the origin is thick and passes through (1, 1) and (2, 2).")


@figure("n9-pfo-opening", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(-1.7, 3.7, 0, 1.3, xlabel="x", ylabel="u", xticks=[1, 2], yticks=[], over=0.3)
    for t, col in ((0, "series1"), (1, "series2"), (2, "series3")):
        left.function(lambda x: u(x, t), -1.7, 3.6, n=300, color=col, width=1.1)
        left.label((t, 1), f"t = {t}", pos="above right", size="scriptsize", color=col, gap=3)
    right.axes(-1.7, 3.7, 0, 2.4, xlabel="x", ylabel="t", xticks=[1, 2], yticks=[1, 2], over=0.3)
    for i in range(-7, 8):
        xi = i / 2
        t0 = max(0.0, -1.7 - xi)
        t1 = min(2.3, 3.5 - xi)
        if t1 <= t0:
            continue
        right.segment((xi + t0, t0), (xi + t1, t1), color="ink" if i == 0 else "muted", width=1.6 if i == 0 else 0.5)
    for t in (0, 1, 2):
        right.point((t, t), color=("series1", "series2", "series3")[t], r=1.6)
