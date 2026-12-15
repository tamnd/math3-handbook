"""S6, Chapter 8, fig:metric-practice-ruler. A picture for the exercises: a ruler from 0 to 10 cm with three objects
over it. The pencil lies from 0 to 6.3 cm, the leaf from 1 cm to 4.8 cm and the nail from 3 cm to 9.2 cm.

Method: the ends of the objects are whole millimetres; an assert checks the lengths given in the solutions (6.3 cm,
3.8 cm and 6.2 cm).
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import dec, kid  # noqa: E402
from s6_metric import ruler, thing  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

OBJ = [("pencil", 0, 63), ("leaf", 10, 48), ("nail", 30, 92)]
assert [dec(F(b - a, 10)) for _, a, b in OBJ] == ["6.3", "3.8", "6.2"]


@figure("s6-metric-practice-ruler", size=(WIDE, 2.1), alt="A ruler from 0 to 10 centimetres with a pencil, a leaf and a nail over it, each starting at a different mark.")
def practice_ruler(c):
    kid(c)
    X = ruler(c, 0, 100, u=0.85)
    for i, (name, lo, hi) in enumerate(OBJ):
        thing(c, X, lo, hi, y=0.2 + i * 0.6, h=0.35, name=name, fill="white", down_to=0.0)
