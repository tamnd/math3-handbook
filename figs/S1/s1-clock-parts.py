"""S1, Chapter 11, fig:clock-parts. A clock at 3 o'clock. The short hand is the hour hand. The long hand is the minute hand.

Method: the clock is drawn by the kit at 3:00; a key beside it repeats each hand with the same color and width as on the clock, and gives its name.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

R = 2.2


ALT = ("A clock with the short thick hand on 3 and the long thin hand on 12. A key beside it names the short thick "
       "hand the hour hand and the long thin hand the minute hand.")


@figure("s1-clock-parts", alt=ALT)
def tikz(_canvas) -> str:
    o = clock(0, 0, 3, 0, r=R, size="\\Large")
    # a key beside the clock: each hand is drawn again, with its name
    o += f"\\draw[ink,line width=2.6pt,line cap=round] {pt(3.2, 0.6)} -- {pt(4.2, 0.6)};\n"
    o += text(4.5, 0.6, "hour hand", "\\large", anchor="west", sans=True)
    o += f"\\draw[accent,line width=1.5pt,line cap=round] {pt(3.2, -0.5)} -- {pt(4.8, -0.5)};\n"
    o += text(5.1, -0.5, "minute hand", "\\large", anchor="west", sans=True)
    return scaled(o, SCALE)
