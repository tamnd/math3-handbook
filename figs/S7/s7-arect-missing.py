"""S7, Chapter 6, fig:arect-missing. Find a missing side. (a) A rectangle 6 m long with an area of 24 m²: its width
is 24 / 6 = 4 m. (b) A square with an area of 49 cm²: its side is 7 cm, because 7 x 7 = 49.

Method: the drawn sides are the answers, so the asserts check that length times width gives the area written in
the shape.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_arect import LIGHT, area, dim, kid, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A = rect(0, 0, 6, 4)
B = rect(0, 0, 7, 7)
assert area(A) == 24 and area(B) == 49


@figure("s7-arect-missing", size=(FULL, 1.5), panels=2, ratios=(6, 7), share=True, alt="(a) A rectangle 6 m long with 24 square metres written in it and a question mark for its width. (b) A square with 49 square centimetres written in it and a question mark for its side.")
def arect_missing(a, b):
    kid(a)
    kid(b)
    a.polygon(A, fill=LIGHT, width=0.9)
    a.label((3, 2), r"\text{area } 24\ \text{m}^2", size="footnotesize")
    dim(a, (0, 0), (6, 0), "6 m", "below")
    dim(a, (0, 0), (0, 4), "?", "left")
    a.caption = "a rectangle"
    b.polygon(B, fill=LIGHT, width=0.9)
    b.label((3.5, 3.5), r"\text{area } 49\ \text{cm}^2", size="footnotesize")
    dim(b, (0, 0), (7, 0), "?", "below")
    for p, q in zip(B, B[1:] + B[:1]):
        b.equal_marks(p, q, 1)
    b.right_angle((0, 0), (1, 0), (0, 1), s=5)
    b.caption = "a square"
