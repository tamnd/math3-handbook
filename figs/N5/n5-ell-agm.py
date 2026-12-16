"""N5, Chapter 13, fig:ell-agm.

The arithmetic-geometric mean of 1 and sqrt(2). Row n shows the interval [b_n, a_n] with a_0 = sqrt(2), b_0 = 1,
a_{n+1} = (a_n + b_n)/2 and b_{n+1} = sqrt(a_n b_n), for n = 0, 1, 2, 3, on a common number line from 0.95 to 1.45.
The intervals are nested and shrink fast: their lengths are 0.414, 0.018, 3.3e-5 and 1.2e-10, so the last row looks like
a single point, M(1, sqrt(2)) = 1.19814023.

The method: the program computes the rows, checks that each interval lies in the previous one, and checks the
lengths and the limit.
"""

import math

from mhb.figlib import FULL, figure

ROWS = [(math.sqrt(2), 1.0)]
for _ in range(3):
    a, b = ROWS[-1]
    ROWS.append(((a + b) / 2, math.sqrt(a * b)))
for (a0, b0), (a1, b1) in zip(ROWS, ROWS[1:]):
    assert b0 <= b1 <= a1 <= a0
LENGTHS = [a - b for a, b in ROWS]
assert abs(LENGTHS[1] - 0.0179) < 1e-4 and LENGTHS[2] < 4e-5 and LENGTHS[3] < 2e-10
assert abs(ROWS[3][0] - 1.19814023) < 1e-8
X0, X1, SX = 0.95, 1.45, 8.0

ALT = ("Four horizontal rows above a number line from 0.95 to 1.45. The top row is a bar from 1 to 1.414 with ends "
       "labelled b0 and a0. The next row is a short bar near 1.19 to 1.21. The last two rows are single dots at 1.198.")


def x(v):
    return (v - X0) * SX


@figure("n5-ell-agm", size=(FULL * 0.7, 1.9), alt=ALT)
def agm_fig(c):
    c.view(-0.5, x(X1) + 1.6, -0.75, 3.45)
    c.number_line(x(X0), x(X1), step=0.1 * SX, labels=False, over=0.15)
    for k, v in enumerate((1.0, 1.1, 1.2, 1.3, 1.4)):
        c.label((x(v), 0), f"{v:.1f}", pos="below", size="footnotesize", gap=3)
    for n, (a, b) in enumerate(ROWS):
        y = 3.0 - 0.8 * n
        c.helper((x(b), 0), (x(b), y)) if n == 0 else None
        c.segment((x(b), y), (x(a), y), color="accent", width=2.2)
        c.point((x(b), y), r=1.5)
        c.point((x(a), y), r=1.5)
        c.label((x(X1) + 0.3, y), f"n = {n}", pos="right", size="footnotesize")
    c.label((x(ROWS[0][1]), 3.0), "b_0", pos="above")
    c.label((x(ROWS[0][0]), 3.0), "a_0", pos="above")
    c.helper((x(ROWS[3][0]), 0), (x(ROWS[3][0]), 0.6))
