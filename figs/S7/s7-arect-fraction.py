"""S7, Chapter 6, fig:arect-fraction. Sides that are fractions of a metre, inside a square metre. (a) A rectangle
1/2 m by 1/3 m is 1 of the 6 equal parts of the square: 1/6 m². (b) A rectangle 3/4 m by 2/3 m covers 6 of the 12
equal parts: 6/12 = 1/2 m².

Method: the square is cut into columns and rows of the given fractions; the asserts count the shaded parts with
Fraction.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, SHADE, dim, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CASES = [(F(1, 2), F(1, 3)), (F(3, 4), F(2, 3))]
assert CASES[0][0] * CASES[0][1] == F(1, 6)
assert CASES[1][0] * CASES[1][1] == F(1, 2) == F(6, 12)


def panel(c, w, h):
    cols, rows = w.denominator, h.denominator
    c.polygon(rect(0, 0, 1, 1), fill=None, width=0.9)
    shaded = 0
    for i in range(cols):
        for j in range(rows):
            x0, y0 = F(i, cols), F(j, rows)
            inside = x0 < w and y0 < h
            shaded += inside
            c.polygon(rect(float(x0), float(y0), 1 / cols, 1 / rows), fill=SHADE if inside else LIGHT, width=0.4)
    c.polygon(rect(0, 0, float(w), float(h)), fill=None, width=1.4)
    c.polygon(rect(0, 0, 1, 1), fill=None, width=0.9)
    assert F(shaded, cols * rows) == w * h
    c.label((float(w) / 2, 0), rf"\frac{{{w.numerator}}}{{{w.denominator}}}\ \text{{m}}", pos="below")
    c.label((0, float(h) / 2), rf"\frac{{{h.numerator}}}{{{h.denominator}}}\ \text{{m}}", pos="left")
    dim(c, (0, 1), (1, 1), "1 m", "above")
    dim(c, (1, 0), (1, 1), "1 m", "right")


@figure("s7-arect-fraction", size=(FULL, 1.6), panels=2, share=True, alt="Two squares of 1 m by 1 m. (a) The square is cut into 2 columns and 3 rows; the rectangle half a metre by a third of a metre in the corner is one of the 6 parts. (b) The square is cut into 4 columns and 3 rows; the rectangle three quarters of a metre by two thirds of a metre covers 6 of the 12 parts.")
def arect_fraction(a, b):
    kid(a)
    kid(b)
    panel(a, *CASES[0])
    a.caption = "1 of 6 parts"
    panel(b, *CASES[1])
    b.caption = "6 of 12 parts"
