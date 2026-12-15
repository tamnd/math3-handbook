"""S4, Chapter 5, fig:s4-lmul-4836x27. Two long multiplications by a two-digit number. (a) 4836 x 27: the rows are
4836 x 7 = 33852 and 4836 x 20 = 96720, and the product is 130572. (b) 305 x 42: the rows are 305 x 2 = 610 and
305 x 40 = 12200, and the product is 12810. The zeros that hold a place are in the accent.

Method: long_mult() takes its rows from partials(); the program checks them and the products against the text.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_lmul import check, long_mult, partials  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

check("rows 4836 x 27", partials(4836, 27), [33852, 96720])
check("4836 x 27", 4836 * 27, 130572)
check("rows 305 x 42", partials(305, 42), [610, 12200])
check("305 x 42", 305 * 42, 12810)


@figure("s4-lmul-4836x27", size=(WIDE, 2.6), panels=2, ratios=(1.2, 1), alt="Left: 4836 times 27 in columns, with the rows 33852 and 96720 and the product 130572. Right: 305 times 42 in columns, with the rows 610 and 12200 and the product 12810.")
def m4836(a, b):
    kid(a)
    kid(b)
    long_mult(a, 4836, 27, cw=0.5)
    a.caption = "four digits times two"
    long_mult(b, 305, 42, cw=0.5)
    b.caption = "a 0 inside the top number"
