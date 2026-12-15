"""S7, Chapter 9, fig:disc-opening. The opening story: the class paints a round play circle of radius 3 m on the
playground, and one tin of paint covers 5 square metres. How many tins do they need?

Method: the circle has centre (0, 0) and radius 3; three tins stand to its right. The asserts check the numbers of
the story: 3.14 x 3 x 3 = 28.26 square metres, and 28.26 / 5 = 5.652, so 6 tins.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, SHADE, circ, close, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R = 3
A = circ(R)
assert close(A, 28.26) and math.ceil(A / 5) == 6 and A / 5 > 5


def tin(c, x, y, w=1.0, h=1.25):
    """A tin of paint: a box with an oval lid, standing on (x, y)."""
    e = [(x + w / 2 + w / 2 * math.cos(t), y + h + 0.16 * math.sin(t)) for t in (2 * math.pi * k / 48 for k in range(48))]
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=SHADE, width=0.8)
    c.polygon(e, fill=LIGHT, width=0.8)
    c.text((x + w / 2, y + h / 2), "5 m$^2$", size="small")


@figure("s7-disc-opening", size=(WIDE, 1.7), alt="A round play circle painted on the playground, with its centre and a radius of 3 m marked. Beside it stand three tins of paint. Each tin says 5 square metres.")
def disc_opening(c):
    kid(c)
    c.circle((0, 0), R, fill=LIGHT, width=0.9)
    c.point((0, 0), r=1.5)
    c.segment((0, 0), (R, 0), width=0.8)
    c.text((R / 2, 0), "3 m", pos="above")
    for k in range(3):
        tin(c, 4.4 + 1.35 * k, -2.0)
    c.text((6.4, 0.3), "1 tin covers 5 m$^2$", size="normalsize")
