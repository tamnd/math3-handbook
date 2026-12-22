"""S2, Chapter 10, fig:money-change. Lan pays with a note of 50 for a book of 36. The shopkeeper counts up on a line: 4 from 36 to 40, then 10 from 40 to 50. The change is 4 + 10 = 14.

Method: line_with_ticks() and hop() of the kit, from 30 to 50 with a tick at each one and a number at each ten; the price and the payment marked by dots. The code checks the change 14.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import check, hop, line_with_ticks

SCALE = 0.2


ALT = ("A number line from 30 to past 50 with a tick at each one and the numbers 30, 40 and 50. A dot at 36 is "
       "labelled price 36 and a dot at 50 is labelled paid 50; a hop of 4 goes from 36 to 40, then a hop of 10 from "
       "40 to 50.")


@figure("s2-money-change", size=(WIDE, 1.5), alt=ALT)
def change(c):
    kid(c)
    check("change", (40 - 36) + (50 - 40), 50 - 36)
    X = line_with_ticks(c, 30, 52, SCALE, 1, every=10, arrows="->", labels=False)
    for v in (30, 40, 50):
        c.label((X(v), -0.2), str(v), pos="below", color="muted", gap=1.5)
    hop(c, X(36), X(40), label="4", height=0.45)
    hop(c, X(40), X(50), label="10", height=0.75)
    c.circle((X(36), 0), 0.08, color=None, fill="ink")
    c.label((X(36), -0.3), "price 36", pos="below", math=False, gap=6)
    c.circle((X(50), 0), 0.08, color=None, fill="ink")
    c.label((X(50), -0.3), "paid 50", pos="below", math=False, gap=6)
