"""S7, Chapter 9, fig:disc-bounds. A circle of radius 5 cm between two squares. (a) The square inside the circle,
with its corners on the circle, is made of 4 triangles of 5 x 5 / 2, so its area is 2 x 5 x 5 = 50 square
centimetres. (b) The square round the circle is 10 cm by 10 cm, so its area is 4 x 5 x 5 = 100 square centimetres.

Method: centre (0, 0); the inner square has corners (5, 0), (0, 5), (-5, 0), (0, -5); the outer square has corners
(+-5, +-5). The asserts check the corners lie on the circle, and the two areas with the shoelace rule.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, PALE, kid, shoelace  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R = 5
INNER = [(R, 0), (0, R), (-R, 0), (0, -R)]
OUTER = [(R, R), (-R, R), (-R, -R), (R, -R)]
assert all(abs(math.hypot(*p) - R) < 1e-12 for p in INNER)
assert shoelace(INNER) == 2 * R * R == 50 and shoelace(OUTER) == 4 * R * R == 100


@figure("s7-disc-bounds", size=(WIDE, 1.9), panels=2, share=True, alt="(a) A circle of radius 5 cm with a square inside it. The corners of the square lie on the circle, and two dashed lines cut the square into 4 triangles. (b) The same circle inside a square of 10 cm by 10 cm.")
def disc_bounds(a, b):
    kid(a)
    kid(b)
    a.circle((0, 0), R, fill=PALE, width=0.9)
    a.polygon(INNER, fill=LIGHT, width=0.9)
    a.segment((-R, 0), (R, 0), width=0.6, dash="dashed")
    a.segment((0, -R), (0, R), width=0.6, dash="dashed")
    a.text((R / 2, 0), "5 cm", pos="below")
    a.text((0, 0.3 * R), "5 cm", pos="right")
    a.caption = "the square inside: 50 cm$^2$"
    b.polygon(OUTER, fill=LIGHT, width=0.9)
    b.circle((0, 0), R, fill=PALE, width=0.9)
    b.segment((0, 0), (R, 0), width=0.8)
    b.point((0, 0), r=1.4)
    b.text((R / 2, 0), "5 cm", pos="above")
    b.text((0, -R), "10 cm", pos="below")
    b.caption = "the square outside: 100 cm$^2$"
