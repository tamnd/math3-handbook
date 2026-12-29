"""D13, Chapter 1, fig:dlw-ten. The numbers 1 to 10 ordered by divisibility, drawn with the levels from above: the
row of an element is the size of a longest chain that starts at it. The five chains of eq:dlw-five-chains have five
colors. Checked: the lines are exactly the cover relations, each line goes up, no line passes near a dot that is
not one of its ends, the five chains are chains that cover the ten numbers, and the top row is an antichain with
five elements."""

import math

from mhb.figlib import figure

N = 10
LESS = {(x, y) for x in range(1, N + 1) for y in range(1, N + 1) if x != y and y % x == 0}
COVER = {(x, y) for x, y in LESS if not any((x, z) in LESS and (z, y) in LESS for z in range(1, N + 1))}
assert sorted(COVER) == [(1, 2), (1, 3), (1, 5), (1, 7), (2, 4), (2, 6), (2, 10), (3, 6), (3, 9), (4, 8), (5, 10)]


def up(x):
    """The number of elements of a longest chain with the least element x."""
    return 1 + max((up(y) for y in range(1, N + 1) if (x, y) in LESS), default=0)


ROWS = {k: sorted(x for x in range(1, N + 1) if up(x) == k) for k in range(1, 5)}
assert ROWS == {1: [6, 7, 8, 9, 10], 2: [3, 4, 5], 3: [2], 4: [1]}

CHAINS = [[1, 2, 4, 8], [3, 6], [5, 10], [7], [9]]
assert sorted(x for c in CHAINS for x in c) == list(range(1, N + 1))
assert all((c[i], c[j]) in LESS for c in CHAINS for i in range(len(c)) for j in range(i + 1, len(c)))
assert all((x, y) not in LESS for x in ROWS[1] for y in ROWS[1])

# The places: x across, y up. The top row is ordered so that the lines cross little.
AT = {8: (0.0, 3.0), 6: (1.0, 3.0), 9: (2.0, 3.0), 10: (3.0, 3.0), 7: (4.6, 3.0),
      4: (0.0, 2.0), 3: (1.2, 2.0), 5: (3.0, 2.0), 2: (0.6, 1.0), 1: (1.6, 0.0)}
assert all(AT[x][1] == 4 - k for k, row in ROWS.items() for x in row)
assert all(AT[x][1] < AT[y][1] for x, y in COVER)


def dist(p, a, b):
    """The distance from the point p to the segment ab."""
    (px, py), (ax, ay), (bx, by) = p, a, b
    t = max(0.0, min(1.0, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(px - ax - t * (bx - ax), py - ay - t * (by - ay))


assert min(dist(AT[z], AT[x], AT[y]) for x, y in COVER for z in AT if z not in (x, y)) > 0.3

CHAIN_OF = {x: i for i, c in enumerate(CHAINS) for x in c}
IN_CHAIN = {(c[i], c[i + 1]) for c in CHAINS for i in range(len(c) - 1)}
assert IN_CHAIN <= COVER

ALT = ("The numbers 1 to 10 as dots in four rows, with lines for the cover relations. The bottom row has 1, the next "
       "row 2, the next row 4, 3 and 5, and the top row 8, 6, 9, 10 and 7. Lines join 1 to 2, 3, 5 and 7, 2 to 4, 6 "
       "and 10, 3 to 6 and 9, 4 to 8, and 5 to 10. Five colors mark the chains 1, 2, 4, 8, then 3, 6, then 5, 10, "
       "then 7, then 9. The lines inside a chain are thick and in its color; the other lines are thin and grey.")


@figure("d13-dlw-ten", size=(3.7, 2.6), aspect="equal", alt=ALT)
def ten(c):
    for x, y in sorted(COVER):
        if (x, y) in IN_CHAIN:
            c.segment(AT[x], AT[y], color=f"series{CHAIN_OF[x] + 1}", width=1.6)
        else:
            c.segment(AT[x], AT[y], color="muted", width=0.5)
    for x, p in AT.items():
        col = f"series{CHAIN_OF[x] + 1}"
        c.point(p, label=str(x), pos="right" if x in (1, 2, 7) else ("above" if AT[x][1] == 3.0 else "left"),
                color=col, r=2.4, lcolor="ink")
