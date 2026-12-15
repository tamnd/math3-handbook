"""S13, Chapter 4, fig:spr-iqr. The minutes of homework of 12 pupils: the range spans all the data, and the
interquartile range spans the middle half, from the lower to the upper quartile."""

from mhb.figlib import FULL, figure, tint
from _s13 import axis, dotplot, five, nf
from spr_data import HOMEWORK, bracket


@figure("s13-spr-iqr", size=(FULL, 1.75), alt="A dot plot of 12 homework times from 20 to 44 minutes. A shaded band covers the middle half, from the lower quartile 26 to the upper quartile 36. Above the dots, a long arrow spans the range from 20 to 44, labelled range 24, and a shorter arrow spans the band, labelled interquartile range 10.")
def iqr(c):
    lo, q1, md, q3, hi = five(HOMEWORK)
    assert (lo, q1, md, q3, hi) == (20, 26, 30.5, 36, 44)
    X = axis(c, 15, 50, ux=0.13, step=1, every=5, name="minutes of homework")
    c.polygon([(X(q1), 0), (X(q3), 0), (X(q3), 0.42), (X(q1), 0.42)], fill=tint("accent", 0.85), color=None)
    dotplot(c, HOMEWORK, X, gap=0.15, r=2.0)
    bracket(c, X(q1), X(q3), 0.6, f"interquartile range ${nf(q3)} - {nf(q1)} = {nf(q3 - q1)}$")
    bracket(c, X(lo), X(hi), 1.05, f"range ${nf(hi)} - {nf(lo)} = {nf(hi - lo)}$")
