"""N3, Chapter 6, fig:mcon-letters.

The letters T, O and X as sets of the plane made of segments and a circle. The hollow point is removed. Removing the
middle point of T leaves three pieces, removing any point of O leaves one piece, and removing the crossing point of
X leaves four pieces. The pieces are drawn in different colours.

The method: the program builds each letter from its strokes and checks that the hollow point is the common end of
the strokes of T and of X.
"""

import math

from mhb.figlib import FULL, figure

T_JOIN = (0.0, 1.0)
T_ARMS = [((-0.6, 1.0), T_JOIN), ((0.6, 1.0), T_JOIN), ((0.0, -0.2), T_JOIN)]
O_C, O_R = (2.0, 0.4), 0.6
X_C = (4.0, 0.4)
X_ARMS = [((X_C[0] + 0.6 * sx, X_C[1] + 0.6 * sy), X_C) for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
for p, q in T_ARMS:
    assert q == T_JOIN
for p, q in X_ARMS:
    assert q == X_C
COLS = ("series1", "series2", "series3", "series4")
ALT = ("Three letters drawn with thick strokes. In T, a hollow point at the top junction, and the three arms in three "
       "colours. In O, a circle in one colour with a hollow point on it. In X, a hollow point at the crossing, and the "
       "four arms in four colours.")


@figure("n3-mcon-letters", size=(FULL * 0.7, 1.6), alt=ALT)
def letters(c):
    c.view(-0.9, 4.9, -0.45, 1.3)
    for (p, q), col in zip(T_ARMS, COLS):
        c.segment(p, q, color=col, width=2.0)
    c.point(T_JOIN, hollow=True, r=2.2)
    c.circle(O_C, O_R, color="series1", width=2.0)
    c.point((O_C[0], O_C[1] + O_R), hollow=True, r=2.2)
    for (p, q), col in zip(X_ARMS, COLS):
        c.segment(p, q, color=col, width=2.0)
    c.point(X_C, hollow=True, r=2.2)
    assert math.isclose(math.dist(X_ARMS[0][0], X_C), 0.6 * math.sqrt(2))
