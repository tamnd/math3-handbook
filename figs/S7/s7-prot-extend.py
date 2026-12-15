"""S7, Chapter 2, fig:prot-extend. An angle with short arms does not reach the numbers of the protractor. Draw the
arm longer with a ruler, in dashes, and read where it crosses the ring. The angle is 70 degrees.

Method: the short arm ends at 1.1, inside the ring of numbers at 0.66 x 2.8; the dashed arm goes on to 3.3 in the
same direction, and an assert checks that the inner ring there reads 70.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_prot import arm, kid, polar, protractor, reading  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

C, R = (0.0, 0.0), 2.8
D, SHORT = 70, 1.1
assert reading(D)[1] == 70 and SHORT < 0.66 * R


@figure("s7-prot-extend", size=(WIDE, 2.0), alt="A protractor on an angle with short arms. One arm is drawn longer in dashes until it crosses the ring at 70.")
def prot_extend(c):
    kid(c)
    protractor(c, C, R, size="scriptsize")
    arm(c, C, 0, 1.4, color="accent", width=1.4)
    arm(c, C, D, SHORT, color="accent", width=1.4)
    c.segment(polar(C, SHORT, D), polar(C, R + 0.5, D), color="accent", width=1.0, dash="dashed")
    c.circle(polar(C, 0.66 * R, D), 0.24, color="accent", width=1.0)
