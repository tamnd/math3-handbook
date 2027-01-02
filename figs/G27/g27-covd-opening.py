"""G27, Chapter 4, fig:covd-opening. A wall of bricks against a grid of squares.

(a) Four rows of bricks of width 1 and height 1/2 on [0, 4] x [0, 2]; each odd row is shifted by 1/2, and the bricks
are cut at the ends of the wall. A brick that starts at x = a has the colour 2a mod 3, as in Section 4.6. (b) Squares
of side 1/2 on the same rectangle. The program counts, at each point of the grid of step 1/4, how many closed bricks
or squares contain it. All corners lie on this grid, so the counts are exact. It checks the maxima 3 and 4, marks the
points where they are reached, and checks that two bricks of one colour do not meet.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure, tint

LEN, ROWS, HEIGHT = Fraction(4), 4, Fraction(1, 2)
COLOURS = ["series1", "series2", "series3"]


def wall():
    out = []
    for j in range(ROWS):
        a = -Fraction(1, 2) if j % 2 else Fraction(0)
        while a < LEN:
            out.append((max(a, Fraction(0)), min(a + 1, LEN), j * HEIGHT, (j + 1) * HEIGHT, int(2 * a) % 3))
            a += 1
    return out


BRICKS = wall()
SQUARES = [(Fraction(i, 2), Fraction(i + 1, 2), Fraction(k, 2), Fraction(k + 1, 2), (i + k) % 2)
           for i in range(8) for k in range(4)]
GRID = [(Fraction(i, 4), Fraction(k, 4)) for i in range(17) for k in range(9)]


def count(p, boxes):
    return sum(1 for (x0, x1, y0, y1, _) in boxes if x0 <= p[0] <= x1 and y0 <= p[1] <= y1)


def meet(b, c):
    return b[0] <= c[1] and c[0] <= b[1] and b[2] <= c[3] and c[2] <= b[3]


WALL_MAX = max(count(p, BRICKS) for p in GRID)
GRID_MAX = max(count(p, SQUARES) for p in GRID)
assert WALL_MAX == 3 and GRID_MAX == 4
assert all(count(p, BRICKS) >= 1 for p in GRID)
assert not any(b[4] == c[4] and meet(b, c) for b, c in itertools.combinations(BRICKS, 2))
THREE = [p for p in GRID if count(p, BRICKS) == 3]
FOUR = [p for p in GRID if count(p, SQUARES) == 4]
assert len(THREE) == 21 and len(FOUR) == 21

ALT = ("Two panels. (a) A wall of four rows of bricks in three colours. Each row is shifted by half a brick against "
       "the row below, and bricks of one colour do not touch. Dots mark the corners of bricks inside the wall, where "
       "three bricks meet. (b) A grid of squares in two shades on the same rectangle. Dots mark the inner corners, "
       "where four squares meet.")


def rect(b):
    x0, x1, y0, y1 = (float(t) for t in b[:4])
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


@figure("g27-covd-opening", size=(FULL * 0.95, 1.3), panels=2, alt=ALT)
def plot(a, b):
    for br in BRICKS:
        a.path(rect(br), color="ink", width=0.6, closed=True, fill=tint(COLOURS[br[4]], 0.7))
    for p in THREE:
        a.point((float(p[0]), float(p[1])), r=1.5)
    for sq in SQUARES:
        b.path(rect(sq), color="ink", width=0.6, closed=True, fill=tint("muted", 0.75 if sq[4] else 0.9))
    for p in FOUR:
        b.point((float(p[0]), float(p[1])), r=1.5)
    for c in (a, b):
        c.view(-0.1, 4.1, -0.1, 2.1)
