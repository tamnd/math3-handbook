"""S7, Chapter 2, fig:prot-tear. (a) A paper triangle with its three corners shaded: 50, 60 and 70 degrees. (b) The
three corners torn off and put side by side at one point: together they fill a straight angle, 180 degrees.

Method: apex() gives the top corner from the base and the angles 50 and 60 at its ends, so the third angle is 70;
in (b) the corners are sectors from 0 to 50, 50 to 120 and 120 to 180, and asserts check the angles and the sum.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import LIGHT, PALE, SHADE, apex, deg, direction, kid, polar, wedge  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A, B = (0.0, 0.0), (5.0, 0.0)
DA, DB = 50, 60
C = apex(A, B, DA, DB)
DC = 180 - DA - DB
assert abs(direction(A, C) - DA) < 1e-9 and abs(direction(B, C) - (180 - DB)) < 1e-9 and DC == 70
TINTS = {"A": SHADE, "B": LIGHT, "C": PALE}
V, R = (9.2, 0.0), 1.5
PARTS = [("A", 0, DA), ("C", DA, DA + DC), ("B", DA + DC, 180)]
assert PARTS[-1][2] == 180


@figure("s7-prot-tear", size=(FULL, 1.9), alt="A triangle with corners of 50, 60 and 70 degrees, and the three corners torn off and put together on a straight line.")
def prot_tear(c):
    kid(c)
    c.polygon([A, B, C], fill="white", width=1.0)
    r = 0.9
    wedge(c, A, 0, direction(A, C), r, TINTS["A"])
    wedge(c, B, direction(B, C), 180, r, TINTS["B"])
    wedge(c, C, direction(C, A), direction(C, B), r * 0.8, TINTS["C"])
    c.polygon([A, B, C], width=1.0)
    c.label(polar(A, 0.55, DA / 2), deg(DA), pos="center", size="small")
    c.label(polar(B, 0.55, 180 - DB / 2), deg(DB), pos="center", size="small")
    c.label(polar(C, 0.45, 270 - (DA - DB) / 2), deg(DC), pos="center", size="small")
    c.text((2.5, -0.5), "(a) a paper triangle", size="normalsize")
    c.segment((V[0] - 2.2, 0), (V[0] + 2.2, 0), width=0.6, color="muted")
    for name, d0, d1 in PARTS:
        wedge(c, V, d0, d1, R, TINTS[name], color="ink", width=0.8)
        c.label(polar(V, 0.95, (d0 + d1) / 2), deg(d1 - d0), pos="center", size="small")
    c.text((V[0], -0.5), "(b) 50° + 70° + 60° = 180°", size="normalsize")
