"""S11, Chapter 5, fig:bal-same-set. For x = 0 to 6 the program tests x + 2 = 5 and x = 3 and writes true or
false. It checks that the two rows agree in every column; the true column is shaded."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

XS = [0, 1, 2, 3, 4, 5, 6]


def tikz() -> str:
    a = [x + 2 == 5 for x in XS]
    b = [x == 3 for x in XS]
    assert a == b
    w = lambda t: "{true}" if t else "{false}"
    rows = [["x"] + [num(x) for x in XS], ["x + 2 = 5"] + [w(t) for t in a], ["x = 3"] + [w(t) for t in b]]
    cols = {j + 1 for j, t in enumerate(a) if t}
    return table(0, 0, rows, [1.8] + [0.95] * len(XS), shade={(i, j) for i in (1, 2) for j in cols})
