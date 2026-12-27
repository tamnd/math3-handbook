"""S1, Chapter 6, fig:bowling. The game Bowling: 10 pins. The ball knocked down 4 pins, and 6 pins still stand.

Method: the 10 places are in rows of 4, 3, 2 and 1, from the back; the first 6 places hold a standing pin, a dotted ring marks each of the 4 other places, and those 4 pins lie on the floor; both counts are checked and make 10.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

ALL, DOWN = 10, 4
P, ROW, S = 1.3, 0.9, 1.5


ALT = ("A bowling lane. Six pins stand, 4 in the back row and 2 in the next row. Four dotted rings mark empty "
       "places, and 4 pins lie on the floor beside the ball.")


@figure("s1-bowling", alt=ALT)
def tikz(_canvas) -> str:
    places = []
    for r, n in enumerate((4, 3, 2, 1)):
        for c in range(n):
            places.append((c * P + r * P / 2, 2.7 - r * ROW))
    check_count("places for pins", len(places), ALL)
    stand, empty = places[:ALL - DOWN], places[ALL - DOWN:]
    check_count("pins that stand", len(stand), ALL - DOWN)
    o = f"\\fill[accent!8] (-0.9,-0.7) rectangle (10.6,4.6);\n"
    for x, y in empty:
        o += f"\\draw[muted,{THIN},dash pattern=on 1.5pt off 1.5pt] {pt(x, y)} ellipse (0.32 and 0.13);\n"
    for x, y in stand:
        o += pin(x, y, S)
    lying = [(5.6, 0.0, 85), (7.1, 0.4, -80), (6.3, 2.0, 95), (8.4, 2.4, -100)]
    check_count("pins that lie down", len(lying), DOWN)
    check_count("pins in all", len(stand) + len(lying), ALL)
    for x, y, a in lying:
        o += pin(x, y, S, a)
    o += f"\\fill[accent!80,draw=ink,{LINE}] (9.8,0.6) circle (0.7);\n"
    for dx, dy in ((-0.18, 0.25), (0.12, 0.3), (0.0, 0.02)):
        o += f"\\fill[ink] {pt(9.8 + dx, 0.6 + dy)} circle (0.07);\n"
    return scaled(o, SCALE)
