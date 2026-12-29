"""G26, Chapter 7, fig:alfe-poset. A poset on six elements and two of its linear extensions.

The order on {0, ..., 5} has 0 < 1 < 2, 3 < 4 < 5 and 0 < 4. Panel (a): its diagram, with a line from a up to b when
b covers a. Panel (b): the extensions 0, 3, 4, 1, 5, 2 and 0, 1, 3, 2, 4, 5 as rows of boxes under the places 1 to 6,
with the element 4 marked. The program lists all 720 orders, keeps the 16 linear extensions, and checks the numbers
N_i = 0, 0, 6, 6, 4, 0 for z = 4 and 0, 4, 6, 4, 2, 0 for z = 1, and that the two rows are extensions.
"""

import itertools

from mhb.figlib import FULL, figure

COVERS = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 4)]
LESS = {(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 4), (0, 5)}


def is_ext(seq):
    place = {e: i for i, e in enumerate(seq)}
    return all(place[a] < place[b] for a, b in LESS)


EXTS = [s for s in itertools.permutations(range(6)) if is_ext(s)]
assert len(EXTS) == 16


def counts(z):
    return [sum(1 for s in EXTS if s.index(z) == i) for i in range(6)]


assert counts(4) == [0, 0, 6, 6, 4, 0] and counts(1) == [0, 4, 6, 4, 2, 0]
ROWS = [(0, 3, 4, 1, 5, 2), (0, 1, 3, 2, 4, 5)]
assert all(r in EXTS for r in ROWS) and [r.index(4) + 1 for r in ROWS] == [3, 5]

POS = {0: (0.0, 0.0), 1: (0.0, 1.0), 2: (0.0, 2.0), 3: (1.4, 0.0), 4: (1.4, 1.0), 5: (1.4, 2.0)}

ALT = ("Two panels. Left: six dots in two columns; the left column is 0, 1, 2 from bottom to top and the right "
       "column is 3, 4, 5, with lines up each column and a line from 0 up to 4. Right: the places 1 to 6 in a row, "
       "and under them two rows of boxes with 0 3 4 1 5 2 and 0 1 3 2 4 5; the box with 4 is shaded, in place 3 in "
       "the first row and in place 5 in the second.")


@figure("g26-alfe-poset", size=(FULL, 1.9), panels=2, share=False, ratios=(0.55, 1.45), alt=ALT)
def poset(left, right):
    left.view(-0.6, 2.0, -0.45, 2.45)
    for a, b in COVERS:
        left.segment(POS[a], POS[b], color="ink")
    for e, p in POS.items():
        left.point(p, str(e), pos="left" if p[0] == 0 else "right", r=2.0)
    right.view(-1.3, 6.3, -0.4, 2.9)
    for i in range(6):
        right.label((i + 0.5, 2.55), str(i + 1), pos="center", color="muted")
    right.text((-0.15, 2.55), "place", pos="left", color="muted")
    for r, row in enumerate(ROWS):
        y = 1.45 - 1.1 * r
        for i, e in enumerate(row):
            sq = [(i + 0.08, y), (i + 0.92, y), (i + 0.92, y + 0.8), (i + 0.08, y + 0.8)]
            if e == 4:
                right.region(sq, color="accent", k=0.5, edge="accent")
            else:
                right.polygon(sq, color="ink", width=0.6)
            right.label((i + 0.5, y + 0.4), str(e), pos="center")
