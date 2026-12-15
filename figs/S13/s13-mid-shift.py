"""S13, Chapter 3, fig:mid-shift. Add 3 to each value: the dot plot moves 3 to the right, and the mean moves 3 with
it, from 3.6 to 6.6. The median and the mode move by 3 too."""

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot, mean, median, modes, nf
from mid_data import SHIFT, centre_mark


@figure("s13-mid-shift", size=(4.6, 2.2), alt="Two dot plots on scales from 0 to 10. Top: the values 2, 3, 3, 4, 6, with the mean 3.6 marked. Bottom: the values 5, 6, 6, 7, 9, the same picture moved 3 to the right, with the mean 6.6 marked. An arrow labelled plus 3 goes from the first mean to the second.")
def shift(c):
    moved = [v + 3 for v in SHIFT]
    assert mean(moved) == mean(SHIFT) + 3 and median(moved) == median(SHIFT) + 3
    assert modes(moved) == [m + 3 for m in modes(SHIFT)]
    for data, y in ((SHIFT, 1.3), (moved, 0.0)):
        X = axis(c, 0, 10, ux=0.4, at=(0.3, y))
        dotplot(c, data, X, y=y, gap=0.15, r=2.0)
        centre_mark(c, X, mean(data), 0.62, f"mean ${nf(mean(data))}$", pos="right", y=y)
    c.path([(X(mean(SHIFT)), 1.3 - 0.3), (X(mean(moved)), 0.75)], color="ink", width=0.8, arrow="->")
    c.label(((X(mean(SHIFT)) + X(mean(moved))) / 2, 0.92), "+3", pos="above left", size="small", gap=1)
