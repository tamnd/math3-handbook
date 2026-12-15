"""S7, Chapter 2, fig:prot-practice-measure. Four angles to measure with a protractor, for the exercises: a is 35
degrees, b is 72, c is 118 and d is 154. Two of them have no arm along the bottom of the page, so the reader turns
the protractor.

Method: each angle is drawn from its first arm direction t0 to t0 + d; the arms are 2.2 long so that they reach the
ring of a school protractor; asserts check the four sizes against the solutions.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, kid, polar  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ANGLES = [("a", 35, 0, (0.0, 0.0)), ("b", 72, 20, (3.2, 0.0)), ("c", 118, 0, (7.2, 0.0)), ("d", 154, 200, (11.2, 1.6))]
L = 2.2
assert [d for _, d, _, _ in ANGLES] == [35, 72, 118, 154]


@figure("s7-prot-practice-measure", size=(FULL, 1.7), alt="Four angles a, b, c and d to measure with a protractor.")
def prot_practice_measure(c):
    kid(c)
    for name, d, t0, v in ANGLES:
        arm(c, v, t0, L)
        arm(c, v, t0 + d, L)
        c.point(v, r=1.5)
        c.angle(v, polar(v, 1, t0), polar(v, 1, t0 + d), label=name, r=14, color="accent")
