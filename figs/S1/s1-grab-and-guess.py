"""Chapter 1 game: a handful of 9 buttons, and the score card with tally marks (Lan 3, Ben 4)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


BUTTONS = 9


def tikz() -> str:
    o = ""
    places = scatter(BUTTONS, 0.3, 0.3, 3.0, 1.8, 0.62, seed=3)
    check_count("buttons", len(places), BUTTONS)
    for x, y in places:
        o += button(x, y, 1.05)
    x0 = 4.4
    o += f"\\fill[white,draw=ink,{LINE},rounded corners=4pt] {pt(x0, 0)} rectangle {pt(x0 + 3.6, 2.4)};\n"
    o += f"\\draw[ink,{THIN}] {pt(x0, 1.2)} -- {pt(x0 + 3.6, 1.2)};\n\\draw[ink,{THIN}] {pt(x0 + 1.2, 0)} -- {pt(x0 + 1.2, 2.4)};\n"
    o += text(x0 + 0.6, 1.8, "Lan", sans=True) + text(x0 + 0.6, 0.6, "Ben", sans=True)
    o += tally(x0 + 1.5, 1.5, 3) + tally(x0 + 1.5, 0.3, 4)
    return o
