"""S4, Chapter 5, fig:s4-lmul-col-four. Two products in columns with a one-digit number. (a) 6 x 1475 = 8850, with
the carried 3, 4 and 2 in the accent. (b) 4 x 307 = 1228: the 0 tens of 307 give 0, and the carried 2 tens are the
whole tens digit.

Method: long_mult() takes the carries from carries(); the program checks the products and the carries against the
text.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import carries, check, long_mult  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

check("6 x 1475", 6 * 1475, 8850)
check("4 x 307", 4 * 307, 1228)
check("carries 6 x 1475", carries(1475, 6), {1: "3", 2: "4", 3: "2"})
check("carries 4 x 307", carries(307, 4), {1: "2"})


@figure("s4-lmul-col-four", size=(WIDE, 2.0), panels=2, alt="Left: 6 times 1475 in columns, with the carried digits 3, 4 and 2 over the top number, and the answer 8850. Right: 4 times 307 in columns, with the carried 2 over the tens, and the answer 1228.")
def col_four(a, b):
    kid(a)
    kid(b)
    long_mult(a, 1475, 6, carries=carries(1475, 6))
    a.caption = "a carry in three places"
    long_mult(b, 307, 4, carries=carries(307, 4), ncols=4)
    b.caption = "a 0 in the top number"
