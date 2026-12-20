"""F5, Chapter 10, fig:ahier-ordinals. The lexicographic order on N x N, carried to N by the pairing function.

Column a holds the pairs (a, b) for b = 0, ..., 4, labelled with their codes pi(a, b); the arrows go up each column
and from the top of a column to the bottom of the next. The program checks that the order of the pairs is the
lexicographic one and that it is not the order of the codes: (0, 1) comes before (1, 0), and pi(0, 1) = 2 is larger
than pi(1, 0) = 1.
"""

from f5kit import pair

from mhb.figlib import FULL, figure, tint

COLS, ROWS = 4, 5
PAIRS = sorted((a, b) for a in range(COLS) for b in range(ROWS))
assert PAIRS[:ROWS] == [(0, b) for b in range(ROWS)] and PAIRS[ROWS] == (1, 0)
assert (0, 1) < (1, 0) and pair(0, 1) == 2 > pair(1, 0) == 1

ALT = ("Four columns of five dots. Column a holds the pairs (a, 0) to (a, 4), each labelled with its code: column 0 "
       "has 0, 2, 5, 9, 14, column 1 has 1, 4, 8, 13, 19. Arrows go up each column, and a long arrow goes from the "
       "top of each column to the bottom of the next. Dots above each column mark that it goes on for ever.")
assert [pair(0, b) for b in range(ROWS)] == [0, 2, 5, 9, 14] and [pair(1, b) for b in range(ROWS)] == [1, 4, 8, 13, 19]

DX, DY = 2.0, 0.5


@figure("f5-ahier-ordinals", size=(FULL * 0.7, 2.0), alt=ALT)
def ordinals(c):
    c.view(-0.8, 7.0, -0.75, 3.2)
    for a in range(COLS):
        x = a * DX
        c.label((x, -0.3), rf"a = {a}", pos="below", size="scriptsize", color="muted")
        for b in range(ROWS):
            c.point((x, b * DY), color="accent" if b == 0 else "ink")
            c.label((x + 0.12, b * DY), str(pair(a, b)), pos="right", size="scriptsize")
            if b:
                c.arrow((x, (b - 1) * DY + 0.08), (x, b * DY - 0.08), width=0.4, color="muted")
        c.label((x, ROWS * DY - 0.1), r"\vdots", pos="center", size="footnotesize", color="muted")
        if a < COLS - 1:
            c.arrow((x + 0.05, ROWS * DY + 0.6), (x + DX - 0.1, 0.12), color=tint("accent", 0.4), width=0.4)
