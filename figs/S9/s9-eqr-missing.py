"""S9, Chapter 2, fig:eqr-missing. Solving the proportion 3 : 5 = x : 40. The ratio table goes from 5 to 40 by
times 8 in the second row, so the first row goes from 3 to 3 x 8 = 24."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

COLS = [(3, 5), (24, 40)]


@figure("s9-eqr-missing", size=(FULL, 1.6), alt="A ratio table with 3 over 5 and a question mark over 40; a hop under the table says times 8 from 5 to 40, and a hop over the table says times 8 from 3 to the question mark.")
def missing(c):
    assert COLS[1][1] == 8 * COLS[0][1] and COLS[1][0] == 8 * COLS[0][0]
    ratio_table(c, ["squash", "water"], COLS, name_w=1.8, cell=(1.6, 0.7), labels=[None, ("?", "40")],
                ops_top=[(0, 1, r"\times 8")], ops_bottom=[(0, 1, r"\times 8")])
