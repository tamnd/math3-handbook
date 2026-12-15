"""S9, Chapter 3, fig:urt-to-one. Leo earns 60 for 5 hours of work. A double number line goes back to 1 hour (12) and
then on to 8 hours (96). The pairs are in one ratio, and the pair for 1 hour is marked."""

from mhb.figlib import FULL, figure
from _s9 import double_line

HOURS = [0, 1, 5, 8]
PAY = [0, 12, 60, 96]


@figure("s9-urt-to-one", size=(FULL, 1.2), alt="A double number line of hours and pay with the pairs 0 and 0, 1 and 12, 5 and 60, 8 and 96. The pair 1 and 12 is marked.")
def to_one(c):
    double_line(c, HOURS, PAY, length=9.0, names=("hours", "pay"), marked=(1,), gap=1.2)
    assert PAY[2] // HOURS[2] == PAY[1] and HOURS[3] * PAY[1] == PAY[3]
