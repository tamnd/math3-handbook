"""D2, Chapter 11, fig:acf-saddle-bound. The saddle point bound e^r/r^5 for 1/5!, as a function of r.

The method: the program plots log10(e^r/r^5) for r from 1 to 14 and the dashed line log10(1/120). It checks that
the minimum over a fine grid is at r = 5 with the value e^5/5^5 = 0.0475, and that it is 5.70 times 1/120.
"""

import math

from mhb.figlib import WIDE, figure, style


def g(r):
    return math.log10(math.exp(r) / r ** 5)


RS = [1 + 13 * i / 520 for i in range(521)]
RMIN = min(RS, key=g)
assert abs(RMIN - 5) < 0.03
assert round(math.exp(5) / 5 ** 5, 4) == 0.0475 and round(math.exp(5) / 5 ** 5 * 120, 2) == 5.70
TRUE = math.log10(1 / 120)

ALT = ("A chart with r from 1 to 14 across and log base 10 of e to the r over r to the fifth up the side, from -2.5 "
       "to 1. The curve falls from 0.43 at r = 1 to a minimum of -1.32 at r = 5, marked by a coloured point, and "
       "rises again to about 0.35 at r = 14. A dashed horizontal line at -2.08 marks the true value 1/120; the curve "
       "stays above it everywhere.")


@figure("d2-acf-saddle-bound", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def bound(c):
    c.axes(0, 14.5, -2.5, 1, xlabel="r", ylabel=r"\log_{10}(e^r/r^5)", xticks=[1, 5, 10, 14],
           yticks=[-2, -1, 0, 1], origin=(0, -2.5))
    c.polyline([(r, g(r)) for r in RS], color="ink", width=style.CURVE)
    c.segment((0, TRUE), (14.5, TRUE), color="ink", dash="dashed", width=style.CTRL)
    c.label((12, TRUE), r"\log_{10}(1/120)", pos="above", size="footnotesize")
    c.point((5, g(5)), color="series1", r=2.2)
    c.label((5, g(5)), r"r = 5", pos="below", size="footnotesize", color="series1")
