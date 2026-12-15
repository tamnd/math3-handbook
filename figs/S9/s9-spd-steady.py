"""S9, Chapter 4, fig:spd-steady. A car at a steady speed of 60 km/h as a double number line: 1, 2 and 3 hours over
60, 120 and 180 km. The pairs are in one ratio (the helper asserts it); the pair of 1 hour is marked."""

from mhb.figlib import FULL, figure
from _s9 import double_line

HOURS = [0, 1, 2, 3]
SPEED = 60


@figure("s9-spd-steady", size=(FULL, 1.25), alt="A double number line with time 0, 1, 2, 3 hours on top and distance 0, 60, 120, 180 km below; the pair 1 hour and 60 km is marked.")
def steady(c):
    km = [SPEED * h for h in HOURS]
    assert km == [0, 60, 120, 180]
    double_line(c, HOURS, km, length=8.0, names=("time (h)", "distance (km)"), marked=(1,), link_all=True)
