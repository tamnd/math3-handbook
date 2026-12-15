"""F1, Chapter 7, fig:gauss-staircase. Two staircases of 1 + 2 + ... + n squares make an n by (n + 1) rectangle.

For n = 5 the first staircase has columns of 1, 2, 3, 4, 5 squares (shaded); the second is the same staircase turned
upside down, with columns of 5, 4, 3, 2, 1 squares. Together each column has n + 1 = 6 squares. The method: the
program lists the cells of both staircases, checks that they do not overlap and that together they fill the
5 by 6 rectangle, so that 2 (1 + ... + 5) = 30.
"""

from mhb.figlib import figure

N = 5
LOW = {(i, j) for i in range(N) for j in range(i + 1)}               # column i holds i + 1 squares, from the bottom
HIGH = {(i, j) for i in range(N) for j in range(i + 1, N + 1)}       # the rest of the column, N - i squares
assert not LOW & HIGH and len(LOW | HIGH) == N * (N + 1)
assert len(LOW) == len(HIGH) == N * (N + 1) // 2 == 15

ALT = ("A rectangle five squares wide and six squares high. The shaded squares form a staircase with columns of 1, "
       "2, 3, 4 and 5 squares from the bottom. The white squares above them form the same staircase upside down. A "
       "brace marks the width n = 5 and another the height n + 1 = 6.")


@figure("f1-gauss-staircase", size=(2.2, 2.3), alt=ALT)
def staircase(c):
    s = 0.32
    for (i, j) in LOW:
        c.polygon([(i * s, j * s), ((i + 1) * s, j * s), ((i + 1) * s, (j + 1) * s), (i * s, (j + 1) * s)],
                  fill="accent!30", color="ink", width=0.5)
    for (i, j) in HIGH:
        c.polygon([(i * s, j * s), ((i + 1) * s, j * s), ((i + 1) * s, (j + 1) * s), (i * s, (j + 1) * s)],
                  color="ink", width=0.5)
    c.brace((N * s, 0), (0, 0), "n = 5")
    c.brace((0, 0), (0, (N + 1) * s), "n + 1 = 6")
