"""N3, Chapter 3, fig:cmpl-tent-l1.

The continuous ramps f_n of prop:cmpl-l1-incomplete: f_n is 0 on [0, 1/2], rises linearly to 1 on
[1/2, 1/2 + 1/n] and is 1 after that. They are drawn for n = 2, 4 and 16, with the jump function, the indicator of
(1/2, 1], dashed. The area between f_n and f_m is the small triangle between their slopes.

The method: the program checks by a midpoint sum that the L^1 distance of f_n and f_m is |1/n - 1/m| / 2.
"""

from mhb.figlib import FULL, figure


def f(n):
    return lambda x: 0.0 if x <= 0.5 else min(n * (x - 0.5), 1.0)


def d1(g, h, k=200000):
    return sum(abs(g((i + 0.5) / k) - h((i + 0.5) / k)) for i in range(k)) / k


for n, m in ((2, 4), (4, 16), (2, 16)):
    assert abs(d1(f(n), f(m)) - abs(1 / n - 1 / m) / 2) < 1e-6
ALT = ("Axes with x from 0 to 1 and y from 0 to 1. Three ramps start at the point (1/2, 0) and rise in a straight "
       "line to height 1: the gentlest reaches 1 at x = 1, the next at x = 3/4, the steepest at x = 9/16. A dashed "
       "step jumps from 0 to 1 at x = 1/2.")


@figure("n3-cmpl-tent-l1", size=(FULL, 1.9), alt=ALT)
def ramps(c):
    c.view(-0.12, 1.22, -0.2, 1.25)
    c.axes(0, 1.05, 0, 1.08, xticks=(0.5, 1), yticks=(1,), xticklabels=("1/2", "1"), over=0.05)
    c.path([(0, 0), (0.5, 0)], color="ink", width=1.2)
    c.path([(0.5, 1), (1, 1)], color="muted", width=1.0, dash="dashed")
    c.path([(0.5, 0), (0.5, 1)], color="muted", width=0.5, dash="dotted")
    for n, col in ((2, "series1"), (4, "series2"), (16, "series3")):
        c.path([(0.5, 0), (0.5 + 1 / n, 1), (1, 1)], color=col, width=1.1)
    c.label((0.5 + 0.5 * 0.92, 0.92 * 1), "f_2", pos="below right", size="footnotesize", color="series1")
    c.label((0.5 + 0.25 * 0.6, 0.6), "f_4", pos="right", size="footnotesize", color="series2")
    c.label((0.5 + 1 / 16 * 0.8, 0.8), "f_{16}", pos="left", size="footnotesize", color="series3")
