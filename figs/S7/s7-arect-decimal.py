"""S7, Chapter 6, fig:arect-decimal. Length times width. (a) A rectangle 5 cm by 3 cm: 3 rows of 5 squares, 15 cm².
(b) A rectangle 4 cm by 2.5 cm: 2 rows of 4 whole squares and a row of 4 half squares, 8 + 2 = 10 cm², the same as
4 x 2.5. (c) A square centimetre cut into 10 rows of 10 square millimetres: 1 cm² = 100 mm².

Method: the counts come from the grid; the asserts check them against length times width.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, SHADE, dim, kid, rect, squares  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert 3 * 5 == 15
assert 2 * 4 + 4 * 0.5 == 4 * 2.5 == 10
assert 10 * 10 == 100


@figure("s7-arect-decimal", size=(FULL, 1.55), panels=3, ratios=(5, 4, 3.2), share=False, alt="(a) A rectangle 5 cm long and 3 cm wide cut into 15 square centimetres. (b) A rectangle 4 cm long and 2.5 cm wide: two rows of 4 squares and a top row of 4 half squares, which are shaded darker. (c) One square centimetre, cut into 10 rows of 10 square millimetres, with one of them shaded.")
def arect_decimal(a, b, c):
    for k in (a, b, c):
        kid(k)
    squares(a, 0, 0, 5, 3, fill=LIGHT)
    dim(a, (0, 0), (5, 0), "5 cm", "below")
    dim(a, (0, 0), (0, 3), "3 cm", "left")
    a.caption = "15 squares"
    squares(b, 0, 0, 4, 2, fill=LIGHT)
    b.polygon(rect(0, 2, 4, 0.5), fill=SHADE, width=0.9)
    for x in (1, 2, 3):
        b.segment((x, 2), (x, 2.5), width=0.35)
    dim(b, (0, 0), (4, 0), "4 cm", "below")
    dim(b, (0, 0), (0, 2.5), "2.5 cm", "left")
    b.caption = "8 squares and 4 halves"
    squares(c, 0, 0, 1, 1, step=0.1, fill=LIGHT)
    c.polygon(rect(0.9, 0.9, 0.1, 0.1), fill=SHADE, width=0.4)
    dim(c, (0, 0), (1, 0), "1 cm = 10 mm", "below")
    dim(c, (0, 0), (0, 1), "1 cm", "left")
    c.arrow((1.3, 1.2), (0.97, 0.97), width=0.5)
    c.text((1.3, 1.2), "1 mm²", pos="right", size="small")
    c.caption = "100 square millimetres"
