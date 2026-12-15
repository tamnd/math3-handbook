"""S15, Chapter 12, fig:sys-rectangle (04-sys-symmetric.md).

A rectangle 12 by 5 with the sides labelled x and y and the diagonal 13; x + y = 17 and x^2 + y^2 = 169.
"""
from mhb.figlib import HALF, figure

assert 12 + 5 == 17 and 12 ** 2 + 5 ** 2 == 13 ** 2


@figure("s15-sys-rectangle", size=(HALF, 1.4), alt="A rectangle, long and low, with the bottom side labelled x and the right side labelled y. A diagonal from the lower left corner to the upper right corner is labelled 13.")
def rectangle(c):
    pts = [(0, 0), (12, 0), (12, 5), (0, 5)]
    c.region(pts, color="accent")
    c.polygon(pts, color="ink", width=1.0)
    c.segment((0, 0), (12, 5), color="accent")
    c.right_angle((12, 0), (0, 0), (12, 5))
    c.label((6, 0), "x", pos="below")
    c.label((12, 2.5), "y", pos="right")
    c.label((6, 2.5), "13", pos="above left", color="accent")
