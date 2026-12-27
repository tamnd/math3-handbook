"""S11, Chapter 7, fig:bot-table. Ana has 3x + 4 euros and Ben has x + 10 euros after x weeks. The rows and
their difference are computed; the difference grows by 2 each week and is 0 at x = 3 (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

XS = list(range(0, 7))


ALT = ("A table for the weeks x from 0 to 6. The row of Ana, 3x plus 4, reads 4, 7, 10, 13, 16, 19, 22. The row of "
       "Ben, x plus 10, reads 10, 11, 12, 13, 14, 15, 16. The row Ana minus Ben reads minus 6, minus 4, minus 2, "
       "0, 2, 4, 6. The column of week 3 is tinted.")


@figure("s11-bot-table", alt=ALT)
def tikz(_canvas) -> str:
    ana = [3 * x + 4 for x in XS]
    ben = [x + 10 for x in XS]
    diff = [p - q for p, q in zip(ana, ben)]
    assert diff.index(0) == 3 and all(diff[i + 1] - diff[i] == 2 for i in range(len(XS) - 1))
    rows = [["{weeks } x"] + [num(x) for x in XS], ["{Ana } 3x + 4"] + [num(v) for v in ana],
            ["{Ben } x + 10"] + [num(v) for v in ben], ["{Ana minus Ben}"] + [num(v) for v in diff]]
    rows[0][0] = "{weeks $x$}"
    rows[1][0] = "{Ana: $3x + 4$}"
    rows[2][0] = "{Ben: $x + 10$}"
    j = XS.index(3) + 1
    shade = {(i, j) for i in range(1, 4)}
    return table(0, 0, rows, [2.7] + [0.85] * len(XS), shade=shade)
