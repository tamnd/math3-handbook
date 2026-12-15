"""S7, Chapter 8, fig:circum-fold-centre. Find the centre of a paper circle by folding. (a) Fold the circle in half,
edge on edge, and open it: the fold is a diameter and a line of symmetry. (b) Fold it in half a second time in
another direction: the two folds cross at the centre.

Method: each fold is a line through the centre, at 15 and 75 degrees; the asserts check that both ends of each fold
are on the circle and that the two folds cross at the centre.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_circum import LIGHT, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

O = (0.0, 0.0)
R = 2.0


def fold(a):
    t = math.radians(a)
    return (-R * math.cos(t), -R * math.sin(t)), (R * math.cos(t), R * math.sin(t))


F1, F2 = fold(15), fold(75)
for p, q in (F1, F2):
    assert abs(math.dist(O, p) - R) < 1e-12 and abs(math.dist(O, q) - R) < 1e-12
# the crossing of the two folds, by solving p1 + s (q1 - p1) = p2 + t (q2 - p2)
(p1, q1), (p2, q2) = F1, F2
d1 = (q1[0] - p1[0], q1[1] - p1[1])
d2 = (q2[0] - p2[0], q2[1] - p2[1])
den = d1[0] * d2[1] - d1[1] * d2[0]
s = ((p2[0] - p1[0]) * d2[1] - (p2[1] - p1[1]) * d2[0]) / den
X = (p1[0] + s * d1[0], p1[1] + s * d1[1])
assert math.dist(X, O) < 1e-12


@figure("s7-circum-fold-centre", size=(FULL, 1.75), panels=2, share=True, alt="(a) A paper circle with one fold through the middle. (b) The same circle with a second fold. The two folds cross at the centre.")
def circum_fold(a, b):
    for c in (a, b):
        kid(c)
        c.circle(O, R, color="ink", width=1.0, fill=LIGHT)
        c.segment(*F1, color="accent", width=1.0, dash="dashed")
    a.text(F1[1], "fold 1", pos="right")
    a.caption = "one fold"
    b.segment(*F2, color="accent", width=1.0, dash="dashed")
    b.text(F1[1], "fold 1", pos="right")
    b.text(F2[1], "fold 2", pos="above")
    b.point(O, r=2.4)
    b.text((0.15, -0.1), "centre", pos="below right")
    b.caption = "two folds"
