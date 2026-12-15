"""S4, Chapter 10, fig:kgl-jug. A measuring jug that holds 1 L. It has a mark at each 100 mL and a number at each
200 mL; the top mark is 1000 mL, which is 1 L. The water reaches 600 mL.

Method: jug() in s4kit_kgl puts a mark for v mL at the height v / 1000 of the jug; the code checks that the water is a
whole number of steps.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import jug  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

CAP, STEP, WATER = 1000, 100, 600
assert WATER % STEP == 0 and CAP == 1000


@figure("s4-kgl-jug", size=(HALF, 2.6), alt="A measuring jug with a mark every 100 millilitres, numbered 200, 400, 600, 800 and 1000 millilitres. The top mark also says 1 litre. The water is at 600 millilitres.")
def jug_1l(c):
    kid(c, "normalsize")
    jug(c, CAP, STEP, 200, WATER, w=1.5, h=3.0,
        name=lambda v: "1000\\ \\text{mL} = 1\\ \\text{L}" if v == CAP else f"{v}\\ \\text{{mL}}")
