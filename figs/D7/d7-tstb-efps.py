"""D7, Chapter 1, fig:tstb-efps. The two bounds c/2 and c - 4c^2 for the number of deletions divided by n^2, where
c = m/n^2.

The program checks the crossing point (1/8, 1/16), the values at c = 1/5 and c = 1/4, and the height 1/25 of the
conjecture.
"""

import math

from mhb.figlib import FULL, figure, style

C0, C1 = 1 / 8, 1 / 4


def line(c):
    return c / 2


def curve(c):
    return c - 4 * c * c


assert math.isclose(line(C0), curve(C0)) and math.isclose(line(C0), 1 / 16)
assert math.isclose(curve(1 / 5), 1 / 25) and math.isclose(curve(C1), 0, abs_tol=1e-12)
assert all(line(k / 1000) < curve(k / 1000) for k in range(1, 125))
assert all(curve(k / 1000) < line(k / 1000) for k in range(126, 251))

ALT = ("A plot over c from 0 to one quarter. A line rises from 0, and a parabola rises from 0 and falls to 0 at one "
       "quarter. They cross at c equal to one eighth. The line before the crossing and the parabola after it are "
       "thick. A dotted horizontal line at one twenty-fifth meets the parabola in a dot at c equal to one fifth.")


@figure("d7-tstb-efps", size=(4.5, 2.4), aspect="auto", alt=ALT)
def efps(c):
    c.axes(0, 0.25, 0, 0.1, xlabel="c", ylabel="", xticks=[1 / 8, 1 / 5, 1 / 4],
           xticklabels=[r"\frac{1}{8}", r"\frac{1}{5}", r"\frac{1}{4}"], yticks=[1 / 25, 1 / 16],
           yticklabels=[r"\frac{1}{25}", r"\frac{1}{16}"], over=0.012)
    c.path([(0, 1 / 25), (0.25, 1 / 25)], color="muted", width=style.VECTOR, dash="dotted")
    c.path([(C0, line(C0)), (0.2, line(0.2))], color="series2", width=style.VECTOR)
    c.path([(0, 0), (C0, line(C0))], color="series2", width=2.0)
    c.curve([(C0 * k / 60, curve(C0 * k / 60)) for k in range(61)], color="series1", width=style.VECTOR)
    c.curve([(C0 + (C1 - C0) * k / 80, curve(C0 + (C1 - C0) * k / 80)) for k in range(81)], color="series1", width=2.0)
    c.path([(C0, 0), (C0, line(C0)), (0, line(C0))], color="light", width=style.CTRL, dash="dashed")
    c.path([(0.2, 0), (0.2, 0.04)], color="light", width=style.CTRL, dash="dashed")
    c.label((0.19, line(0.19)), r"\frac{c}{2}", pos="above left", color="series2")
    c.label((0.05, curve(0.05)), "c-4c^2", pos="above left", color="series1")
    c.point((C0, line(C0)), r=2.0)
    c.point((0.2, 1 / 25), r=2.8)
