"""S7, Chapter 6, fig:arect-square-metre. Why 1 m² is 10 000 cm². A square metre has sides of 100 cm. It is cut
into 10 rows of 10 blocks of 10 cm by 10 cm; the block in the corner is cut again into 10 rows of 10 square
centimetres. So each block is 100 cm², and the square metre is 100 blocks, 100 x 100 = 10 000 cm².

Method: the grid steps are 10 cm and 1 cm on a square of side 100 (in cm); the asserts check the counts.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, SHADE, dim, kid, rect, squares  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

S, B = 100, 10
assert (S // B) ** 2 == 100 and B * B == 100 and S * S == 10_000 == 100 * 100


@figure("s7-arect-square-metre", size=(WIDE, 2.1), alt="A square with sides of 1 m, or 100 cm, cut into 10 rows of 10 blocks. Each block is 10 cm by 10 cm. The block in the lower left corner is shaded and cut into 10 rows of 10 square centimetres.")
def arect_square_metre(c):
    kid(c)
    squares(c, 0, 0, S, S, step=B, fill=LIGHT)
    squares(c, 0, 0, B, B, step=1, fill=SHADE, width=0.6)
    dim(c, (0, S), (S, S), "1 m = 100 cm", "above")
    dim(c, (S, 0), (S, S), "1 m = 100 cm", "right")
    c.arrow((-14, -10), (3, 3), width=0.5)
    c.text((-14, -10), "10 cm by 10 cm = 100 cm²", pos="below left")
