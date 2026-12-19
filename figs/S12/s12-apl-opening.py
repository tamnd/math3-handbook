"""S12, Chapter 1, fig:apl-opening. Two straight streets run side by side and never meet. A straight avenue crosses
both. At the first crossing the avenue makes the angle 65 degrees with the street; the angle marked with a question
mark at the second crossing is the one that the chapter asks for (115 degrees).

Method: the streets are the lines y = 0 and y = 1.7, the avenue goes through the point A of the upper street in the
direction 65 degrees, and B is its crossing with the lower street. Each road is a band of light tint around its
centre line. The code checks that the angles at B are 65 and 115 degrees, as Section 4 proves.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import LIGHT, between, kid, mark, meet, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

UP, LOW, AV = 1.7, 0.0, 65
A = (3.2, UP)
B = meet(A, AV, (0.0, LOW), 0)
W = 0.16

assert abs(B[1] - LOW) < 1e-9
assert abs(between(0, AV) - 65) < 1e-9 and abs(between(AV, 180) - 115) < 1e-9


def band(c, p, deg, back, ahead):
    q0, q1 = polar(p, -back, deg), polar(p, ahead, deg)
    n = deg + 90
    c.polygon([polar(q0, W, n), polar(q1, W, n), polar(q1, -W, n), polar(q0, -W, n)], fill=LIGHT, color="muted",
              width=0.5)
    c.segment(q0, q1, color="ink", width=0.9)


@figure("s12-apl-opening", size=(WIDE, 2.4), alt="Two horizontal streets and a slanted avenue that crosses both. At the upper crossing the angle between the avenue and the street is 65 degrees. At the lower crossing one angle has a question mark.")
def apl_opening(c):
    kid(c)
    band(c, (0.0, UP), 0, 0.0, 6.4)
    band(c, (0.0, LOW), 0, 0.0, 6.4)
    band(c, A, AV, 2.9, 0.9)
    c.text((5.6, UP + 0.4), "Lake Street", size="normalsize")
    c.text((5.6, LOW - 0.4), "River Street", size="normalsize")
    c.text(polar(A, 1.05, AV), "Long Avenue", pos="right", size="normalsize")
    mark(c, A, 0, AV, label=r"65^\circ", r=16)
    mark(c, B, AV, 180, label="?", r=14)
    # the names stand out of the street bands, in the white, clear of the band edges
    c.point(A)
    c.label(A, "A", pos="above left", gap=10)
    c.point(B)
    c.label(B, "B", pos="below right", gap=10)
