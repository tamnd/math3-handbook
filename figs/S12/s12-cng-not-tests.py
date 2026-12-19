"""S12, Chapter 5, fig:cng-not-tests. Two sets of equal parts that do not make congruent triangles. (a) Two triangles
with the angles 40, 60 and 80 degrees and different sizes. (b) The angle of 30 degrees at A, AB = 6 and BC = BC' = 4:
the triangles ABC and ABC' have these three parts, but different shapes.

Method: in (a) the small triangle has the side 2.4 between the angles 40 and 60 degrees, the large one the side 4.
In (b) C and C' are the crossings of the circle about B with the radius 4 and the arm from A at 30 degrees. The code
checks the angles in (a), and the lengths and the angle in (b).
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cng import P, angle_at, cross, dist, draw_tri, mark_angle, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402


def tri(base, s):
    a = P(base, 0)
    b = a + P(s, 0)
    return [a, b, cross(a, polar(a, 1, 40), b, polar(b, 1, 120))]


T1, T2 = tri(0, 2.4), tri(3.0, 4.0)
for t in (T1, T2):
    assert abs(angle_at(t[0], t[1], t[2]) - 40) < 1e-9 and abs(angle_at(t[1], t[0], t[2]) - 60) < 1e-9

A, B = P(0, 0), P(6, 0)
# the arm from A at 30 degrees: points t * (cos 30, sin 30); |t u - B| = 4 gives t^2 - 12 t cos 30 + 20 = 0
c30 = math.cos(math.radians(30))
ts = [6 * c30 - math.sqrt(36 * c30 ** 2 - 20), 6 * c30 + math.sqrt(36 * c30 ** 2 - 20)]
C1, C2 = (polar(A, t, 30) for t in ts)
assert abs(dist(B, C1) - 4) < 1e-9 and abs(dist(B, C2) - 4) < 1e-9 and abs(angle_at(A, B, C2) - 30) < 1e-9


@figure("s12-cng-not-tests", size=(WIDE, 1.6), panels=2, alt="Two panels. First, a small and a large triangle with the same angles of 40, 60 and 80 degrees. Second, an angle of 30 degrees at A with AB of 6; a circle about B with the radius 4 cuts the other arm at C and at C prime, so two different triangles have the same two sides and the same angle at A.")
def not_tests(a, b):
    for t in (T1, T2):
        draw_tri(a, t)
        mark_angle(a, t[0], t[1], t[2], n=1, r=7)
        mark_angle(a, t[1], t[2], t[0], n=2, r=6)
        mark_angle(a, t[2], t[0], t[1], n=3, r=5)
    a.caption = "the same three angles"

    draw_tri(b, [A, B, C2])
    draw_tri(b, [A, B, C1], fill=None, dash="dashed")
    b.arc(B, 4, 70, 170, color="muted")
    mark_angle(b, A, B, C2, r=14)
    b.label(A, r"30^\circ", pos=17, gap=16)  # a little above the lower side AB, so that it does not sit on it
    b.equal_marks(B, C1, n=2)
    b.equal_marks(B, C2, n=2)
    b.points([A, B, C1, C2], ["A", "B", "C'", "C"], pos=["below left", "below right", "above left", "above"])
    b.text((3, 0), "6", pos="below")
    b.caption = "two sides and an angle not between"
