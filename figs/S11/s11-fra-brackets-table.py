"""S11, Chapter 8, fig:fra-brackets-table. The values of 3(x - 2) and 2(x + 1). They agree only at x = 8, the solution of 3(x - 2) = 2(x + 1)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = [5, 6, 7, 8, 9, 10]


ALT = ("A table for x from 5 to 10. The row of 3 times the bracket x minus 2 reads 9, 12, 15, 18, 21, 24. The row "
       "of 2 times the bracket x plus 1 reads 12, 14, 16, 18, 20, 22. The two values 18 under x equal to 8 have a "
       "frame.")


@figure("s11-fra-brackets-table", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("3(x - 2)", lambda x: 3 * (x - 2)), ("2(x + 1)", lambda x: 2 * (x + 1))], XS,
                             first=1.9, colw=0.9, mark_equal=True)
    assert [x for x, a, b in zip(XS, *vals) if a == b] == [8]
    return code
