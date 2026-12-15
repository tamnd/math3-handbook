"""S15, Chapter 11, fig:vieta-square-sum (03-vieta-symmetric.md).

A square of side r + s (drawn with r = 3, s = 2) split into the squares r^2 and s^2 and two rectangles rs:
(r + s)^2 = r^2 + s^2 + 2rs.
"""
from mhb.figlib import HALF, figure

R, S = 3.0, 2.0


@figure("s15-vieta-square-sum", size=(HALF, 2.2), alt="A square divided into four parts: a large square r squared at the bottom left, a small square s squared at the top right, and two rectangles r s at the top left and bottom right. The sides are marked r and s.")
def square_sum(c):
    c.region([(0, 0), (R, 0), (R, R), (0, R)], color="accent")
    c.region([(R, R), (R + S, R), (R + S, R + S), (R, R + S)], color="accent")
    c.region([(R, 0), (R + S, 0), (R + S, R), (R, R)], color="ink")
    c.region([(0, R), (R, R), (R, R + S), (0, R + S)], color="ink")
    c.polygon([(0, 0), (R + S, 0), (R + S, R + S), (0, R + S)], color="ink", width=1.2)
    c.segment((R, 0), (R, R + S), color="ink")
    c.segment((0, R), (R + S, R), color="ink")
    c.label((R / 2, R / 2), "r^2", pos="center")
    c.label((R + S / 2, R + S / 2), "s^2", pos="center")
    c.label((R + S / 2, R / 2), "rs", pos="center")
    c.label((R / 2, R + S / 2), "rs", pos="center")
    c.brace((R, 0), (0, 0), "r", size="footnotesize")
    c.brace((R + S, 0), (R, 0), "s", size="footnotesize")
    c.brace((0, 0), (0, R), "r", size="footnotesize")
    c.brace((0, R), (0, R + S), "s", size="footnotesize")
