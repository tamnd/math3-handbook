"""D7, Chapter 10, fig:flga-triangle-density. The region of the pairs (edge density, triangle density) of limits of graphs.

The method: the upper boundary is rho^(3/2). The lower boundary is the formula of prop:flga-unequal-parts on each interval
from 1 - 1/t to 1 - 1/(t+1), computed for t = 1, ..., 39 and closed with the point (1, 1). The parabola is rho (2 rho - 1).
"""

from math import sqrt

from mhb.figlib import figure


def g(rho, t):
    w = sqrt(max(0.0, t * (t - rho * (t + 1))))
    return (t - 1) * (t - 2 * w) * (t + w) ** 2 / (t * (t + 1)) ** 2


def parabola(r):
    return r * (2 * r - 1)


ARCS = []
for t in range(2, 40):
    lo, hi = 1 - 1 / t, 1 - 1 / (t + 1)
    n = 60 if t < 6 else 8
    arc = [(lo + (hi - lo) * i / n, g(lo + (hi - lo) * i / n, t)) for i in range(n + 1)]
    assert abs(arc[0][1] - parabola(lo)) < 1e-9 and abs(arc[-1][1] - parabola(hi)) < 1e-9
    assert all(y > parabola(x) for x, y in arc[1:-1])
    ARCS.append(arc)
LOWER = [(0.0, 0.0)] + [p for arc in ARCS for p in arc] + [(1.0, 1.0)]
UPPER = [(i / 100, (i / 100) ** 1.5) for i in range(101)]
ALT = ("A diagram with the edge density from 0 to 1 on the horizontal axis and the triangle density from 0 to 1 on the "
       "vertical axis. A shaded region lies between an upper curve from (0, 0) to (1, 1) and a lower boundary. The lower boundary is "
       "0 up to one half and then rises in a chain of arcs. A dashed parabola runs below the arcs and touches them at marked "
       "points.")


@figure("d7-flga-triangle-density", size=(4.5, 3.3), aspect="auto", alt=ALT)
def region(c):
    c.polygon(UPPER + LOWER[::-1], fill="accent!12", color="accent!12", width=0.1)
    c.axes(0, 1.04, 0, 1.04, xlabel=r"\rho", ylabel=r"\tau", xticks=[0.5, 2 / 3, 0.75, 1], yticks=[2 / 9, 0.375, 1],
           xticklabels=[r"\tfrac12", r"\tfrac23", r"\tfrac34", "1"], yticklabels=[r"\tfrac29", r"\tfrac38", "1"], over=0.04)
    c.curve(UPPER, color="ink", width=1.1)
    c.curve([(0.5 + i / 200, parabola(0.5 + i / 200)) for i in range(101)], color="ink", width=0.8, dash="dashed")
    c.curve(LOWER, color="accent", width=1.4)
    for t in (2, 3, 4, 5, 6):
        c.point((1 - 1 / t, parabola(1 - 1 / t)), r=2.0, color="accent")
    c.label((0.42, 0.40), r"\tau = \rho^{3/2}", pos="center", size="footnotesize")
    c.label((0.80, 0.16), r"\tau = \rho(2\rho - 1)", pos="center", size="footnotesize")
