"""S9, Chapter 8, fig:sint-months. Interest for part of a year: 1200 at 10 % earns 120 in 12 months, so 10 in one
month and 60 in 6 months."""

from mhb.figlib import FULL, figure
from _s9 import double_line


@figure("s9-sint-months", size=(FULL, 1.3), alt="A double number line with 0, 1, 6 and 12 months over the interest 0, 10, 60 and 120.")
def months(c):
    double_line(c, [0, 1, 6, 12], [0, 10, 60, 120], length=9.0, names=("months", "interest"), marked=(2,))
