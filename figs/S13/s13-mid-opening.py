"""S13, Chapter 3, fig:mid-opening. The pocket money of 10 pupils in one week: the mode, the median and the mean
are three different numbers, and the one large value pulls the mean to the right."""

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot, mean, median, modes, nf
from mid_data import POCKET, centre_mark


@figure("s13-mid-opening", size=(FULL, 1.75), alt="A dot plot of the pocket money of 10 pupils on a scale from 0 to 120 coins. Nine dots lie between 5 and 25, and one dot stands far to the right at 120. Dashed lines mark the mode at 10, the median at 15 and the mean at 25.")
def opening(c):
    assert modes(POCKET) == [10] and median(POCKET) == 15 and mean(POCKET) == 25
    X = axis(c, 0, 120, ux=0.036, step=5, every=4, name="pocket money in one week")
    dotplot(c, POCKET, X, gap=0.17, r=2.0)
    centre_mark(c, X, 10, 0.8, f"mode ${nf(10)}$", pos="left")
    centre_mark(c, X, 15, 1.08, f"median ${nf(15)}$", pos="left")
    centre_mark(c, X, 25, 1.36, f"mean ${nf(25)}$", pos="right")
