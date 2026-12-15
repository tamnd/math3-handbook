"""S9, Chapter 6, fig:pct-table. The same problem as fig:pct-whole in a ratio table: divide 30 % and 42 by 3 to get
10 % and 14, then multiply by 10 to get 100 % and 140."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table


@figure("s9-pct-table", size=(FULL, 1.5), alt="A ratio table with percent 30, 10, 100 over learners 42, 14, 140, with arrows divide by 3 and times 10.")
def table(c):
    ratio_table(c, [r"percent", "learners"], [(30, 42), (10, 14), (100, 140)], marked=(2,), name_w=2.0,
                ops_top=[(0, 1, r"\div 3"), (1, 2, r"\times 10")])
