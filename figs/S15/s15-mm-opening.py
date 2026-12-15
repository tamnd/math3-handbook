"""S15, Chapter 10, fig:mm-opening (index.md).

A rectangular pen against a long wall (hatched). The fence (accent) makes two sides of width x at right angles to the
wall and one side of length 40 - 2x parallel to it.
"""
from mhb.figlib import WIDE, figure


@figure("s15-mm-opening", size=(WIDE, 1.9), alt="A long wall drawn as a thick line with hatching above it. Below it a rectangle is drawn with three sides of fence: two short sides of width x going down from the wall and one long side of length 40 minus 2x at the bottom.")
def opening(c):
    c.segment((-1, 3), (11, 3), color="ink", width=1.6)
    for k in range(24):
        x = -1 + 0.5 * k
        c.segment((x, 3), (x + 0.4, 3.4), color="muted")
    c.text((5, 3.75), "wall of the barn", pos="center", size="footnotesize")
    c.path([(1, 3), (1, 0), (9, 0), (9, 3)], color="accent", width=1.4)
    c.region([(1, 0), (9, 0), (9, 3), (1, 3)], color="accent")
    c.label((1, 1.5), "x", pos="left")
    c.label((9, 1.5), "x", pos="right")
    c.label((5, 0), "40 - 2x", pos="below")
    c.text((5, 1.5), "pen", pos="center", size="footnotesize")
