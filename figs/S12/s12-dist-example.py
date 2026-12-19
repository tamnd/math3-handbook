"""S12, Chapter 10, fig:dist-example. The points A(-4, -3) and B(1, 9) with the corner C(1, -3). The legs are 5 and
12, and the distance AB is 13.

Method: the plane of the kit with numbers at every second line. The asserts check 5^2 + 12^2 = 13^2.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import plane, dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B = (-4, -3), (1, 9)
C = (B[0], A[1])
assert dist2(A, C) == 25 and dist2(C, B) == 144 and dist2(A, B) == 169


@figure("s12-dist-example", size=(2.6, 3.4), alt="A coordinate plane from -5 to 3 across and -4 to 10 up. The point A is at (-4, -3) and B at (1, 9). A dashed leg of length 5 goes from A right to C at (1, -3), and a dashed leg of length 12 goes up from C to B. The segment AB is drawn in the accent colour.")
def example(c):
    P = plane(c, -5, 3, -4, 10, unit=0.3, every=2, skip=("y6",))
    c.segment(P(A), P(C), color="muted", width=1.0, dash="dashed")
    c.segment(P(C), P(B), color="muted", width=1.0, dash="dashed")
    c.right_angle(P(C), P(A), P(B))
    c.segment(P(A), P(B), color="accent", width=1.4)
    c.point(P(A), "A(-4, -3)", pos="left", color="accent", r=2.2)
    c.point(P(B), "B(1, 9)", pos="right", color="accent", r=2.2)
    c.point(P(C), "C(1, -3)", pos="below right", r=1.6)
    c.label((P(A) + P(C)) / 2, "5", pos="below")
    c.label((P(C) + P(B)) / 2, "12", pos="right")
