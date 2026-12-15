"""S13, Chapter 1, fig:ask-vary. Two questions put to the same 20 pupils: (a) the days in a week, where every
answer is 7; (b) the minutes of reading yesterday, where the answers vary."""

from mhb.figlib import FULL, figure
from _s13 import axis, dotplot

DAYS = [7] * 20
READ = [0, 0, 5, 10, 10, 15, 15, 15, 20, 20, 20, 20, 25, 30, 30, 40, 45, 60, 60, 90]


@figure("s13-ask-vary", size=(FULL, 2.4), alt="Two dot plots of the answers of 20 pupils. (a) How many days are there in a week? All 20 dots stand in one column at 7. (b) How many minutes did you read yesterday? The dots spread from 0 to 90, with the most at 20.")
def vary(c):
    assert len(DAYS) == len(READ) == 20
    X = axis(c, 4, 10, ux=0.33, name="days in a week")
    dotplot(c, DAYS, X, gap=0.085, r=1.5)
    c.text((X(7), -0.85), "(a) one answer", pos="center", size="footnotesize")
    Y = axis(c, 0, 90, ux=0.033, step=10, every=1, at=(2.6, 0), name="minutes of reading")
    dotplot(c, READ, Y, gap=0.13, r=1.5)
    c.text((Y(45), -0.85), "(b) many answers", pos="center", size="footnotesize")
