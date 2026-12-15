"""S7, Chapter 9, fig:disc-pitfall. r x r is not r x 2. (a) A circle of radius 3 cm with its radius square, 3 cm by
3 cm, cut into 9 squares of 1 square centimetre: r x r = 9. (b) The same circle with its diameter, 3 x 2 = 6 cm: r x 2
is a length, not an area.

Method: centre (0, 0); the radius square has corners (0, 0) and (3, 3). The asserts check 3 x 3 = 9 squares and
3 x 2 = 6, and that the area 3.14 x 9 = 28.26 is not 3.14 x 6 = 18.84.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, PALE, PI, SHADE, close, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R = 3
CELLS = [(i, j) for i in range(R) for j in range(R)]
assert len(CELLS) == R * R == 9 and R * 2 == 6
assert close(PI * R * R, 28.26) and close(PI * R * 2, 18.84)


@figure("s7-disc-pitfall", size=(WIDE, 1.6), panels=2, share=True, alt="(a) A circle of radius 3 cm. A square of 3 cm by 3 cm stands on the radius, from the centre to the edge, and is cut into 9 small squares. (b) The same circle with a diameter of 6 cm across it.")
def disc_pitfall(a, b):
    kid(a)
    kid(b)
    a.circle((0, 0), R, fill=PALE, width=0.9)
    for i, j in CELLS:
        a.polygon([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], fill=SHADE, width=0.4)
    a.polygon([(0, 0), (R, 0), (R, R), (0, R)], fill=None, width=0.9)
    a.text((R / 2, 0), "3 cm", pos="below")
    a.caption = "$r \\times r = 9$ squares"
    b.circle((0, 0), R, fill=PALE, width=0.9)
    b.segment((-R, 0), (R, 0), width=1.2)
    b.point((0, 0), r=1.4)
    b.text((0, 0), "6 cm", pos="above")
    b.caption = "$r \\times 2 = 6$ cm, a length"
