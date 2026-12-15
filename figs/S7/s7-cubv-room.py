"""S7, Chapter 10, fig:cubv-room. A room 4 m long, 3 m wide and 2.5 m high, drawn as a glass box. The floor shows
its 12 squares of 1 square metre. The room holds 4 x 3 x 2.5 = 30 cubic metres of air.

Method: s7_cubv.glass() draws the twelve edges, with the three edges at the back corner dashed; the floor squares
are the page images of the unit squares of the floor. The asserts check the floor area and the volume.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import FRONT, P, THIN, dim, glass, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W, H = 4, 3, 2.5
FLOOR = [P(0, 0, 0), P(L, 0, 0), P(L, W, 0), P(0, W, 0)]
assert L * W == 12 and abs(L * W * H - 30) < 1e-12


@figure("s7-cubv-room", size=(FULL * 0.5, 1.6), alt="A room drawn as a glass box, 4 m long, 3 m wide and 2.5 m high. The floor is split into 12 squares of 1 square metre.")
def cubv_room(c):
    kid(c)
    c.polygon(FLOOR, fill=FRONT, color=None)
    for i in range(1, L):
        c.segment(P(i, 0, 0), P(i, W, 0), width=THIN)
    for j in range(1, W):
        c.segment(P(0, j, 0), P(L, j, 0), width=THIN)
    glass(c, L, W, H)
    dim(c, P(0, 0, 0), P(L, 0, 0), "4 m", "below")
    dim(c, P(0, 0, 0), P(0, 0, H), "2.5 m", "left")
    dim(c, P(L, 0, 0), P(L, W, 0), "3 m", "below right")
