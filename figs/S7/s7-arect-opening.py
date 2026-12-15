"""S7, Chapter 6, fig:arect-opening. The opening story: carpet tiles for the floor of a small room. (a) The floor
is 3 m long and 2.5 m wide, and it is covered by square tiles with sides of 50 cm: 6 tiles along and 5 across,
so 30 tiles. (b) Four tiles make a square metre, so one tile is a quarter of a square metre, and the floor is
30 / 4 = 7.5 square metres, the same as 3 x 2.5.

Method: the tiles are the cells of a 0.5 m grid on the floor; the asserts check the count and the area.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, SHADE, dim, kid, rect, squares  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

L, W, T = 3.0, 2.5, 0.5
NX, NY = round(L / T), round(W / T)
assert (NX, NY) == (6, 5) and NX * NY == 30
assert NX * NY * T * T == L * W == 7.5


@figure("s7-arect-opening", size=(FULL, 1.75), panels=2, ratios=(1.4, 1), share=False, alt="(a) The floor plan of a room 3 m long and 2.5 m wide, covered by 6 rows of 5 square carpet tiles, with a door in the bottom wall and one tile shaded. (b) Four carpet tiles of 50 cm put together make a square of 1 m by 1 m.")
def arect_opening(a, b):
    kid(a)
    kid(b)
    squares(a, 0, 0, L, W, step=T, fill=LIGHT)
    a.polygon(rect(0, 0, T, T), fill=SHADE, width=0.6)
    a.segment((2.0, 0), (2.6, 0), color="white", width=3.0)
    a.arc((2.0, 0), 0.6, 0, 90, color="ink", width=0.5, dash="dashed")
    a.text((2.3, -0.12), "door", pos="below", size="small")
    dim(a, (0, W), (L, W), "3 m", "above")
    dim(a, (0, 0), (0, W), "2.5 m", "left")
    a.caption = "the floor of the room"
    squares(b, 0, 0, 1.0, 1.0, step=T, fill=LIGHT)
    b.polygon(rect(0, 0, T, T), fill=SHADE, width=0.6)
    dim(b, (0, 0), (T, 0), "50 cm", "below", size="small")
    dim(b, (0, 1), (1, 1), "1 m", "above")
    dim(b, (1, 0), (1, 1), "1 m", "right")
    b.caption = "four tiles make 1 square metre"
