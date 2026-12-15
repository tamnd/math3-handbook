"""S6, Chapter 8, fig:metric-ruler-read. Two objects over a ruler from 0 to 8 cm. The crayon A starts at 0 and ends
at 4.6 cm. The eraser B starts at 2 cm and ends at 5.7 cm, so its length is 5.7 - 2 = 3.7 cm.

Method: the ends of the objects are whole millimetres; the lengths in the text are computed from them with dec(), and
an assert checks the length of B.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import SHADE, dec, kid  # noqa: E402
from s6_metric import ruler, thing  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A = (0, 46)
B = (20, 57)
assert dec(F(B[1] - B[0], 10)) == "3.7" and dec(F(A[1], 10)) == "4.6"


@figure("s6-metric-ruler-read", size=(WIDE, 1.9), alt="A ruler from 0 to 8 centimetres. Crayon A lies from 0 to 4.6 centimetres. Eraser B lies from 2 to 5.7 centimetres.")
def ruler_read(c):
    kid(c)
    X = ruler(c, 0, 80, u=1.0)
    thing(c, X, *B, y=0.2, h=0.4, name="B", fill="white")
    thing(c, X, *A, y=0.85, h=0.4, name="A", fill=SHADE, down_to=0.6)
