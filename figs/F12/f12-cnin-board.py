"""F12, Chapter 5, fig:cnin-board. Problem 1 of the chapter fangcheng of the Nine Chapters (Mikami 1913, p. 18) on a
counting board: one column for each condition, the first condition on the right, and the measures at the foot. Left:
the board as set up. Right: the board after the first move, which multiplies the other two columns by the top entry 3
of the right column and takes away the right column. The program does the move and checks both boards against the
answer x = 37/4, y = 17/4, z = 11/4."""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

# Columns from left to right: third, second and first condition; entries from top to bottom.
SET_UP = [(1, 2, 3, 26), (2, 3, 1, 34), (3, 2, 1, 39)]


def clear_top(col, pivot):
    """Multiply col by the top entry of pivot and take away pivot times the top entry of col."""
    return tuple(pivot[0] * a - col[0] * p for a, p in zip(col, pivot))


RIGHT = SET_UP[2]
AFTER = [clear_top(SET_UP[0], RIGHT), clear_top(SET_UP[1], RIGHT), RIGHT]
assert AFTER == [(0, 4, 8, 39), (0, 5, 1, 24), (3, 2, 1, 39)]
X = (Fraction(37, 4), Fraction(17, 4), Fraction(11, 4))
for board in (SET_UP, AFTER):
    for col in board:
        assert sum(a * x for a, x in zip(col[:3], X)) == col[3]
        assert math.isclose(sum(a * float(x) for a, x in zip(col[:3], X)), col[3])

W, H = 0.9, 0.55
GAP = 4.5
ROWS = ["first class", "second class", "third class", "measures"]


def cell(j, i, x0):
    """The lower left corner of the cell in column j and row i (row 0 at the top) of the board that starts at x0."""
    return (x0 + j * W, (3 - i) * H)


ALT = ("Two counting boards side by side, each with three columns and four rows. The rows are, from the top, the "
       "first, second and third class of grain, then the measures. On the left board the columns read, from left to "
       "right, 1, 2, 3, 26; then 2, 3, 1, 34; then 3, 2, 1, 39. The right column is shaded. On the right board, after "
       "the first move, the columns read 0, 4, 8, 39; then 0, 5, 1, 24; then 3, 2, 1, 39. An arrow goes from the left "
       "board to the right board.")


@figure("f12-cnin-board", size=(4.25, 1.75), aspect="equal", alt=ALT)
def draw(c):
    for x0, board in ((0.0, SET_UP), (GAP, AFTER)):
        lo = cell(2, 3, x0)
        c.region([lo, (lo[0] + W, lo[1]), (lo[0] + W, 4 * H), (lo[0], 4 * H)], color="series1")
        for j, col in enumerate(board):
            for i, v in enumerate(col):
                x, y = cell(j, i, x0)
                c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], color="muted", width=style.CONSTR)
                c.text((x + W / 2, y + H / 2), str(v), size="small")
        c.segment((x0, H), (x0 + 3 * W, H), color="ink", width=style.VECTOR)
    for i, name in enumerate(ROWS):
        x, y = cell(0, i, 0.0)
        c.text((x - 0.08, y + H / 2), name, pos="left", size="footnotesize")
    c.arrow((3 * W + 0.25, 2 * H), (GAP - 0.25, 2 * H), color="ink", width=style.VECTOR)
    c.text(((3 * W + GAP) / 2, 2 * H), "first move", pos="above", size="footnotesize")
