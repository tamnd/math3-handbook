"""S7, Chapter 2, fig:prot-full-turn. (a) A full turn cut into 360 equal parts, drawn with a tick at each 10 degrees
and the numbers 0, 90, 180 and 270 at the quarter marks. (b) A quarter turn is 90 degrees, a half turn 180 degrees,
three quarters of a turn 270 degrees and a full turn 360 degrees, shown as shaded parts of four small circles.

Method: the ticks are at the multiples of 10 from 0 to 350; each small circle shades the part from 0 to the angle
of its turn, and an assert checks that each turn is its fraction of 360.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import LIGHT, SHADE, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

O, R = (0.0, 0.0), 1.6
TURNS = [("quarter turn", 1, 4), ("half turn", 1, 2), ("three quarters", 3, 4), ("full turn", 1, 1)]
DEGS = [360 * a // b for _, a, b in TURNS]
assert DEGS == [90, 180, 270, 360]


@figure("s7-prot-full-turn", size=(FULL, 2.0), alt="A circle with a tick at each 10 degrees and the numbers 0, 90, 180 and 270, and four small circles shaded for 90, 180, 270 and 360 degrees.")
def prot_full_turn(c):
    kid(c)
    c.circle(O, R, fill=LIGHT, width=0.8)
    for d in range(0, 360, 10):
        t = 0.3 if d % 90 == 0 else 0.15
        c.segment(polar(O, R, d), polar(O, R - t, d), width=0.4)
    for d in (0, 90, 180, 270):
        c.text(polar(O, R + 0.35, d), str(d), size="small")
    c.point(O, r=1.5)
    c.text((0, -2.45), "(a) 360 parts", size="normalsize")
    for i, ((name, _, _), deg) in enumerate(zip(TURNS, DEGS)):
        cc = (3.4 + 2.35 * i, 0.0)
        r = 0.85
        c.circle(cc, r, width=0.6)
        pts = [cc] + [polar(cc, r, t) for t in range(0, deg + 1, 5)]
        c.polygon(pts, fill=SHADE, color="ink", width=0.6)
        c.text((cc[0], -1.25), name, size="small")
        c.text((cc[0], -1.7), f"{deg}°", size="normalsize")
    c.text((3.4 + 2.35 * 1.5, -2.45), "(b) turns in degrees", size="normalsize")
