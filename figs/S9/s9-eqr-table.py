"""S9, Chapter 2, fig:eqr-table. A ratio table for the pancakes of Chapter 1, 2 eggs for every 3 cups of flour. The
hops over the top multiply and divide both rows by one number; the helper checks that every column is in the
ratio 2 : 3."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

COLS = [(1, 1.5), (2, 3), (4, 6), (8, 12), (10, 15)]


@figure("s9-eqr-table", size=(FULL, 1.6), alt="A ratio table of eggs and cups of flour: 1 and 1.5, 2 and 3, 4 and 6, 8 and 12, 10 and 15, with hops: divide by 2, times 2, times 2, and under the table times 5 from 2 eggs to 10 eggs.")
def table(c):
    ratio_table(c, ["eggs", "cups"], COLS, name_w=1.6, cell=(1.3, 0.7), marked=(1,),
                ops_top=[(1, 0, r"\div 2"), (1, 2, r"\times 2"), (2, 3, r"\times 2")],
                ops_bottom=[(1, 4, r"\times 5")])
