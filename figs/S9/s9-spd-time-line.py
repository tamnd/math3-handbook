"""S9, Chapter 4, fig:spd-time-line. Minutes and hours as a double number line: 60 minutes are 1 hour, so 20 minutes
are 1/3 of an hour, 30 minutes are 0.5 hours and 90 minutes are 1.5 hours. The helper asserts the ratio 60 : 1."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure
from _s9 import double_line

MINUTES = [0, 20, 30, 40, 60, 90]


@figure("s9-spd-time-line", size=(FULL, 1.3), alt="A double number line with minutes 0, 20, 30, 40, 60, 90 on top and hours 0, one third, 0.5, two thirds, 1, 1.5 below; 20 minutes and one third of an hour are marked.")
def time_line(c):
    hours = [F(m, 60) for m in MINUTES]
    assert hours[1] == F(1, 3) and hours[-1] == F(3, 2)
    double_line(c, MINUTES, hours, length=8.4, names=("minutes", "hours"), marked=(1,), link_all=True)
