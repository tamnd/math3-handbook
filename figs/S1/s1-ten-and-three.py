"""S1, Chapter 7, fig:ten-and-three. (a) A full ten frame and a frame with 3 counters: ten and three. (b) The cards 10 and 3, and the 3 laid on the 0 to make 13.

Method: (a) two ten frames hold 10 and 3 counters (ten_frame checks them); (b) the card 3 is drawn on the place of the 0 of the card 10, so the digits of 13 come from the two cards.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

TEN, SOME = 10, 3
CELL = 0.6


ALT = ("Left, (a): a full ten frame with the number 10 beside it, and under it a ten frame with 3 counters and the "
       "number 3. Right, (b): a wide card 10, a plus sign and a narrow card 3. An arrow leads down to the two "
       "cards together: the 3 lies on the 0 of the 10, and they show 13.")


@figure("s1-ten-and-three", alt=ALT)
def tikz(_canvas) -> str:
    o = ten_frame(0, 1.6, TEN, 0, CELL) + ten_frame(0, 0, SOME, 0, CELL)
    o += text(3.4, 2.2, "$10$", "\\Large", anchor="west") + text(3.4, 0.6, f"${SOME}$", "\\Large", anchor="west")
    o += text(-0.4, 3.0, "(a)", anchor="east")
    x = 6.4
    o += text(x - 0.4, 3.0, "(b)", anchor="east")
    o += card(x + 0.8, 2.1, "$10$", 1.6, 1.2, "\\huge") + text(x + 2.1, 2.1, "$+$", "\\LARGE")
    o += card(x + 3.0, 2.1, f"${SOME}$", 0.8, 1.2, "\\huge")
    o += arrow(x + 3.0, 1.4, x + 3.0, 0.75, "accent", "1.2pt")
    o += card(x + 2.6, 0.0, "", 1.6, 1.2) + text(x + 2.6 - 0.4, 0.0, "$1$", "\\huge")
    o += card(x + 3.0, 0.0, f"${SOME}$", 0.8, 1.2, "\\huge")
    return scaled(o, SCALE)
