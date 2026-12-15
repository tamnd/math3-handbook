"""S7, Chapter 9, fig:disc-practice, for the exercises. (a) A circle of radius 7 cm: 153.86. (b) A circle with a
diameter of 12 cm: 113.04. (c) A half circle with a diameter of 20 cm: 157. (d) A quarter circle of radius 4 cm: 12.56.
All areas in square centimetres, with 3.14.

Method: drawn to the same scale (1 unit = 1 cm). The asserts check the four answers of the exercise.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, circ, close, kid, sector  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert close(circ(7), 153.86) and close(circ(6), 113.04) and close(circ(10) / 2, 157) and close(circ(4) / 4, 12.56)


@figure("s7-disc-practice", size=(FULL, 1.25), panels=4, ratios=(14, 12, 20, 6), share=True, alt="Four shapes. (a) A circle with a radius of 7 cm. (b) A circle with a diameter of 12 cm. (c) A half circle with a diameter of 20 cm. (d) A quarter circle with a radius of 4 cm.")
def disc_practice(a, b, c, d):
    for k in (a, b, c, d):
        kid(k)
    a.circle((0, 0), 7, fill=LIGHT, width=0.9)
    a.point((0, 0), r=1.4)
    a.segment((0, 0), (7, 0), width=0.8)
    a.text((3.5, 0), "7 cm", pos="above")
    b.circle((0, 0), 6, fill=LIGHT, width=0.9)
    b.segment((-6, 0), (6, 0), width=0.8)
    b.text((0, 0), "12 cm", pos="above")
    c.polygon(sector((0, 0), 10, 0, 180), fill=LIGHT, width=0.9)
    c.text((0, 0), "20 cm", pos="below")
    c.view(-10, 10, -2, 10)
    d.polygon(sector((0, 0), 4, 0, 90), fill=LIGHT, width=0.9)
    d.right_angle((0, 0), (4, 0), (0, 4), s=5)
    d.text((2, 0), "4 cm", pos="below")
