"""N9, Chapter 5, fig:pht-opening. The heat kernel in one space dimension at the times 1/16, 1/4, 1 and 4.

The program checks that the area under each curve is 1 up to 1e-9, and that the height is halved from one curve to the
next.
"""

import math

from mhb.figlib import WIDE, figure

TIMES = (1 / 16, 1 / 4, 1, 4)
NAMES = (r"t = \frac{1}{16}", r"t = \frac14", "t = 1", "t = 4")


def kernel(t):
    return lambda x: math.exp(-x * x / (4 * t)) / math.sqrt(4 * math.pi * t)


for t in TIMES:
    h = math.sqrt(t) / 50
    assert abs(h * sum(kernel(t)(j * h) for j in range(-1000, 1001)) - 1) < 1e-9
for s, t in zip(TIMES, TIMES[1:]):
    assert abs(kernel(t)(0) / kernel(s)(0) - 0.5) < 1e-12

ALT = ("Four bell curves with the same center 0 and the same area. The curve for t = 1/16 is narrow and has the height "
       "1.13. The curves for t = 1/4, 1 and 4 have half the height and double the width of the one before.")


@figure("n9-pht-opening", size=(WIDE * 0.95, 2.4), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-6, 6, 0, 1.2, xlabel="x", ylabel="", xticks=[-4, -2, 2, 4], yticks=[0.5, 1], over=0.08,
           bare=("y0.5", "y1"))
    for t, name, col, at in zip(TIMES, NAMES, ("series2", "ink", "series1", "series3"), (0.42, 0.95, 1.8, 3.9)):
        c.function(kernel(t), -6, 6, n=500, color=col, width=1.0)
        c.label((at, kernel(t)(at)), name, pos="above right", size="footnotesize", color=col, gap=3)
    c.label((0, 1), "1", pos="left", size="footnotesize", gap=8, halo=True)
