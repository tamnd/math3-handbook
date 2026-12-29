"""D13, Chapter 1, fig:dlw-split. The split graph of the numbers 1 to 10 under divisibility, with the matching of
ex:dlw-split-ten and the vertex cover 1-, ..., 5-. Checked: 17 edges, the five edges form a matching, the walks of
the matching are the chains of eq:dlw-five-chains, and the five ringed vertices meet every edge."""

from mhb.figlib import figure

N = 10
EDGES = [(x, y) for x in range(1, N + 1) for y in range(1, N + 1) if x != y and y % x == 0]
assert len(EDGES) == 17
MATCH = [(1, 2), (2, 4), (3, 6), (4, 8), (5, 10)]
assert set(MATCH) <= set(EDGES)
assert len({x for x, _ in MATCH}) == len({y for _, y in MATCH}) == len(MATCH)
NEXT = dict(MATCH)
STARTS = [x for x in range(1, N + 1) if x not in NEXT.values()]
assert STARTS == [1, 3, 5, 7, 9]


def walk(x):
    out = [x]
    while out[-1] in NEXT:
        out.append(NEXT[out[-1]])
    return out


assert [walk(s) for s in STARTS] == [[1, 2, 4, 8], [3, 6], [5, 10], [7], [9]]
COVER = range(1, 6)
assert all(x in COVER for x, _ in EDGES)

GAP = 0.5
LEFT = {x: (0.0, (N - x) * GAP) for x in range(1, N + 1)}
RIGHT = {x: (3.0, (N - x) * GAP) for x in range(1, N + 1)}

ALT = ("Two columns of ten dots. The left column has 1 minus to 10 minus from top to bottom, and the right column "
       "has 1 plus to 10 plus. Lines join x minus to y plus for each pair x below y, 17 lines in all. Five of them "
       "are thick and in color and form the matching: 1 minus to 2 plus, 2 minus to 4 plus, 3 minus to 6 plus, "
       "4 minus to 8 plus and 5 minus to 10 plus. Rings mark the left vertices 1 minus to 5 minus.")


@figure("d13-dlw-split", size=(3.2, 3.4), aspect="equal", alt=ALT)
def split(c):
    for x, y in EDGES:
        if (x, y) not in MATCH:
            c.segment(LEFT[x], RIGHT[y], color="muted", width=0.4)
    for x, y in MATCH:
        c.segment(LEFT[x], RIGHT[y], color="accent", width=1.6)
    for x in COVER:
        c.circle(LEFT[x], 0.16, color="accent", width=0.8)
    for x in range(1, N + 1):
        c.point(LEFT[x], label=f"{x}^-", pos="left", r=2.0, gap=6.0)
        c.point(RIGHT[x], label=f"{x}^+", pos="right", r=2.0)
