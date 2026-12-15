"""S12, Chapter 3, fig:ruc-opening. Two pegs A and B stand 5 m apart. A rope of 4 m tied to A and a rope of 3 m
tied to B swing round their pegs; the third peg C goes where the two ropes meet.

Method: C is the upper crossing of the circle about A with radius 4 and the circle about B with radius 3. The code
checks that AC = 4 and BC = 3, and that the angle at C is a right angle, because 3, 4 and 5 make a right triangle.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_ruc import FILL, angle_at, dist, draw_triangle, heading, meet  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, B = (0.0, 0.0), (5.0, 0.0)
C = meet(A, 4.0, B, 3.0)[0]
assert abs(dist(A, C) - 4) < 1e-9 and abs(dist(B, C) - 3) < 1e-9
assert abs(angle_at(C, A, B) - 90) < 1e-9


@figure("s12-ruc-opening", size=(WIDE, 2.4), alt="Two pegs A and B on the ground, 5 metres apart. A rope of 4 metres from A and a rope of 3 metres from B swing in arcs. The arcs cross at the place of a third peg C, and the three pegs make a triangle.")
def opening(a):
    draw_triangle(a, [A, B, C], fill=FILL)
    h = heading(A, C)
    a.arc(A, 4.0, h - 40, h + 25, color="accent", width=0.6, dash="dashed")
    h = heading(B, C)
    a.arc(B, 3.0, h - 30, h + 45, color="accent", width=0.6, dash="dashed")
    a.points([A, B, C], ["A", "B", "C"], pos=["below left", "below right", "above"])
    a.text(((A[0] + B[0]) / 2, -0.35), "5 m", pos="below")
    a.text(((A[0] + C[0]) / 2, (A[1] + C[1]) / 2), "rope 4 m", pos="above left")
    a.text(((B[0] + C[0]) / 2, (B[1] + C[1]) / 2), "rope 3 m", pos="above right")
