"""S1, Chapter 6, fig:cookies-opening. Lan has 8 cookies on her plate. She gives 3 of them to Ben. How many cookies are left on her plate?

Method: the 8 cookies are placed on Lan's plate, and the last 3 move along an arrow to Ben's plate; the cookies left and the cookies given are counted and checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ALL, GIVE = 8, 3


ALT = ("Lan's plate has 5 cookies and 3 empty dashed places. An arrow leads from it to Ben's plate, where there "
       "are 3 cookies.")


@figure("s1-cookies-opening", alt=ALT)
def tikz(_canvas) -> str:
    o = dish(2.9, 1.1, 2.1, 1.25) + dish(9.0, 1.1, 1.6, 1.0)
    places = [(1.6 + c * 0.88, 0.62 + r * 0.95) for r in range(2) for c in range(4)]
    check_count("cookies at the start", len(places), ALL)
    stay, go = places[:ALL - GIVE], places[ALL - GIVE:]
    for x, y in stay:
        o += cookie(x, y, 1.25)
    for x, y in go:
        o += f"\\draw[muted,{THIN},dash pattern=on 2pt off 1.5pt] {pt(x, y)} circle (0.375);\n"
    ben = [(8.45, 0.75), (9.55, 0.75), (9.0, 1.55)]
    check_count("cookies given to Ben", len(ben), GIVE)
    check_count("cookies left", len(stay), ALL - GIVE)
    for x, y in ben:
        o += cookie(x, y, 1.25)
    o += arrow(5.2, 1.9, 7.4, 1.9, "accent", "1.4pt", 25)
    o += person(-0.3, -0.3, 1.5) + text(-0.3, -0.6, "Lan", sans=True)
    o += person(11.6, -0.3, 1.5, fill="accent!55") + text(11.6, -0.6, "Ben", sans=True)
    return scaled(o, SCALE)
