"""S13, Chapter 5, fig:box-same. Two different data sets of 11 values with the same five-number summary 0, 2, 5,
8, 10, and so the same box plot."""

from mhb.figlib import FULL, figure
from _s13 import axis, boxplot, dotplot, five


from box_data import SAME_A, SAME_B


@figure("s13-box-same", size=(FULL, 2.3), alt="Two dot plots on scales from 0 to 10, each with the same box plot to its right side. Data A: one dot at each whole number from 0 to 10. Data B: one dot at 0, four at 2, one at 5, four at 8 and one at 10. Both box plots have whiskers from 0 to 2 and from 8 to 10, a box from 2 to 8 and the median 5.")
def same(c):
    assert five(SAME_A) == five(SAME_B) == (0, 2, 5, 8, 10)
    for data, y, name in ((SAME_A, 1.15, "data A"), (SAME_B, 0.0, "data B")):
        X = axis(c, 0, 10, ux=0.2, step=1, every=2, at=(0.7, y))
        dotplot(c, data, X, y=y, gap=0.15, r=2.0)
        c.text((0.55, y + 0.1), name, pos="left", size="footnotesize")
        Y = axis(c, 0, 10, ux=0.2, step=1, every=2, at=(3.2, y))
        boxplot(c, Y, five(data), y=y + 0.35, h=0.3)
