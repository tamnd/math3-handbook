"""S4, Chapter 7, fig:s4-ord-two-paths. Two ways to work out 5 + 3 x 4 with number machines: (a) from left to right,
5 + 3 = 8 and then 8 x 4 = 32; (b) the product first, 3 x 4 = 12 and then 12 + 5 = 17.

Method: the numbers on the belts are computed step by step from the tokens of the expression; the code checks that
path (a) gives the left to right value 32 and path (b) the value 17 of the usual order.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_ord import left_to_right, value  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid, machine  # noqa: E402

TOKS = ["5", "+", "3", "x", "4"]
A = [5, 5 + 3, (5 + 3) * 4]
B = [3, 3 * 4, 3 * 4 + 5]
assert A[-1] == left_to_right(TOKS) == 32
assert B[-1] == value(TOKS) == 17


@figure("s4-ord-two-paths", size=(FULL, 1.35), panels=2, alt="Two rows of number machines. In the first row 5 goes into a machine that adds 3 and gives 8, then a machine that multiplies by 4 and gives 32. In the second row 3 goes into a machine that multiplies by 4 and gives 12, then a machine that adds 5 and gives 17.")
def two_paths(a, b):
    kid(a)
    kid(b)
    machine(a, ["+3", "\\times 4"], [str(v) for v in A], w=1.3, gap=1.1)
    a.caption = "add first"
    machine(b, ["\\times 4", "+5"], [str(v) for v in B], w=1.3, gap=1.1)
    b.caption = "multiply first"
