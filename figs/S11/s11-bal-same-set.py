"""S11, Chapter 5, fig:bal-same-set. For x = 0 to 6 the program tests x + 2 = 5 and x = 3 and writes true or
false. It checks that the two rows agree in every column; the true column is shaded."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [0, 1, 2, 3, 4, 5, 6]


ALT = ("A table for x from 0 to 6 with two rows, x plus 2 equals 5 and x equals 3. In both rows the cell under 3 "
       "is tinted and says true; all the other cells say false.")


@figure("s11-bal-same-set", alt=ALT)
def tikz(_canvas) -> str:
    a = [x + 2 == 5 for x in XS]
    b = [x == 3 for x in XS]
    assert a == b
    w = lambda t: "{true}" if t else "{false}"
    rows = [["x"] + [num(x) for x in XS], ["x + 2 = 5"] + [w(t) for t in a], ["x = 3"] + [w(t) for t in b]]
    cols = {j + 1 for j, t in enumerate(a) if t}
    return table(0, 0, rows, [1.8] + [0.95] * len(XS), shade={(i, j) for i in (1, 2) for j in cols})
