"""D3, Chapter 10, fig:gmx-dominoes. The eight domino tilings of the 2 x 5 board, and one of the 36 tilings of the
4 x 4 board with the perfect matching of the grid graph that it gives.

The method: the program lists the tilings of a board by backtracking (cover the first empty cell by a domino to its
right or below it), checks that the 2 x 5 board has 8 tilings and the 4 x 4 board 36, and checks that the dominoes
of the chosen 4 x 4 tiling are edges of the grid graph that cover each cell once.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402
from digkit import dot  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402


def tilings(rows, cols):
    out = []

    def go(free, acc):
        if not free:
            out.append(list(acc))
            return
        r, c = min(free)
        for q in ((r, c + 1), (r + 1, c)):
            if q in free:
                acc.append(((r, c), q))
                go(free - {(r, c), q}, acc)
                acc.pop()

    go(frozenset((r, c) for r in range(rows) for c in range(cols)), [])
    return out


T25 = tilings(2, 5)
T44 = tilings(4, 4)
assert len(T25) == 8 and len(T44) == 36
PICK = T44[17]
CELLS = {(r, c) for r in range(4) for c in range(4)}
GRID = [((r, c), (r, c + 1)) for r, c in CELLS if c < 3] + [((r, c), (r + 1, c)) for r, c in CELLS if r < 3]
assert all(d in GRID for d in PICK) and sorted(x for d in PICK for x in d) == sorted(CELLS)
assert len({d[0][0] == d[1][0] for d in PICK}) == 2

ALT = ("Left: eight boards of two rows and five columns in four rows of two, each cut into five dominoes. Right: a "
       "board of four rows and four columns cut into eight dominoes, with a dot at the center of each cell, light "
       "lines between neighbouring dots and a colored line inside each domino.")

PAD = 0.09


def domino(c, ox, oy, d, color):
    (r0, c0), (r1, c1) = d
    x0, x1 = ox + min(c0, c1) + PAD, ox + max(c0, c1) + 1 - PAD
    y0, y1 = oy - max(r0, r1) - 1 + PAD, oy - min(r0, r1) - PAD
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="ink", width=style.VECTOR, fill=color)


def centre(ox, oy, cell):
    return (ox + cell[1] + 0.5, oy - cell[0] - 0.5)


@figure("d3-gmx-dominoes", size=(5.0, 2.6), panels=2, ratios=(1.5, 1.0), share=False, alt=ALT)
def dominoes(a, b):
    for k, t in enumerate(T25):
        ox, oy = 6.6 * (k % 2), -2.6 * (k // 2)
        for d in t:
            horiz = d[0][0] == d[1][0]
            domino(a, ox, oy, d, "series1!25" if horiz else "series2!25")
    for d in PICK:
        domino(b, 0.0, 0.0, d, "series1!15" if d[0][0] == d[1][0] else "series2!15")
    for p, q in GRID:
        if (p, q) not in PICK:
            edge(b, centre(0, 0, p), centre(0, 0, q), color="light", width=0.7)
    for p, q in PICK:
        edge(b, centre(0, 0, p), centre(0, 0, q), color="series1" if p[0] == q[0] else "series2",
             width=style.CURVE)
    for cell in CELLS:
        dot(b, centre(0, 0, cell), r=1.9)
