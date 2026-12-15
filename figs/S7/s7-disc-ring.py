"""S7, Chapter 9, fig:disc-ring. The area of a ring. (a) A circle of radius 4 cm: 3.14 x 16 = 50.24. (b) Take away a
circle of radius 2 cm from the middle: 3.14 x 4 = 12.56. (c) The ring that is left: 50.24 - 12.56 = 37.68 square
centimetres, which is also 3.14 x (16 - 4).

Method: all three circles have centre (0, 0). The asserts check the three areas and the short way.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, PI, SHADE, circ, close, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

BIG, SMALL = 4, 2
assert close(circ(BIG), 50.24) and close(circ(SMALL), 12.56)
assert close(circ(BIG) - circ(SMALL), 37.68) and close(PI * (BIG * BIG - SMALL * SMALL), 37.68)


@figure("s7-disc-ring", size=(FULL, 1.3), panels=3, share=True, alt="(a) A circle with a radius of 4 cm. (b) A small circle with a radius of 2 cm, which is taken away. (c) A ring: the big circle with the small circle cut out of its middle.")
def disc_ring(a, b, c):
    for k in (a, b, c):
        kid(k)
        k.view(-4.3, 4.3, -4.3, 4.3)
    a.circle((0, 0), BIG, fill=LIGHT, width=0.9)
    a.segment((0, 0), (BIG, 0), width=0.8)
    a.text((BIG / 2, 0), "4 cm", pos="above")
    a.caption = "a circle"
    b.circle((0, 0), SMALL, fill=SHADE, width=0.9)
    b.segment((0, 0), (SMALL, 0), width=0.8)
    b.text((SMALL, 0), "2 cm", pos="right")
    b.caption = "take away a circle"
    c.circle((0, 0), BIG, fill=LIGHT, width=0.9)
    c.circle((0, 0), SMALL, fill="white", width=0.9, dash="dashed")
    c.caption = "the ring that is left"
