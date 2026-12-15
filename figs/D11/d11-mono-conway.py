"""D11, Chapter 3, fig:mono-conway. Conway's soldiers: the half plane, the target five rows up, and the weights.

The soldiers start on the squares at or below the line, the target T is five rows above the line, and a square at
taxicab distance d from T gets the weight x^d, where x = (sqrt 5 - 1)/2 satisfies x^2 + x = 1. The method: the
program checks the identity x^2 + x = 1, checks that the weights of the whole half plane add up to 1 (by the
closed form and by a long partial sum), and writes the distance d in each square of the drawn window.
"""

import math

from mhb.figlib import FULL, figure, tint

X = (math.sqrt(5) - 1) / 2
assert abs(X * X + X - 1) < 1e-12
TARGET = (0, 5)


def dist(col, row):
    return abs(col - TARGET[0]) + abs(row - TARGET[1])


CLOSED = X ** 5 / (1 - X) * (1 + X) / (1 - X)
PARTIAL = sum(X ** dist(cc, r) for cc in range(-200, 201) for r in range(-200, 1))
assert abs(CLOSED - 1) < 1e-12 and abs(PARTIAL - 1) < 1e-9

COLS = range(-5, 6)
ROWS = range(-2, 6)
ALT = ("A grid of 11 columns and 8 rows. The bottom three rows, below a thick line, are shaded and hold a dot in each "
       "square: the soldiers. The square five rows above the line in the middle column is marked T. Every square "
       "shows its taxicab distance to T, from 0 at T to 12 in the bottom corners.")

D = 0.3


@figure("d11-mono-conway", size=(FULL, 2.5), alt=ALT)
def conway(c):
    for cc in COLS:
        for r in ROWS:
            x, y = cc * D, r * D
            army = r <= 0
            target = (cc, r) == TARGET
            fill = tint("accent", 0.5) if target else (tint("accent", 0.82) if army else "white")
            c.polygon([(x, y), (x + D, y), (x + D, y + D), (x, y + D)], color="light", width=0.4, fill=fill)
            if target:
                c.label((x + D / 2, y + D / 2), r"T", pos="center", size="footnotesize")
            else:
                c.label((x + D / 2, y + D / 2), str(dist(cc, r)), pos="center", size="scriptsize",
                        color="ink" if army else "muted")
    x0, x1 = COLS[0] * D, (COLS[-1] + 1) * D
    c.segment((x0 - 0.1, D), (x1 + 0.1, D), color="ink", width=1.4)
    c.text((x1 + 0.15, D / 2 - 0.05), "soldiers", pos="right", size="footnotesize")
    c.text((x1 + 0.15, D + 0.1), "the line", pos="right", size="footnotesize")
