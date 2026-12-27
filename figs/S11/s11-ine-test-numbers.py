"""S11, Chapter 10, fig:ine-test-numbers. The numbers 0 to 6 tested in 2x + 1 < 9. The values of 2x + 1 are computed
and compared with 9; the shaded cells are the numbers that make the sentence true. The program asserts that they are
exactly the numbers less than 4."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

XS = list(range(0, 7))


ALT = ("A table for x from 0 to 6. The row of 2x plus 1 reads 1, 3, 5, 7, 9, 11, 13. The row that asks whether 2x "
       "plus 1 is less than 9 says yes in the tinted cells under 0, 1, 2 and 3, and no under 4, 5 and 6.")


@figure("s11-ine-test-numbers", alt=ALT)
def tikz(_canvas) -> str:
    vals = [2 * x + 1 for x in XS]
    truth = [v < 9 for v in vals]
    assert truth == [x < 4 for x in XS]
    rows = [["x"] + [str(x) for x in XS], ["2x + 1"] + [str(v) for v in vals],
            ["{is $2x + 1 < 9$?}"] + ["{yes}" if t else "{no}" for t in truth]]
    shade = {(2, j + 1) for j, t in enumerate(truth) if t}
    return table(0, 0, rows, [2.6] + [0.8] * len(XS), shade=shade)
