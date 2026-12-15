"""S4, Chapter 5, fig:s4-lmul-turn. The same product two ways. (a) 46 x 25 with the rows 230 and 920. (b) 25 x 46
with the rows 150 and 1000. Both give 1150.

Method: long_mult() takes the rows from partials(); the program checks that both orders give 1150.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import check, long_mult, partials  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

check("46 x 25", partials(46, 25), [230, 920])
check("25 x 46", partials(25, 46), [150, 1000])
check("same", 46 * 25, 25 * 46)


@figure("s4-lmul-turn", size=(WIDE, 2.2), panels=2, alt="Left: 46 times 25 in columns, with the rows 230 and 920 and the product 1150. Right: 25 times 46 in columns, with the rows 150 and 1000 and the same product 1150.")
def turn(a, b):
    kid(a)
    kid(b)
    long_mult(a, 46, 25, ncols=4)
    a.caption = "46 times 25"
    long_mult(b, 25, 46, ncols=4)
    b.caption = "25 times 46"
