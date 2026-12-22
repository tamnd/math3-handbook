"""S2, Chapter 12, fig:pic-uneven. A badly drawn picture graph: 5 apples spread wide and 6 bananas packed close, so the row with more fruit looks shorter.

Method: fruit() of the chapter helper s2graph by hand, with two different steps in the two rows; no grid, so the eye compares lengths only. The code checks that the shorter row has more.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2graph import fruit
from s2kit import check

APPLES, BANANAS = 5, 6


ALT = ("Two rows of fruit with no grid. The apple row has 5 apples spread far apart across the whole width. The "
       "banana row below has 6 bananas packed close together, and it ends well before the apple row.")


@figure("s2-graph-uneven", size=(WIDE, 1.3), alt=ALT)
def uneven(c):
    kid(c)
    wa, wb = (APPLES - 1) * 0.7, (BANANAS - 1) * 0.4
    check("trap", (BANANAS > APPLES, wb < wa), (True, True))
    c.label((1.2, 0.0), "apple", pos="left", math=False)
    c.label((1.2, -0.7), "banana", pos="left", math=False)
    for j in range(APPLES):
        fruit(c, "apple", (1.5 + 0.7 * j, 0.0), s=0.42)
    for j in range(BANANAS):
        fruit(c, "banana", (1.5 + 0.4 * j, -0.7), s=0.36)
