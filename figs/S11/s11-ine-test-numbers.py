"""S11, Chapter 10, fig:ine-test-numbers. The numbers 0 to 6 tested in 2x + 1 < 9. The values of 2x + 1 are computed
and compared with 9; the shaded cells are the numbers that make the sentence true. The program asserts that they are
exactly the numbers less than 4."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

XS = list(range(0, 7))


def tikz() -> str:
    vals = [2 * x + 1 for x in XS]
    truth = [v < 9 for v in vals]
    assert truth == [x < 4 for x in XS]
    rows = [["x"] + [str(x) for x in XS], ["2x + 1"] + [str(v) for v in vals],
            ["{is $2x + 1 < 9$?}"] + ["{yes}" if t else "{no}" for t in truth]]
    shade = {(2, j + 1) for j, t in enumerate(truth) if t}
    return table(0, 0, rows, [2.6] + [0.8] * len(XS), shade=shade)
