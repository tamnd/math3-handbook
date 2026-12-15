"""S6, Chapter 1, fig:tenth-count. A hundred square with 35 cells shaded, counted in two ways. Under the 3 full columns
the running counts 10, 20 and 30 are written; the 5 cells of the fourth column are numbered 31 to 35. Words on the right
say 3 tenths, 5 hundredths and 35 hundredths in all.

Method: hundred_square(35); the counts are 10 * (j + 1) under column j and 31..35 beside the cells, so the last
number is 3 * 10 + 5 = 35.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import hundred_square, kid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

T, H = 3, 5
W = 3.0
assert 10 * T + H == 35


@figure("s6-tenth-count", size=(WIDE, 2.6), alt="A hundred square with 3 columns and 5 more cells shaded. The columns are counted 10, 20, 30 and the extra cells 31 to 35. Words say 3 tenths and 5 hundredths, 35 hundredths in all.")
def count(c):
    kid(c)
    s = hundred_square(c, 10 * T + H, w=W)
    for j in range(T):
        c.label(((j + 0.5) * s, -0.05), str(10 * (j + 1)), pos="below", size="small", gap=1.0)
    for i in range(H):
        c.label(((T + 0.5) * s, W - (i + 0.5) * s), str(10 * T + i + 1), pos="center", size="scriptsize")
    x = W + 0.4
    for k, line in enumerate(("3 full columns: 3 tenths,", "that is 30 hundredths.", "5 more cells: 5 hundredths.",
                              "In all: 35 hundredths, 0.35.")):
        c.text((x, W - 0.5 - 0.45 * k), line, pos="right", size="normalsize")
