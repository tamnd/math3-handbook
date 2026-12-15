"""S13, Chapter 4, fig:spr-opening. The delays of two bus lines on 9 days: the same mean and the same median, 6
minutes, but line B is spread out far more than line A."""

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot, mean, median, nf
from mid_data import centre_mark
from spr_data import LINE_A, LINE_B


@figure("s13-spr-opening", size=(FULL, 2.2), alt="Two dot plots on scales from 0 to 10 minutes. Line A: nine dots packed between 5 and 7. Line B: nine dots spread from 1 to 10. A dashed line marks the mean 6 in both plots.")
def opening(c):
    assert mean(LINE_A) == mean(LINE_B) == 6 and median(LINE_A) == median(LINE_B) == 6
    for data, y, name in ((LINE_A, 1.25, "line A"), (LINE_B, 0.0, "line B")):
        X = axis(c, 0, 10, ux=0.4, at=(0.9, y), name="delay in minutes" if y == 0 else None)
        dotplot(c, data, X, y=y, gap=0.15, r=2.0)
        centre_mark(c, X, 6, 0.85, f"mean ${nf(6)}$", pos="right", y=y)
        c.text((0.5, y + 0.1), name, pos="left", size="footnotesize")
