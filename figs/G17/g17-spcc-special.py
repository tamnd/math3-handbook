"""G17, Chapter 11, fig:spcc-special.

Six squares i x j in the product of two graphs with two vertices and the edges 1, 3, 5 and 2, 4, 6. The program lays them out
in a row of steps, computes from the place of each side which edge it is, and checks that each of the 12 edges is a side of
exactly two squares. The hyperplanes that cross give the graph on the right.
"""

import math
from collections import Counter

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

STAIRS = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)]
ACROSS, UP = (1, 3, 5, 1), (2, 4, 6)                 # the horizontal edge of a column, the upright edge of a row
SQUARES = [(ACROSS[x], UP[y]) for x, y in STAIRS]
assert SQUARES == [(1, 2), (3, 2), (3, 4), (5, 4), (5, 6), (1, 6)]
COLOR = {1: "series1", 2: "series2", 3: "series3", 4: "series4", 5: "series5", 6: "accent"}
W = 1.15                                             # the width of a square, its height is 1


def sides(x, y):
    """The sides of the square in this place: (number, copy, start, end, where). A line with an even number is over the
    first vertex of the other graph. In an odd column the arrow runs to the left, in an odd row down."""
    out = []
    for line in (y, y + 1):
        p, q = (x, line), (x + 1, line)
        out.append((ACROSS[x], line % 2, *((p, q) if x % 2 == 0 else (q, p)), "below" if line == y else "above"))
    for line in (x, x + 1):
        p, q = (line, y), (line, y + 1)
        out.append((UP[y], line % 2, *((p, q) if y % 2 == 0 else (q, p)), "left" if line == x else "right"))
    return out


ALL = [s for xy in STAIRS for s in sides(*xy)]
COUNT = Counter(s[:2] for s in ALL)
assert len(COUNT) == 12 and set(COUNT.values()) == {2}
CROSS = {frozenset(s) for s in SQUARES}
assert CROSS == {frozenset((i, i % 6 + 1)) for i in range(1, 7)}
ALT = ("Left: six squares in a row of steps. Each has two horizontal sides with an odd number and two upright sides with an "
       "even number, and sides with the same number have a single or a double arrow. The pairs are 1 and 2, 3 and 2, 3 and "
       "4, 5 and 4, 5 and 6, 1 and 6. Coloured lines join the midpoints of opposite sides. Right: a hexagon with the "
       "vertices 1 to 6 in the same colours.")


def mid(p, q, t=0.5):
    return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))


@figure("g17-spcc-special", size=(FULL, 2.3), panels=2, share=True, ratios=(5.6, 3.0), alt=ALT)
def special(a, b):
    a.view(-0.5, 5.1, -0.4, 3.4)
    b.view(-1.5, 1.5, -1.9, 1.9)

    def pl(p):
        return (W * p[0], p[1])
    for x, y in STAIRS:
        a.path([pl(p) for p in ((x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1))], width=1.1, closed=True,
               fill=tint("muted", 0.9))
    seen = Counter(frozenset(s[2:4]) for s in ALL)
    assert sorted(seen.values()) == [1] * 14 + [2] * 5
    for number, copy, p, q, where in ALL:
        for t in ((0.62,) if copy == 0 else (0.6, 0.76)):
            a.path([pl(mid(p, q, 0.2)), pl(mid(p, q, t))], width=1.1, arrow="->")
        if seen[frozenset((p, q))] == 1:
            a.label(pl(mid(p, q)), str(number), pos=where, color=COLOR[number], size="footnotesize", gap=3)
    for x, y in STAIRS:
        a.path([pl((x + 0.5, y)), pl((x + 0.5, y + 1))], color=COLOR[ACROSS[x]], width=1.7)
        a.path([pl((x, y + 0.5)), pl((x + 1, y + 0.5))], color=COLOR[UP[y]], width=1.7)
    six = {i: (1.05 * math.cos(math.radians(150 - 60 * i)), 1.05 * math.sin(math.radians(150 - 60 * i)))
           for i in range(1, 7)}
    for e in CROSS:
        i, j = sorted(e)
        b.path([six[i], six[j]], width=1.1)
    for i, p in six.items():
        b.point(p, str(i), pos=150 - 60 * i, r=2.4, color=COLOR[i], lcolor=COLOR[i])
    a.caption = "(a)~six squares"
    b.caption = "(b)~the crossing graph"
