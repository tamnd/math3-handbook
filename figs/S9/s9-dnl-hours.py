"""S9, Chapter 5, fig:dnl-hours. Hours and minutes: 1 h for every 60 min. The ticks show 0.25 h = 15 min, 0.4 h = 24
min, 1 h = 60 min and 2.4 h = 144 min, so a time of 2.4 hours is 2 hours and 24 minutes, not 2 hours and 40 minutes."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import double_line

F = Fraction
H = [0, F(1, 4), F(2, 5), 1, 2, F(12, 5)]
MIN = [0, 15, 24, 60, 120, 144]


@figure("s9-dnl-hours", size=(FULL, 1.25), alt="A double number line with hours 0, 0.25, 0.4, 1, 2 and 2.4 on top and minutes 0, 15, 24, 60, 120 and 144 below.")
def hours(c):
    double_line(c, H, MIN, length=9.5, names=("h", "min"), marked=(5,), size="small")
    assert all(h * 60 == m for h, m in zip(H, MIN))
