"""S12, Chapter 7, fig:sqr-negative. Squaring as arrows from one number line to another: each number x from -3 to 3
on the top line goes to its square on the bottom line. The arrows from -3 and 3 meet at 9, and the arrows from -2
and 2 meet at 4.

Method: the bottom line has the squares 0 to 9 at one unit each; the top line has the numbers -3 to 3 at 1.5 units
each, centred over the bottom line. The code checks that x and -x always go to the same point, and that no arrow
ends to the left of 0.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import ruler  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

XS = [-3, -2, -1, 0, 1, 2, 3]
TOP, BOT = 2.2, 0.0
U = 1.5
CX = 4.5


def top(x):
    return CX + U * x


ends = {x: x * x for x in XS}
assert all(ends[x] == ends[-x] for x in XS)
assert min(ends.values()) == 0


@figure("s12-sqr-negative", size=(WIDE, 2.0), alt="Two number lines. The top line shows the numbers from minus 3 to 3. Arrows go from each number to its square on the bottom line, which shows 0 to 9. The arrows from minus 3 and from 3 both end at 9, and the arrows from minus 2 and from 2 both end at 4.")
def negative(c):
    ruler(c, top(-3.4), top(3.4), TOP, [top(x) for x in XS], [str(x) for x in XS], above=True)
    ruler(c, -0.4, 9.4, BOT, list(range(10)), [str(k) for k in range(10)])
    for x in XS:
        hot = abs(x) == 3
        c.arrow((top(x), TOP - 0.12), (ends[x], BOT + 0.12), color="accent" if hot else "muted",
                width=0.9 if hot else 0.6)
    c.text((top(3.4) + 0.3, TOP), "x", pos="right", math=True)
    c.text((9.7, BOT), "x^2", pos="right", math=True)
