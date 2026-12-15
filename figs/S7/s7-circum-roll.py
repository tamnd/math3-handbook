"""S7, Chapter 8, fig:circum-roll. Measure the circumference of a coin by rolling it. A coin 2.5 cm across has a mark
on its edge. The mark touches the 0 of a ruler; the coin rolls one whole turn along the ruler, and the mark touches
the ruler again at about 7.9 cm.

Method: drawing units are centimetres. The coin rolls along the top edge of the ruler, so its centre is 1.25 above
it; the mark follows a cycloid, and the asserts check that it lands at pi x 2.5 = 7.85, about 7.9 on the ruler.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, PI, kid, ruler  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

D = 2.5
R = D / 2
END = math.pi * D
TRAIL = [(R * (t - math.sin(t)), R * (1 - math.cos(t))) for t in (2 * math.pi * k / 90 for k in range(91))]
assert abs(TRAIL[-1][0] - END) < 1e-9 and abs(TRAIL[-1][1]) < 1e-9
assert round(END, 1) == 7.9 and abs(PI * D - 7.85) < 1e-9


@figure("s7-circum-roll", size=(FULL, 1.55), alt="A coin 2.5 cm across with a mark on its edge at the 0 of a ruler. It rolls one whole turn along the ruler, and the mark comes down on the ruler at about 7.9 cm.")
def circum_roll(c):
    kid(c)
    X = ruler(c, 0, 10, u=1.0, at=(0, 0), h=0.8)
    c.circle((0, R), R, color="muted", width=0.8, dash="dashed")
    c.path(TRAIL, color="accent", width=0.7, dash="dashed")
    c.circle((END, R), R, color="ink", width=1.1, fill=LIGHT)
    c.circle((END, R), 0.75 * R, color="muted", width=0.4)
    c.point((0, 0), r=2.6, color="accent")
    c.point((X(END), 0), r=2.6, color="accent")
    c.text((0, 2 * R + 0.1), "start", pos="above")
    c.text((END, 2 * R + 0.1), "after one turn", pos="above")
