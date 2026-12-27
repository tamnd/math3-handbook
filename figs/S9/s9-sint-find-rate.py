"""S9, Chapter 8, fig:sint-find-rate. Finding the rate: 1500 earns 90 in a year. 1 % of 1500 is 15, and 90 is 6 steps
of 15, so the rate is 6 %."""

from mhb.figlib import FULL, figure
from _s9 import double_line


@figure("s9-sint-find-rate", size=(FULL, 1.3), alt="A double number line with percents 0, 1 and an unknown over the interest 0, 15 and 90; the unknown percent has a question mark.")
def find_rate(c):
    double_line(c, [0, 1, 6], [0, 15, 90], length=8.0, top_end=6, names=(r"\%", "interest"), marked=(2,),
                top_labels=[r"0\,\%", r"1\,\%", "?"], bottom_labels=["0", "15", "90"])
