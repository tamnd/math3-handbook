"""S7, Chapter 9, fig:disc-sectors. A circle cut into sectors, like a cake. (a) 8 sectors: the top half is dark and
the bottom half is light; one sector is outlined thick and named. (b) 16 sectors.

Method: centre (0, 0), radius 2; sector k goes from 360k/n to 360(k+1)/n degrees. The asserts check that the n
sectors fill the circle (their polygon areas add up to the area of the 2400-gon of the circle, within a small error).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, SHADE, kid, polar, sector, shoelace  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

R = 2.0


def cut(n):
    return [sector((0, 0), R, 360 * k / n, 360 * (k + 1) / n) for k in range(n)]


for n in (8, 16):
    assert abs(sum(shoelace(s) for s in cut(n)) - math.pi * R * R) < 0.01


def draw(c, n, name):
    for k, s in enumerate(cut(n)):
        c.polygon(s, fill=SHADE if k < n // 2 else LIGHT, width=0.6)
    c.circle((0, 0), R, width=0.9)
    if name:
        s = cut(n)[1]
        c.polygon(s, fill=None, width=1.6)
        m = polar((0, 0), 1.25 * R, 67.5)
        c.arrow(m, polar((0, 0), 0.7 * R, 67.5), width=0.6)
        c.text(m, "a sector", pos="above")


@figure("s7-disc-sectors", size=(WIDE, 1.55), panels=2, share=True, alt="(a) A circle cut into 8 equal sectors, like a cake. The top half is dark and the bottom half is light. One sector is outlined and named. (b) The same circle cut into 16 sectors.")
def disc_sectors(a, b):
    kid(a)
    kid(b)
    draw(a, 8, True)
    a.caption = "8 sectors"
    draw(b, 16, False)
    b.caption = "16 sectors"
