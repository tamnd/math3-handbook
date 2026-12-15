"""S13, Chapter 3, fig:mid-outlier. Minh's walking times on 9 days. When the last time, 10, becomes 46, the mean
moves from 8 to 12, and the median stays at 8."""

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot, mean, median, nf
from mid_data import WALK, WALK_BAD, centre_mark


@figure("s13-mid-outlier", size=(FULL, 2.3), alt="Two dot plots on scales from 0 to 50 minutes. Top: nine times from 6 to 10, with the mean and the median both at 8. Bottom: the same times, but the 10 is now 46, far to the right. The median is still at 8, and the mean has moved to 12.")
def outlier(c):
    assert mean(WALK) == 8 and median(WALK) == 8
    assert mean(WALK_BAD) == 12 and median(WALK_BAD) == 8
    for data, y, name in ((WALK, 1.35, None), (WALK_BAD, 0.0, "minutes")):
        X = axis(c, 0, 50, ux=0.09, step=1, every=5, at=(0.2, y), name=name)
        dotplot(c, data, X, y=y, gap=0.14, r=1.8)
        if mean(data) == median(data):
            centre_mark(c, X, 8, 0.75, f"mean $=$ median $= {nf(8)}$", pos="right", y=y)
        else:
            centre_mark(c, X, median(data), 0.75, f"median ${nf(median(data))}$", pos="left", y=y)
            centre_mark(c, X, mean(data), 0.75, f"mean ${nf(mean(data))}$", pos="right", y=y)
