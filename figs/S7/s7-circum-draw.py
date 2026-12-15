"""S7, Chapter 8, fig:circum-draw. Two ways to draw a circle. (a) A compass: the point stays at the centre and the
pencil, 3 cm away, goes round. (b) A pin, a loop of string and a pencil: the string stays tight, so the pencil
stays 3 cm from the pin.

Method: in both panels the pencil tip is a point of the circle of radius 3, and the asserts check that the drawn
legs and the string end on it. The part of the circle already drawn is solid; the rest is dotted.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import circ, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

O = (0.0, 0.0)
R = 3.0
TIP = (R * math.cos(math.radians(-30)), R * math.sin(math.radians(-30)))
LEG = 3.6
_M = (TIP[0] / 2, TIP[1] / 2)
_N = (-TIP[1] / R, TIP[0] / R)                                        # unit normal to O-TIP, pointing up
_T = math.sqrt(LEG ** 2 - (R / 2) ** 2)
HINGE = (_M[0] + _T * _N[0], _M[1] + _T * _N[1])
assert abs(math.dist(O, TIP) - R) < 1e-12
assert abs(math.dist(HINGE, O) - math.dist(HINGE, TIP)) < 1e-12        # two equal legs


@figure("s7-circum-draw", size=(FULL, 2.0), panels=2, share=True, alt="(a) A compass with its point at the centre and its pencil 3 cm away, drawing a circle. (b) A pin at the centre, a tight string and a pencil drawing a circle 3 cm from the pin.")
def circum_draw(a, b):
    for c in (a, b):
        kid(c)
        c.path(circ(O, R, -30, 200), color="accent", width=1.3)
        c.path(circ(O, R, 200, 330), color="muted", width=0.6, dash="dotted")
        c.point(O, r=2.2)
    a.segment(O, HINGE, color="ink", width=1.4)
    a.segment(HINGE, TIP, color="ink", width=1.4)
    a.circle(HINGE, 0.18, color="ink", width=0.8, fill="white")
    a.segment(HINGE, (HINGE[0], HINGE[1] + 0.7), color="ink", width=1.6)
    a.segment(O, TIP, color="muted", width=0.5, dash="dashed")
    a.text((TIP[0] / 2 - 0.1, TIP[1] / 2 - 0.1), "3 cm", pos="below left")
    a.text((-0.25, 0), "point", pos="left")
    a.text((TIP[0] + 0.15, TIP[1]), "pencil", pos="right")
    a.caption = "a compass"
    b.segment(O, TIP, color="ink", width=0.9)
    b.text((TIP[0] / 2 - 0.1, TIP[1] / 2 - 0.1), "3 cm", pos="below left")
    b.text((-0.25, 0), "pin", pos="left")
    b.segment(TIP, (TIP[0] + 0.35, TIP[1] + 1.2), color="ink", width=2.2)
    b.text((TIP[0] + 0.5, TIP[1] + 0.6), "pencil", pos="right")
    b.caption = "a pin, a string and a pencil"
