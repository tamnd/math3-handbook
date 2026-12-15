"""S9, Chapter 8, fig:sint-rate. The interest for one year on 2000 at 5 %, in a ratio table: 100 % is 2000, so 1 % is
20 and 5 % is 100."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table


@figure("s9-sint-rate", size=(FULL, 1.6), alt="A ratio table with the rows percent and money: 100 over 2000, 1 over 20, 5 over 100, with arrows divide by 100 and times 5.")
def rate(c):
    ratio_table(c, [r"percent", "money"], [(100, 2000), (1, 20), (5, 100)], cell=(1.5, 0.7), name_w=2.2,
                marked=(2,), ops_top=[(0, 1, r"\div 100"), (1, 2, r"\times 5")],
                ops_bottom=[(0, 1, r"\div 100"), (1, 2, r"\times 5")])
