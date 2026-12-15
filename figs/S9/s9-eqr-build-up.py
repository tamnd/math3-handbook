"""S9, Chapter 2, fig:eqr-build-up. The build-up method for a missing value: 4 pens cost 10 coins, so 14 pens cost?
The table goes 4 -> 8 (times 2) and 4 -> 2 (divide by 2), then 14 = 8 + 4 + 2 pens, so the cost is 20 + 10 + 5."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

COLS = [(4, 10), (8, 20), (2, 5), (14, 35)]


@figure("s9-eqr-build-up", size=(FULL, 1.6), alt="A ratio table of pens and coins: 4 and 10, 8 and 20, 2 and 5, then 14 and a box with a question mark. 14 pens is 8 plus 4 plus 2 pens.")
def build_up(c):
    assert COLS[3][0] == COLS[1][0] + COLS[0][0] + COLS[2][0]
    assert COLS[3][1] == COLS[1][1] + COLS[0][1] + COLS[2][1]
    xs = ratio_table(c, ["pens", "coins"], COLS, name_w=1.6, cell=(1.3, 0.7), marked=(3,),
                     labels=[None, None, None, ("14", "?")],
                     ops_top=[(0, 1, r"\times 2"), (1, 2, r"\div 4")])
    c.label((xs[3], -0.1), "8 + 4 + 2", pos="below", size="small", color="accent")
