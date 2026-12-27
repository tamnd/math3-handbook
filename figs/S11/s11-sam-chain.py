"""S11, Chapter 4, fig:sam-chain. A chain of equal expressions for 3(x + 2) + 2(x - 1), with the value of each line at
x = 5 and at x = -1, computed here; each column has one value (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

LINES = [("3(x + 2) + 2(x - 1)", "{start}", lambda x: 3 * (x + 2) + 2 * (x - 1)),
         ("3x + 6 + 2x - 2", "{expand}", lambda x: 3 * x + 6 + 2 * x - 2),
         ("5x + 4", "{collect}", lambda x: 5 * x + 4)]
XS = [5, -1]


ALT = ("A table of three lines with the columns expression, step, x equal to 5 and x equal to minus 1. The start "
       "is 3 times the bracket x plus 2, plus 2 times the bracket x minus 1. Expand gives 3x plus 6 plus 2x minus "
       "2. Collect gives 5x plus 4. In the tinted columns every line has the value 29 and the value minus 1.")


@figure("s11-sam-chain", alt=ALT)
def tikz(_canvas) -> str:
    rows = [["{expression}", "{step}"] + [f"x = {num(x)}" for x in XS]]
    for e, s, f in LINES:
        rows.append([e, s] + [num(f(x)) for x in XS])
    for j, x in enumerate(XS):
        assert len({f(x) for _, _, f in LINES}) == 1
    shade = {(i, j) for i in range(1, 4) for j in (2, 3)}
    return table(0, 0, rows, [3.6, 1.6, 1.2, 1.2], shade=shade, head_col=False)
