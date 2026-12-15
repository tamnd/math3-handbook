"""S9, Chapter 6, fig:pct-whole. The whole from a part: 30 % of the learners of a school walk, and they are 42. On
the bar, 30 % is over 42, so 10 % is over 14 and 100 % is over 140."""

from mhb.figlib import FULL, figure
from _s9 import percent_bar


@figure("s9-pct-whole", size=(FULL, 1.0), alt="A bar with 30 percent shaded over 42, a tick at 10 percent over 14, and an unknown under 100 percent.")
def whole(c):
    percent_bar(c, 140, 30, marks=(10, 30), length=10.0, labels={100: "?", 10: "14"})
