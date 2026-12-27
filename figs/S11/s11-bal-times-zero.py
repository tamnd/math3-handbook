"""S11, Chapter 5, fig:bal-times-zero. For x = 0 to 6 the program tests x = 3 and 0x = 0 (both sides of x = 3
times 0) and writes true or false. It checks that the first row is true once and the second row every time; the
true cells are shaded."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [0, 1, 2, 3, 4, 5, 6]


ALT = ("A table for x from 0 to 6 with two rows. In the row x equals 3 only the cell under 3 is tinted and says "
       "true, and the others say false. In the row 0x equals 0 every cell is tinted and says true.")


@figure("s11-bal-times-zero", alt=ALT)
def tikz(_canvas) -> str:
    a = [x == 3 for x in XS]
    b = [0 * x == 0 * 3 for x in XS]
    assert sum(a) == 1 and all(b)
    w = lambda t: "{true}" if t else "{false}"
    rows = [["x"] + [num(x) for x in XS], ["x = 3"] + [w(t) for t in a], ["0x = 0"] + [w(t) for t in b]]
    shade = {(1, j + 1) for j, t in enumerate(a) if t} | {(2, j + 1) for j, t in enumerate(b) if t}
    return table(0, 0, rows, [1.8] + [0.95] * len(XS), shade=shade)
