"""F10, Chapter 3, fig:shfs-union. A function that lies in the subsheaf A on one part of the line and in B on the
other, so in the join A v B, although it lies in neither.

A(U) holds the continuous f with f >= -1 on U, and B(U) those with f <= 1. The function f(t) = t is in neither A nor B
on the line. The program checks on sample points that f >= -1 on (-1, 5) and f <= 1 on (-5, 1), which are the parts of
the window, and that it fails each bound somewhere on the line. The two open sets (-1, oo) and (-oo, 1) cover the
line.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _gtop import covers

LO, HI = -1.0, 1.0
WIN = 2.6


def f(t):
    return np.asarray(t, dtype=float)


TA = np.linspace(LO, WIN, 401)[1:]
TB = np.linspace(-WIN, HI, 401)[:-1]
assert np.min(f(TA)) >= LO and np.max(f(TB)) <= HI
assert np.min(f(np.linspace(-WIN, WIN, 11))) < LO and np.max(f(np.linspace(-WIN, WIN, 11))) > HI
assert covers([(LO, WIN), (-WIN, HI)], (-WIN, WIN))

ALT = ("Axes with the line f of t equals t. A dashed horizontal line at height minus 1 marks the band f at least "
       "minus 1 of A, and a dashed line at height 1 marks the band f at most 1 of B. Below the axis two bars show "
       "where f lies in each band: from minus 1 to the right for A, and from the left to 1 for B.")


@figure("f10-shfs-union", size=(FULL * 0.7, 2.4), alt=ALT)
def union_fig(c):
    c.view(-WIN - 0.6, WIN + 1.4, -WIN - 1.0, WIN + 0.4)
    c.axes(-WIN, WIN, -WIN, WIN, xticks=(-2, -1, 1, 2), yticks=(-1, 1), xlabel="t", ylabel="", zero="", halo=("y-1", "y1"))
    c.segment((-WIN, LO), (WIN, LO), color="series1", dash="dashed")
    c.segment((-WIN, HI), (WIN, HI), color="series2", dash="dashed")
    c.text((WIN, LO), r"$f \ge -1$", pos="right", color="series1", size="footnotesize")
    c.text((WIN, HI), r"$f \le 1$", pos="right", color="series2", size="footnotesize")
    xs = np.linspace(-WIN, WIN, 3)
    c.curve(np.stack([xs, f(xs)], axis=1), color="ink")
    c.label((WIN, WIN), "f", pos="above left", size="footnotesize")
    ya, yb = -WIN - 0.45, -WIN - 0.8
    c.segment((LO, ya), (WIN, ya), color="series1", width=1.2, arrow="->")
    c.point((LO, ya), color="series1", hollow=True, r=1.6)
    c.text((WIN, ya), "in $A$", pos="right", color="series1", size="footnotesize")
    c.segment((HI, yb), (-WIN, yb), color="series2", width=1.2, arrow="->")
    c.point((HI, yb), color="series2", hollow=True, r=1.6)
    c.text((HI, yb), "in $B$", pos="right", color="series2", size="footnotesize")
