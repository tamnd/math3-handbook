"""S13, Chapter 5, fig:box-outlier. The minutes 12 pupils needed for a puzzle. The fences of the 1.5 x IQR rule
are 1 and 13, so 22 is an outlier: the whisker stops at 10, and 22 is a separate dot."""

from mhb.figlib import FULL, figure
from _s13 import axis, boxplot, five, nf
from box_data import PUZZLE, fences, whiskers


@figure("s13-box-outlier", size=(FULL, 1.5), alt="A box plot on a scale from 0 to 24 minutes. The left whisker runs from 4 to 5.5, the box from 5.5 to 8.5 with the median 7, and the right whisker from 8.5 to 10. Dashed lines mark the lower fence 1 and the upper fence 13. A hollow dot at 22 lies beyond the upper fence.")
def outlier(c):
    assert five(PUZZLE)[1:4] == (5.5, 7, 8.5)
    lo_f, hi_f = fences(PUZZLE)
    assert (lo_f, hi_f) == (1, 13)
    fiv, out = whiskers(PUZZLE)
    assert fiv[0] == 4 and fiv[4] == 10 and out == [22]
    X = axis(c, 0, 24, ux=0.2, step=1, every=2, at=(0.25, 0.0), name="minutes for the puzzle")
    boxplot(c, X, fiv, y=0.55, h=0.36, outliers=out)
    for v, words in ((lo_f, "lower fence"), (hi_f, "upper fence")):
        c.path([(X(v), 0.0), (X(v), 1.05)], color="accent", width=0.7, dash="dashed")
        c.text((X(v), 1.05), f"{words} ${nf(v)}$", pos="above", size="scriptsize", gap=1.5)
    c.text((X(22), 0.75), "outlier", pos="above", size="scriptsize", gap=1.5)
