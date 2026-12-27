"""S11, Chapter 2, fig:wri-less-table. The values of n - 5 and 5 - n for n = 0 to 8, computed by value_table. The
program asserts that they agree only at n = 5, which the table frames."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

NS = list(range(0, 9))


ALT = ("A table for n from 0 to 8. The row of n minus 5 reads minus 5, minus 4, minus 3, minus 2, minus 1, 0, 1, "
       "2, 3. The row of 5 minus n reads 5, 4, 3, 2, 1, 0, minus 1, minus 2, minus 3. The two zeros under n equal "
       "to 5 have a frame.")


@figure("s11-wri-less-table", alt=ALT)
def tikz(_canvas) -> str:
    code, vals = value_table([("n - 5", lambda n: n - 5), ("5 - n", lambda n: 5 - n)], NS, letter="n", first=1.4,
                             colw=0.75, mark_equal=True)
    assert [j for j in range(len(NS)) if vals[0][j] == vals[1][j]] == [5]
    return code
