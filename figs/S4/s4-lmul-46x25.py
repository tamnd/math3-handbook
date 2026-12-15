"""S4, Chapter 5, fig:s4-lmul-46x25. 46 x 25 in two rows. (a) The grid cut only across: 20 rows of 46 hold 920, and
5 rows of 46 hold 230. (b) The long multiplication: the first row is 46 x 5 = 230, the second row is 46 x 20 = 920
with its 0 in the accent, and the sum is 1150.

Method: partials(46, 25) gives the rows [230, 920]; area() and long_mult() draw them; the program checks that the
rows of (a) and (b) are the same numbers and that they add to 46 x 25.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import area, check, long_mult, partials  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

ROWS = partials(46, 25)
check("rows", ROWS, [230, 920])


@figure("s4-lmul-46x25", size=(WIDE, 2.5), panels=2, ratios=(1.3, 1), share=False, alt="Left: a grid for 46 times 25 cut into two rows, 20 rows of 46 is 920 and 5 rows of 46 is 230. Right: the long multiplication of 46 by 25, with the rows 230 and 920, the 0 of 920 marked, and the sum 1150.")
def m46x25(a, b):
    kid(a)
    kid(b)
    g = area(a, [46], [20, 5], [2.6], [1.5, 0.6])
    check("grid rows", [g["cells"][(1, 0)][1], g["cells"][(0, 0)][1]], ROWS)
    a.caption = "two rows"
    long_mult(b, 46, 25)
    b.caption = "in columns"
