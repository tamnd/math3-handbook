"""S1, Chapter 4, fig:crayons-opening. A box for 10 crayons. 6 crayons are in the box and 4 lie on the table.

Method: the box has 10 slots; the first 6 hold a crayon and the 4 others lie in a row; both counts are checked and they make 10.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

IN, OUT = 6, 4


ALT = ("A box with ten places for crayons. Six places hold a crayon and 4 are empty. Four more crayons lie beside "
       "the box.")


@figure("s1-crayons-opening", alt=ALT)
def tikz(_canvas) -> str:
    o = f"\\fill[accent!15,draw=ink,{LINE},rounded corners=3pt] (0,0) rectangle (6.2,2.0);\n"
    slots = [0.45 + k * 0.59 for k in range(10)]
    for x in slots:
        o += f"\\fill[white,draw=muted,{THIN}] {pt(x - 0.2, 1.65)} rectangle {pt(x + 0.2, 1.95)};\n"
    inside = slots[:IN]
    for x in inside:
        o += crayon(x, 0.35, 2.6, 0.34, 90)
    out = [(7.1, 0.3 + k * 0.55) for k in range(OUT)]
    for x, y in out:
        o += crayon(x, y, 2.6, 0.34, 0)
    check_count("crayons in the box", len(inside), IN)
    check_count("crayons on the table", len(out), OUT)
    check_count("crayons in all", len(inside) + len(out), 10)
    o += f"\\draw[muted,line width=0.6pt] (-0.3,0) -- (10.2,0);\n"
    return scaled(o, SCALE)
