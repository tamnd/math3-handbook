"""G7, Chapter 11, fig:cubs-double-six. The double-six of the lines a_i and b_i.

The program computes the products of the classes: a_i and b_j meet exactly for i != j.
"""

import numpy as np

from mhb.figlib import figure

I = np.eye(6, dtype=int)
MEET = {(i, j) for i in range(6) for j in range(6) if int(I[i] @ (np.ones(6, dtype=int) - I[j])) == 1}
assert MEET == {(i, j) for i in range(6) for j in range(6) if i != j}
ALT = ("Two rows of six dots. The upper dots have the names a 1 to a 6 and the lower ones b 1 to b 6. Each upper dot is "
       "joined to the five lower dots that are not straight below it.")
STEP, H = 1.0, 1.9


@figure("g7-cubs-double-six", size=(4.6, 2.1), alt=ALT)
def double_six(cv):
    for i, j in sorted(MEET):
        cv.segment((STEP * i, H), (STEP * j, 0), color="accent", width=0.7)
    for i in range(6):
        cv.point((STEP * i, H), f"a_{i + 1}", pos="above", color="ink", r=2.6)
        cv.point((STEP * i, 0), f"b_{i + 1}", pos="below", color="ink", r=2.6)
