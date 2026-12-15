"""S7, Chapter 2, fig:prot-parallel. Why the angles of a triangle make 180 degrees. Draw the line through the top
corner C parallel to the base AB. The angle at A is equal to the angle between this line and CA (the two angles of
a Z), and the angle at B is equal to the angle between the line and CB. At C the three angles fill the straight
line, so A + B + C = 180. Arrow marks show the two parallel lines.

Method: apex() gives C for the angles 50 at A and 60 at B; the angles at C are measured from the directions of the
rays, and asserts check that the left one is 50, the right one 60 and the middle one 70.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import apex, chevron, direction, kid, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = (0.0, 0.0), (5.0, 0.0)
C = apex(A, B, 50, 60)
LEFT, RIGHT = (C[0] - 2.4, C[1]), (C[0] + 2.4, C[1])
dA, dB = direction(C, A), direction(C, B)
assert abs((dA - 180) - 50) < 1e-9 and abs((360 - dB) - 60) < 1e-9 and abs((dB - dA) - 70) < 1e-9


@figure("s7-prot-parallel", size=(WIDE, 1.9), alt="A triangle ABC with a line through C parallel to AB. The angle at A appears again at C on the left, and the angle at B appears again at C on the right.")
def prot_parallel(c):
    kid(c)
    c.segment(LEFT, RIGHT, width=1.0, color="accent")
    c.polygon([A, B, C], width=1.0)
    c.angle(A, B, C, label="a", r=16, color="accent")
    c.angle(B, C, A, label="b", r=16)
    c.angle(C, LEFT, A, label="a", r=16, color="accent")
    c.angle(C, B, RIGHT, label="b", r=16)
    c.angle(C, A, B, label="c", r=11)
    c.label(A, "A", pos="below left")
    c.label(B, "B", pos="below right")
    c.label(C, "C", pos="above")
    chevron(c, ((A[0] + B[0]) / 2, 0))
    chevron(c, (C[0] + 1.7, C[1]), color="accent")
    chevron(c, (C[0] - 1.5, C[1]), color="accent")
