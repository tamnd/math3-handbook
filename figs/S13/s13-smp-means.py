"""S13, Chapter 6, fig:smp-means. The means of 30 random samples of 4 pupils and of 30 random samples of 16 pupils
from the 60 reading times, each rounded to the nearest 5 minutes. The means of the larger samples lie closer
to the mean of all 60 pupils, 70 minutes."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot, mean, nf
from mid_data import centre_mark
from smp_data import READ, sample_means


def r5(v):
    return 5 * round(Fraction(v) / 5)


@figure("s13-smp-means", size=(FULL, 2.5), alt="Two dot plots on scales from 0 to 160 minutes. Top: 30 dots for the means of samples of 4 pupils, spread from 30 to 145. Bottom: 30 dots for the means of samples of 16 pupils, packed between 50 and 85. A dashed line marks the mean of all 60 pupils, 70, in both plots.")
def means(c):
    small = [r5(m) for m in sample_means(READ, 4, 30, 7)]
    big = [r5(m) for m in sample_means(READ, 16, 30, 7)]
    assert (min(small), max(small), min(big), max(big)) == (30, 145, 50, 85)
    for data, y, name, words in ((small, 1.3, None, "samples of 4"), (big, 0.0, "mean of the sample in minutes",
                                                                     "samples of 16")):
        X = axis(c, 0, 160, ux=0.028, step=5, every=4, at=(0.7, y), name=name)
        dotplot(c, data, X, y=y, gap=0.1, r=1.6)
        centre_mark(c, X, mean(READ), 0.95, f"${nf(mean(READ))}$" if y == 0 else "mean of all 60", pos="right", y=y)
        c.text((0.6, y + 0.1), words, pos="left", size="scriptsize")
