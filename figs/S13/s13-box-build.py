"""S13, Chapter 5, fig:box-build. The books read by 11 pupils in a year: the dot plot, and below it the box plot
drawn from the five-number summary 2, 5, 8, 12, 21."""

from mhb.figlib import FULL, figure
from _s13 import axis, boxplot, dotplot, five
from box_data import BOOKS


@figure("s13-box-build", size=(FULL, 1.95), alt="A dot plot of 11 values from 2 to 21 books. Above it, on the same scale, a box plot: a whisker from 2 to 5, a box from 5 to 12 with a thick line at the median 8, and a whisker from 12 to 21. Labels name the five parts: least value, Q1, median, Q3 and greatest value. Dashed lines join them to the scale.")
def build(c):
    fiv = five(BOOKS)
    assert fiv == (2, 5, 8, 12, 21)
    X = axis(c, 0, 24, ux=0.2, step=1, every=2, at=(0.25, 0.0), name="books read in a year")
    dotplot(c, BOOKS, X, y=0.0, gap=0.15, r=2.0)
    y = 1.1
    boxplot(c, X, fiv, y=y, h=0.36)
    for v, words in zip(fiv, ("least value", "$Q_1$", "median", "$Q_3$", "greatest value")):
        c.text((X(v), y + 0.2), words, pos="above", size="scriptsize", gap=1.5)
    for v in fiv:
        c.path([(X(v), y - 0.24), (X(v), 0.42)], color="muted", width=0.4, dash="dashed")
