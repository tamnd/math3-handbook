"""S4, Chapter 10, fig:kgl-pour. Lan has a jug with 2 L of water. She pours out 650 mL for the plants. (a) The jug
before, with 2000 mL. (b) The jug after, with 1350 mL, which is 1 L 350 mL.

Method: two jugs of 2000 mL from jug() in s4kit_kgl, with a mark at each 100 mL and a number at each 500 mL; the code
checks that 2000 - 650 = 1350 = 1000 + 350.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import jug  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

CAP, OUT = 2000, 650
LEFT = CAP - OUT
assert LEFT == 1350 and divmod(LEFT, 1000) == (1, 350)


def name(v):
    return f"{v // 1000}\\ \\text{{L}}" if v % 1000 == 0 else f"{v}\\ \\text{{mL}}"


@figure("s4-kgl-pour", size=(WIDE, 2.4), panels=2, alt="Two measuring jugs that hold 2 litres, with a mark every 100 millilitres. The first is full, with 2 litres. The second has 1350 millilitres after 650 millilitres were poured out.")
def pour(a, b):
    kid(a, "normalsize")
    kid(b, "normalsize")
    jug(a, CAP, 100, 500, CAP, w=1.3, h=2.8, name=name, size="footnotesize")
    a.caption = "before"
    Y = jug(b, CAP, 100, 500, LEFT, w=1.3, h=2.8, name=name, size="footnotesize")
    b.brace((0.15, Y(CAP)), (0.15, Y(LEFT)), "650\\ \\text{mL}", size="footnotesize")
    b.caption = "after"
