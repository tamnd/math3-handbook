"""S7, Chapter 8, fig:circum-polygons. Polygons inside a circle come closer and closer to it. A circle with a diameter
of 1 m and, inside it, regular polygons with 6, 12 and 24 sides. The way round them is 3.00 m, 3.11 m and 3.13 m.
The circle itself is 3.14 m round.

Method: a regular polygon with n sides inside a circle with a diameter of 1 has sides of sin(180 / n degrees), so the
way round it is n sin(180 / n degrees); the asserts check these against the drawn polygons and the labels.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, kid, length, ngon  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

O = (0.0, 0.0)
R = 0.5                                     # a diameter of 1 m
NS = (6, 12, 24)
LABEL = {6: "3.00", 12: "3.11", 24: "3.13"}
for n in NS:
    p = length(ngon(O, R, n), closed=True)
    assert abs(p - n * math.sin(math.pi / n)) < 1e-12 and f"{p:.2f}" == LABEL[n]
assert f"{math.pi:.2f}" == "3.14"


@figure("s7-circum-polygons", size=(FULL, 1.55), panels=3, share=True, alt="Three circles with a diameter of 1 m. Inside them are regular polygons with 6, 12 and 24 sides. The way round them is 3.00 m, 3.11 m and 3.13 m.")
def circum_polygons(*cs):
    for c, n in zip(cs, NS):
        kid(c)
        c.circle(O, R, color="accent", width=1.2)
        c.polygon(ngon(O, R, n), fill=LIGHT, width=0.7)
        c.caption = f"{n} sides: {LABEL[n]} m"
