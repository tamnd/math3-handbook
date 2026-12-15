"""S12, Chapter 1, fig:apl-crossing. Two lines cross at a point O and make the four angles a, b, c and d; a and c are
vertically opposite, and so are b and d. (a) The four angles. (b) The idea of the proof: a and b together make a
straight angle on the first line, and b and c together make a straight angle on the second line.

Method: the lines are at the directions 0 and 35 degrees. The code checks a + b = 180, b + c = 180 and a = c.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_apl import between, full_line, kid, mark, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

O = (0.0, 0.0)
D = [0, 35, 180, 215]
A_, B_, C_, D_ = [between(D[k], D[(k + 1) % 4]) for k in range(4)]
assert A_ + B_ == 180 and B_ + C_ == 180 and A_ == C_ and B_ == D_


@figure("s12-apl-crossing", size=(WIDE, 1.8), panels=2, share=False, alt="Two crossing lines with the four angles a, b, c and d. In the second picture, the angles a and b are marked together as a straight angle, and b and c as another straight angle.")
def apl_crossing(p, q):
    for cv, names in ((p, True), (q, False)):
        kid(cv)
        full_line(cv, O, 0, 1.8, 1.8, name="l" if names else None, pos="above")
        full_line(cv, O, 35, 1.8, 1.8, name="m" if names else None, pos="above")
        cv.point(O)
    for k, name in enumerate("abcd"):
        mark(p, O, D[k], D[(k + 1) % 4], label=name, r=14, color="accent" if k % 2 == 0 else "ink")
    q.arc(O, 1.05, 0, 180, color="accent", width=1.2)
    q.label(polar(O, 1.05, 90), "a + b = 180^\\circ", pos="above", color="accent")
    q.arc(O, 0.6, 35, 215, color="ink", width=1.2)
    q.label(polar(O, 0.6, 200), "b + c = 180^\\circ", pos="left")
    mark(q, O, 0, 35, label="a", r=10)
    mark(q, O, 180, 215, label="c", r=10)
