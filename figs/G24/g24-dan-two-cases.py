"""G24, Chapter 1, fig:dan-two-cases: the two cases of the circle theorem side by side.

A circle with a chord AB. (a) X and Y are on the same side of AB, and the ordinary angles AXB and AYB are equal.
(b) X and Y are on opposite sides, and the ordinary angles add up to 180 degrees. In both panels the arrows of the
directed angles AXB and AYB turn through the same angle. The program asserts all of this.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, dangle, on_circle, orient, pt, same_mod180, turn_arrow  # noqa: E402

from mhb.figlib import figure  # noqa: E402

G = (pt(0.0, 0.0), 1.0)
A, B = on_circle(G, 200.0), on_circle(G, 340.0)


def picture(c, X, Y, same_side):
    assert (orient(A, B, X) * orient(A, B, Y) > 0) == same_side
    total = 0.0 if same_side else 180.0
    assert np.isclose(angle(A, X, B) + (angle(A, Y, B) if not same_side else -angle(A, Y, B)), total)
    assert same_mod180(dangle(A, X, B), dangle(A, Y, B))
    c.circle(*G, color="ink")
    c.segment(A, B, color="muted")
    for P in (X, Y):
        c.segment(A, P, color="ink", width=0.7)
        c.segment(B, P, color="ink", width=0.7)
        turn_arrow(c, P, A, B, 0.3)
    if not same_side:
        c.segment(Y, Y + 0.5 * (Y - B) / float(np.linalg.norm(Y - B)), color="muted", width=0.5)
    c.point(A, "A", pos=200)
    c.point(B, "B", pos=-20)
    for P, name in ((X, "X"), (Y, "Y")):
        c.point(P, name, pos=float(np.degrees(np.arctan2(P[1], P[0]))))


ALT = ("Two panels, each a circle with a chord AB below its centre and the segments from A and B to two points X and "
       "Y of the circle. In (a) X and Y are both on the upper arc, and the arrows at X and at Y turn from the line to "
       "A to the line to B through equal angles inside the triangles. In (b) X is on the upper arc and Y on the "
       "lower arc; a thin line continues BY beyond Y, and the arrow at Y turns from YA to this line, outside the "
       "triangle ABY, through the same angle as the arrow at X.")


@figure("g24-dan-two-cases", size=(4.4, 2.1), panels=2, alt=ALT)
def two_cases(a, b):
    picture(a, on_circle(G, 65.0), on_circle(G, 130.0), True)
    a.caption = "the same side"
    picture(b, on_circle(G, 95.0), on_circle(G, 285.0), False)
    b.caption = "opposite sides"
