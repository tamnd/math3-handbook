"""S4, Chapter 11, fig:s4-est4-opening. The opening story: the school hall has 38 rows of 24 seats. Ben works out
38 x 24 on paper and gets 912. Lan uses a calculator, and it shows 9120. Who is right?

Method: the seats are drawn as a block of 24 small squares across and 38 down; the code checks 38 x 24 = 912 and
that 9120 is ten times too big.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import FILL, calculator, card, child  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

ROWS, COLS = 38, 24
assert ROWS * COLS == 912 and 10 * 912 == 9120
S = 0.06


@figure("s4-est4-opening", size=(FULL, 2.7), alt="The seats of a school hall drawn as a block of 24 small squares across and 38 down. Ben stands on the left with a card that says 912. Lan stands on the right with a calculator that shows 9120.")
def opening(c):
    kid(c)
    child(c, 0.0, 0.0, "Ben")
    card(c, -0.55, 2.15, "912", w=1.1, h=0.45)
    x0 = 1.1
    for i in range(ROWS):
        for j in range(COLS):
            x, y = x0 + j * S, i * S
            c.polygon([(x, y), (x + S * 0.8, y), (x + S * 0.8, y + S * 0.8), (x, y + S * 0.8)], color=None,
                      fill=FILL)
    c.label((x0 + COLS * S / 2, ROWS * S), "24 seats in a row", pos="above", size="small", gap=1.5, math=False)
    c.label((x0 + COLS * S, ROWS * S / 2), "38 rows", pos="right", size="small", gap=2, math=False)
    child(c, x0 + COLS * S + 1.9, 0.0, "Lan")
    calculator(c, x0 + COLS * S + 2.45, 0.3, "9120")
