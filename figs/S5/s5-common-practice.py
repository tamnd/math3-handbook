"""S5, Chapter 6, fig:common-practice. Three squares, each a sum in one picture (shaded plus hatched): (a) 2 columns by
5 rows, the left column shaded and 2 cells of the right column hatched: 1/2 + 1/5; (b) 3 columns by 4 rows, the left
column shaded and 3 other cells hatched: 1/3 + 1/4; (c) 3 columns by 2 rows, 2 columns shaded and 1 other cell
hatched: 2/3 + 1/6.

Method: the program counts the cells and checks the sums 7/10, 7/12 and 5/6 of the solutions.
"""

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(__file__))
from _s5 import cells, kid, square  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

PANELS = [
    (5, 2, cells(range(5), range(1)), {(0, 1), (1, 1)}, F(1, 2), F(1, 5)),
    (4, 3, cells(range(4), range(1)), {(0, 1), (0, 2), (1, 1)}, F(1, 3), F(1, 4)),
    (2, 3, cells(range(2), range(2)), {(0, 2)}, F(2, 3), F(1, 6)),
]
for rows, cols, sh, ha, p, q in PANELS:
    n = rows * cols
    assert not (sh & ha) and F(len(sh), n) == p and F(len(ha), n) == q
assert [p + q for *_, p, q in PANELS] == [F(7, 10), F(7, 12), F(5, 6)]
S = 1.8


@figure("s5-common-practice", size=(FULL, 1.7), panels=3, alt="Three squares cut into equal cells, each with some cells shaded and some hatched: 2 columns by 5 rows, 3 columns by 4 rows, and 3 columns by 2 rows.")
def practice(a, b, c):
    for k, (rows, cols, sh, ha, _, _) in zip((a, b, c), PANELS):
        kid(k)
        k.caption = ""
        square(k, rows, cols, shade=sh, hatched=ha, w=S)
