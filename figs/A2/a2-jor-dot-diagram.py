"""A2, Chapter 6, fig:jor-dot-diagram. The dot diagram of a nilpotent N with chains of lengths 4, 2 and 1.

The columns have 4, 2 and 1 dots, so n = 7. The method: the program builds N = N_4 + N_2 + N_1, computes the
ranks r_0, ..., r_4 = 7, 4, 2, 1, 0 of its powers, and checks that row k of the diagram has r_{k-1} - r_k dots.
"""

import numpy as np

from mhb.figlib import WIDE, figure

COLS = (4, 2, 1)
n = sum(COLS)
N = np.zeros((n, n), dtype=int)
at = 0
for k in COLS:
    for i in range(k - 1):
        N[at + i, at + i + 1] = 1
    at += k
R = [np.linalg.matrix_rank(np.linalg.matrix_power(N, k)) for k in range(5)]
ROWS = [R[k - 1] - R[k] for k in range(1, 5)]
assert R == [7, 4, 2, 1, 0] and ROWS == [3, 2, 1, 1]
assert ROWS == [sum(1 for c in COLS if c >= k) for k in range(1, 5)]

ALT = ("A dot diagram with three columns of 4, 2 and 1 dots, aligned at the top. The rows hold 3, 2, 1 and 1 dots. "
       "At the right of each row k is the number r sub k minus 1 minus r sub k, and above the columns are the chain "
       "lengths 4, 2 and 1. An arrow on the left shows that N moves each dot up one row.")


@figure("a2-jor-dot-diagram", size=(WIDE, 1.75), alt=ALT)
def dot_diagram(c):
    dx, dy = 0.7, 0.55
    for j, k in enumerate(COLS):
        for i in range(k):
            c.point((j * dx, -i * dy), r=2.6, color="accent")
        c.label((j * dx, 0), str(k), pos="above", gap=8, color="muted")
    for i, cnt in enumerate(ROWS):
        y = -i * dy
        c.label((2 * dx + 0.55, y), rf"\text{{row }}{i + 1}\colon\ r_{i} - r_{i + 1} = {R[i]} - {R[i + 1]} = {cnt}",
                pos="right", size="footnotesize")
    c.arrow((-0.55, -3 * dy), (-0.55, -0.3 * dy), label="N", pos="left", at=0.5)
