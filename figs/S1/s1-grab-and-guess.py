"""S1, Chapter 1, fig:grab-and-guess. A handful of 9 buttons, and the score card with tally marks (Lan 3, Ben 4).

Method: the buttons are placed on a jittered grid, and the tallies come from tally_strokes; the counts are checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


BUTTONS = 9


SCALE = 1.15  # drawn at print size: see the width in the text


ALT = ("Nine loose buttons, and beside them a score card: 3 tally marks for Lan and 4 tally marks for Ben.")


@figure("s1-grab-and-guess", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    places = scatter(BUTTONS, 0.4, 0.4, 3.6, 2.2, 0.95, seed=3)
    check_count("buttons", len(places), BUTTONS)
    for x, y in places:
        o += button(x, y, 1.45)
    x0, w0, wl, h = 5.2, 4.0, 1.3, 1.4
    o += f"\\fill[white,draw=ink,{LINE},rounded corners=4pt] {pt(x0, 0)} rectangle {pt(x0 + w0, 2 * h)};\n"
    o += (f"\\draw[ink,{THIN}] {pt(x0, h)} -- {pt(x0 + w0, h)};\n"
          f"\\draw[ink,{THIN}] {pt(x0 + wl, 0)} -- {pt(x0 + wl, 2 * h)};\n")
    o += text(x0 + wl / 2, 1.5 * h, "Lan", "\\large", sans=True) + text(x0 + wl / 2, 0.5 * h, "Ben", "\\large", sans=True)
    o += tally(x0 + wl + 0.45, h + 0.3, 3, h=0.8, gap=0.22, width=2.0)
    o += tally(x0 + wl + 0.45, 0.3, 4, h=0.8, gap=0.22, width=2.0)
    return scaled(o, SCALE)
