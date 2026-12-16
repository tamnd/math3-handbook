"""F3, Chapter 9, fig:club-diagonal. The diagonal intersection as a table.

Rows alpha = 0..6, columns xi = 0..9. A dot marks xi in X_alpha. Only the cells with alpha < xi count; they form the
shaded staircase. A column is in the diagonal intersection when each of its counted cells has a dot.
"""

from mhb.figlib import FULL, figure

ROWS, COLS = 7, 10
MISS = {(3, 1), (5, 2), (6, 4), (8, 0), (9, 6), (1, 3), (2, 5), (4, 4), (0, 2)}
DELTA = [x for x in range(COLS) if all((x, a) not in MISS for a in range(min(x, ROWS)))]
assert DELTA == [0, 1, 2, 4, 7]

STAIR = [(0.5, -0.5), (COLS - 0.5, -0.5), (COLS - 0.5, ROWS - 0.5)]
for x in range(ROWS - 1, 0, -1):
    STAIR += [(x + 0.5, x + 0.5), (x + 0.5, x - 0.5)]
STAIR += [(0.5, 0.5)]

ALT = ("A table with seven rows X_0 to X_6, from the bottom, and ten columns xi = 0 to 9. A shaded staircase covers the "
       "cells with alpha less than xi. Most cells have a dot; a few have none. The columns 0, 1, 2, 4 and 7 have a dot "
       "in each shaded cell, and their labels are in colour: they are in the diagonal intersection. Missing dots "
       "outside the staircase do not matter.")


@figure("f3-club-diagonal", size=(FULL * 0.75, 2.6), alt=ALT)
def diagonal(c):
    c.region(STAIR, edge="muted", width=0.4)
    for a in range(ROWS):
        c.label((-0.9, a), rf"X_{a}", pos="center", size="scriptsize")
        for x in range(COLS):
            if (x, a) not in MISS:
                c.point((x, a), r=1.3, color="ink")
    for x in range(COLS):
        on = x in DELTA
        c.label((x, -1.0), str(x), pos="center", size="scriptsize", color="accent" if on else "ink")
    c.label((COLS / 2 - 0.5, -1.7), r"\xi", pos="center", size="footnotesize")
