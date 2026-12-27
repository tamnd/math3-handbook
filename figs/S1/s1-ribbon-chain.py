"""S1, Chapter 11, fig:ribbon-chain. (a) The dark ribbon is longer than the middle ribbon. (b) The middle ribbon is longer than the light ribbon. (c) So the dark ribbon is longer than the light ribbon.

Method: the ribbons have lengths 6, 4.5 and 3; each panel lines up the left ends of two ribbons, and the code checks the order in each panel.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

LEN = {"dark": 6.0, "mid": 4.5, "light": 3.0}
FILL = {"dark": "accent!75", "mid": "accent!45", "light": "accent!18"}
PAIRS = [("dark", "mid"), ("mid", "light"), ("dark", "light")]


ALT = ("Three pairs of ribbons whose left ends stand on one dashed line. (a) A dark ribbon above a shorter middle "
       "one. (b) The middle ribbon above a shorter light one. (c) The dark ribbon above the light one, which is "
       "much shorter.")


@figure("s1-ribbon-chain", alt=ALT)
def tikz(_canvas) -> str:
    o = ""
    for k, (a, b) in enumerate(PAIRS):
        assert LEN[a] > LEN[b]
        y = -k * 1.25
        o += ribbon(0, y, LEN[a], 0.32, FILL[a]) + ribbon(0, y - 0.45, LEN[b], 0.32, FILL[b])
        o += text(-0.3, y - 0.22, f"({'abc'[k]})", anchor="east")
    o += f"\\draw[muted,{THIN},dash pattern=on 3pt off 2pt] {pt(0, 0.35)} -- {pt(0, -3.1)};\n"
    return scaled(o, SCALE)
