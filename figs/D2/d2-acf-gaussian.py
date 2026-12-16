"""D2, Chapter 11, fig:acf-gaussian. The integrand for e^z on the circle |z| = n, and its Gaussian.

The method: the program plots e^(n(cos t - 1)) and the dashed e^(-n t^2/2) for n = 5 and n = 30 and t from -pi to pi.
It checks that the largest gap between the two curves is 0.019 for n = 5 and 0.003 for n = 30, so that the
two curves for n = 30 are hard to tell apart.
"""

import math

from mhb.figlib import WIDE, figure, style

TS = [-math.pi + 2 * math.pi * i / 400 for i in range(401)]


def gap(n):
    return max(abs(math.exp(n * (math.cos(t) - 1)) - math.exp(-n * t * t / 2)) for t in TS)


GAPS = {5: gap(5), 30: gap(30)}
assert round(GAPS[5], 3) == 0.019 and round(GAPS[30], 3) == 0.003

ALT = ("A chart with theta from -pi to pi across and values from 0 to 1 up the side. Two bell shaped curves peak at "
       "1 at theta = 0: a wide one for n = 5 and a narrow one for n = 30, coloured differently. Each has a dashed "
       "Gaussian next to it; for n = 5 the dashed curve is a little narrower in the tails, and for n = 30 the two "
       "curves are on top of each other.")


@figure("d2-acf-gaussian", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def gaussian(c):
    c.axes(-3.3, 3.3, 0, 1.05, xlabel=r"\theta", ylabel="", xticks=[-math.pi, 0, math.pi],
           xticklabels=[r"$-\pi$", "0", r"$\pi$"], yticks=[0, 0.5, 1], origin=(-3.3, 0))
    for n, col in ((5, "series1"), (30, "series2")):
        c.polyline([(t, math.exp(n * (math.cos(t) - 1))) for t in TS], color=col, width=style.CURVE)
        c.polyline([(t, math.exp(-n * t * t / 2)) for t in TS], color=col, width=style.VECTOR, dash="dashed")
    c.label((0.8, math.exp(5 * (math.cos(0.8) - 1))), r"n = 5", pos="right", size="footnotesize", color="series1")
    t = -0.14
    c.arrow((-1.5, 0.8), (t - 0.03, math.exp(30 * (math.cos(t) - 1))), color="series2", width=style.CTRL)
    c.label((-1.5, 0.8), r"n = 30", pos="left", size="footnotesize", color="series2")
