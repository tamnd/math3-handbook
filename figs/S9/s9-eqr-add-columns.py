"""S9, Chapter 2, fig:eqr-add-columns. Adding two columns of a ratio table. 4 : 6 and 6 : 9 are both in the ratio
2 : 3, and so is their sum 10 : 15. As bars: 2 groups and 3 groups make 5 groups."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

C1, C2 = (4, 6), (6, 9)
SUM = (C1[0] + C2[0], C1[1] + C2[1])


@figure("s9-eqr-add-columns", size=(FULL, 1.45), alt="A ratio table with the columns 4 and 6, 6 and 9, and their sum 10 and 15; below the table it says that 4 plus 6 is 10 and 6 plus 9 is 15.")
def add_columns(c):
    xs = ratio_table(c, ["eggs", "cups"], [C1, C2, SUM], name_w=1.6, cell=(1.3, 0.7), marked=(2,))
    c.label((xs[1], -0.1), r"4 + 6 = 10 \text{ and } 6 + 9 = 15", pos="below", size="small", color="accent", gap=4)
    assert SUM == (10, 15) and SUM[0] * 3 == SUM[1] * 2
