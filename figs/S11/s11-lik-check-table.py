"""S11, Chapter 3, fig:lik-check-table. A check of a simplification: (a) the values of 3(x + 2) - 2(x - 1) and of
x + 8 agree in every column (shaded); (b) the values of 3(x + 2) - 2(x - 1) and of the wrong answer x + 4 differ in
every column. All values are computed here and the agreement is asserted."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [0, 1, 2, 3, 4]
E = ("3(x + 2) - 2(x - 1)", lambda x: 3 * (x + 2) - 2 * (x - 1))


ALT = ("Two tables for x from 0 to 4. In both, the first expression, 3 times the bracket x plus 2 minus 2 times "
       "the bracket x minus 1, has the values 8, 9, 10, 11, 12. In (a), agree, x plus 8 has the same values and "
       "the cells are tinted. In (b), differ, x plus 4 has the values 4, 5, 6, 7, 8.")


@figure("s11-lik-check-table", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([E, ("x + 8", lambda x: x + 8)], XS, first=3.4, shade_equal=True, y=1.65)
    assert vals[0] == vals[1]
    code2, v2 = value_table([E, ("x + 4", lambda x: x + 4)], XS, first=3.4, y=1.65)
    assert all(a != b for a, b in zip(v2[0], v2[1]))
    w = 3.4 + 0.85 * len(XS)
    out = panels([(code, w, "agree")], ycap=-0.2)          # the row is too wide for two tables, so stack them
    out += "\\begin{scope}[shift={(0,-2.6)}]\n" + panels([(code2, w, "differ")], ycap=-0.2, start="b") + "\\end{scope}\n"
    return out
