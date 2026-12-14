"""S11, Chapter 5, fig:bal-square-table. The values of x^2 for x = -4 to 4, computed here. The program finds
the columns where x^2 is 9, checks that they are x = -3 and x = 3, and frames them."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

XS = list(range(-4, 5))


def tikz() -> str:
    code, vals = value_table([("x^2", lambda x: x * x)], XS, colw=0.8, first=1.2)
    cols = [j + 1 for j, v in enumerate(vals[0]) if v == 9]
    assert [XS[j - 1] for j in cols] == [-3, 3]
    marks = ""
    for j in cols:
        x0 = 1.2 + (j - 1) * 0.8
        marks += f"\\draw[accent, line width={CURVE}pt] ({x0 + 0.03:.2f},{-1.1 + 0.03:.2f}) rectangle ({x0 + 0.77:.2f},{-0.03:.2f});\n"
    return code + marks
