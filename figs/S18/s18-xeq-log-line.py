"""S18, Chapter 9, fig:xeq-log-line (05-xeq-inequalities.md).

log2(x - 1) < 3: the domain x > 1 and the condition x < 9 on one number line; both hold on 1 < x < 9.
"""
import math

from mhb.figlib import FULL, figure

assert math.log2(9 - 1) == 3 and all(math.log2(x - 1) < 3 for x in (1.5, 2, 5, 8.9))


@figure("s18-xeq-log-line", size=(FULL * 0.7, 1.3), aspect="auto", alt="A number line from -1 to 11 with three rows above it. Top row: the domain, a ray from a hollow point at 1 to the right. Middle row: the condition, a ray from a hollow point at 9 to the left. Bottom row, on the line: the solution set, the segment between hollow points at 1 and 9.")
def log_line(c):
    c.number_line(-1, 11, step=1, every=2)
    c.path([(1, 2.0), (11.4, 2.0)], color="muted", width=1.6, arrow="->")
    c.point((1, 2.0), color="muted", hollow=True)
    c.text((-1.2, 2.0), r"domain $x > 1$", pos="left", size="footnotesize", color="muted")
    c.path([(9, 1.0), (-1.4, 1.0)], color="series2", width=1.6, arrow="->")
    c.point((9, 1.0), color="series2", hollow=True)
    c.text((-1.2, 1.0), r"$x < 9$", pos="left", size="footnotesize", color="series2")
    c.path([(1, 0), (9, 0)], color="series1", width=2.4)
    c.point((1, 0), color="series1", hollow=True)
    c.point((9, 0), color="series1", hollow=True)
    c.text((-1.2, 0.0), "solutions", pos="left", size="footnotesize", color="series1")
