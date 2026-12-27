"""S15, Chapter 10, fig:mm-distance (05-mm-interval.md).

The line y = 10 - 2x, the origin O, and segments from O to the points of the line at x = 1, 4 and 6. The segment to
(4, 2) is the shortest, with length 2 sqrt 5, and it meets the line at a right angle.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

line = lambda x: 10 - 2 * x
assert (4 * 1 + 2 * (-2)) == 0  # OP = (4, 2) is at right angles to the direction (1, -2) of the line


@figure("s15-mm-distance", size=(WIDE, 2.6), alt="A falling straight line. From the origin, three segments go to points of the line. The middle one, to the point (4, 2), is the shortest and meets the line at a right angle.")
def distance(c):
    c.axes(-0.8, 6.8, -2.8, 9.5, xticks=[2, 4, 6], yticks=[2, 4, 6, 8], grid=True, zero="", halo=True)
    c.function(line, 0.3, 6.35, color="ink")
    for x in (1, 6):
        c.segment((0, 0), (x, line(x)), color="muted", dash="dashed")
        c.point((x, line(x)), color="ink")
    c.segment((0, 0), (4, 2), color="accent", width=1.3)
    c.right_angle((4, 2), (0, 0), (5, 0), color="accent")
    c.point((4, 2), "(4, 2)", pos="right", color="accent")
    c.label((2, 1), r"2\sqrt5", pos="above left", size="footnotesize", color="accent")
    c.label((3.2, 5.6), "y = 10 - 2x", pos="right", size="footnotesize")
    c.label((0, 0), "O", pos="above left")
