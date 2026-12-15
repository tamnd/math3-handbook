"""S17, Chapter 5, fig:fcomp-simplify (03-fcomp-domain.md).

y = (sqrt x)^2 - 4 = x - 4 for x >= 0 (solid half line from (0, -4)); the rest of y = x - 4 dotted.
"""
import math

from mhb.figlib import WIDE, figure

assert all(abs(math.sqrt(x) ** 2 - 4 - (x - 4)) < 1e-12 for x in (0, 1, 2.5, 9))


@figure("s17-fcomp-simplify", size=(WIDE, 2.4), aspect="auto", alt="A solid half line starts at the filled point (0, -4) and rises to the right with slope 1. A dotted line continues it to the left of the y-axis.")
def simplify(a):
    a.axes(-3.5, 6.5, -7.5, 3, xticks=[-2, 2, 4, 6], yticks=[-6, -4, -2, 2])
    a.segment((-3.2, -7.2), (0, -4), color="muted", dash="dotted")
    a.segment((0, -4), (6.3, 2.3), color="ink")
    a.point((0, -4), "(0, -4)", pos="below right", color="ink", size="footnotesize")
