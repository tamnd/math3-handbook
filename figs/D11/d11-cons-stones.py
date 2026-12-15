"""D11, Chapter 11, fig:cons-stones. The stones of IMO 2018, Problem 4: Amy's half and Ben's cycles.

Left: Amy plays only on sites with x + y even (filled dots). A step of length root 5 changes x + y by 1 or 3, so it
joins a filled dot to a hollow dot, and two of Amy's stones are never at distance root 5. Right: a 4 by 4 block of
sites cut into four cycles of four sites, each step of length root 5 (four kinds of line). When Amy plays in a cycle,
Ben answers at the opposite site of the same cycle; the two sites left are both at distance root 5 from Amy's stone.
The method: the program checks the parity rule on the whole 20 by 20 board, checks that the four cycles cover the
block, that their steps have length root 5 and that opposite sites are not at distance root 5.
"""

from mhb.figlib import FULL, figure

SIZE = 20
SITES = [(x, y) for x in range(1, SIZE + 1) for y in range(1, SIZE + 1)]
EVEN = [s for s in SITES if (s[0] + s[1]) % 2 == 0]
assert len(EVEN) == 200


def d2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


assert all(d2(a, b) != 5 for a in EVEN for b in EVEN)
CYCLES = [[(0, 0), (1, 2), (3, 3), (2, 1)], [(0, 1), (2, 0), (3, 2), (1, 3)], [(0, 2), (1, 0), (3, 1), (2, 3)],
          [(0, 3), (2, 2), (3, 0), (1, 1)]]
assert sorted(p for c in CYCLES for p in c) == [(x, y) for x in range(4) for y in range(4)]
for c in CYCLES:
    assert all(d2(c[i], c[(i + 1) % 4]) == 5 for i in range(4))
    assert d2(c[0], c[2]) != 5 and d2(c[1], c[3]) != 5
assert (SIZE // 4) ** 2 * len(CYCLES) == 100

PART = 6
MOVES = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
CENTRE = (3, 3)
assert all((CENTRE[0] + dx + CENTRE[1] + dy) % 2 == 1 for dx, dy in MOVES)

ALT = ("Left: a 6 by 6 grid of sites, filled and hollow dots alternating like a chessboard; from one filled dot near "
       "the middle, eight thin lines go to the eight sites at distance root 5, all hollow. Right: a 4 by 4 grid of "
       "sites with four closed paths of four steps each, drawn with four kinds of line; every site lies on one path.")
STYLE = [("series1", "solid"), ("series2", "dashed"), ("series3", "dotted"), ("series4", "dash dot")]


@figure("d11-cons-stones", size=(FULL, 2.2), panels=2, alt=ALT)
def stones(left, right):
    for dx, dy in MOVES:
        left.segment(CENTRE, (CENTRE[0] + dx, CENTRE[1] + dy), color="muted", width=0.5)
    for x in range(1, PART + 1):
        for y in range(1, PART + 1):
            left.point((x, y), r=2.2, hollow=(x + y) % 2 == 1)
    for c, (col, dash) in zip(CYCLES, STYLE):
        right.path([(p[0] + 9, p[1] + 1) for p in c], color=col, width=1.0, dash=dash, closed=True)
    for x in range(4):
        for y in range(4):
            right.point((x + 9, y + 1), r=2.2)
