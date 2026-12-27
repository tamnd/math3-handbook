"""S11, Chapter 1, fig:let-match-table. The table of values of 3n + 1 for the match pattern, with the step of 3 from each column to the
next."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

NS = [1, 2, 3, 4, 5, 6]


ALT = ("A table of the number of squares n from 1 to 6. The row of matches reads 4, 7, 10, 13, 16, 19. A curved "
       "arrow marked plus 3 goes from each number of matches to the next.")


@figure("s11-let-match-table", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("{matches}", lambda n: 3 * n + 1)], NS, letter="{squares $n$}", first=2.2, colw=1.0)
    out = code
    for j in range(len(NS) - 1):
        assert vals[0][j + 1] - vals[0][j] == 3
        x0 = 2.2 + j * 1.0 + 0.5
        out += f"\\draw[accent, line width=0.6pt, -{{Stealth[length=4pt]}}] ({x0:.2f},-1.15) to[bend right=50] ({x0 + 1.0:.2f},-1.15);\n"
        out += text(x0 + 0.5, -1.55, "$+3$", size="\\small")
    return out
